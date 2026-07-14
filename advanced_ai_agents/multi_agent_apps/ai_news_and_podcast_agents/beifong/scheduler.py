import os
import time
import signal
import subprocess
from datetime import datetime
import traceback
from concurrent.futures import ThreadPoolExecutor
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from db.config import get_tasks_db_path
from db.connection import db_connection
from db.tasks import (
    get_pending_tasks,
    update_task_last_run,
    update_task_execution,
)

running = True
MAX_WORKERS = 5
DEFAULT_TASK_TIMEOUT = 3600


def cleanup_stuck_tasks():
    tasks_db_path = get_tasks_db_path()
    try:
        with db_connection(tasks_db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id FROM task_executions 
                WHERE status = 'running'
                LIMIT 100
                """
            )
            running_executions = [dict(row) for row in cursor.fetchall()]
            if running_executions:
                print(f"警告：发现 {len(running_executions)} 个任务卡在“运行中”状态。标记为失败。")
                for execution in running_executions:
                    execution_id = execution["id"]
                    error_message = "Task was interrupted by system shutdown or crash"
                    cursor.execute(
                        """
                        UPDATE task_executions
                        SET end_time = ?, status = ?, error_message = ?
                        WHERE id = ?
                        """,
                        (datetime.now().isoformat(), "failed", error_message, execution_id),
                    )
                    print(f"INFO: 标记执行 {execution_id} 失败")
                conn.commit()
            else:
                print("INFO: 未发现卡住任务")
    except Exception as e:
        print(f"错误：清理卡住的任务时出错：{str(e)}")
        print(f"错误: {traceback.format_exc()}")


def execute_task(task_id, command):
    tasks_db_path = get_tasks_db_path()
    with db_connection(tasks_db_path) as conn:
        conn.execute("BEGIN EXCLUSIVE TRANSACTION")
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT 1 FROM task_executions 
                WHERE task_id = ? AND status = 'running'
                LIMIT 1
                """,
                (task_id,),
            )
            is_running = cursor.fetchone() is not None
            if is_running:
                print(f"警告：任务 {task_id} 正在运行，跳过此次执行")
                conn.commit()
                return
            cursor.execute(
                """
                INSERT INTO task_executions 
                (task_id, start_time, status)
                VALUES (?, ?, ?)
                """,
                (task_id, datetime.now().isoformat(), "running"),
            )
            execution_id = cursor.lastrowid
            conn.commit()
            if not execution_id:
                print(f"错误：为任务{task_id}创建执行记录失败")
                return
        except Exception as e:
            conn.rollback()
            print(f"错误：任务 {task_id} 的事务错误：{str(e)}")
            return
    print(f"INFO: 正在启动任务 {task_id}: {command}")
    try:
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            stdout, stderr = process.communicate(timeout=DEFAULT_TASK_TIMEOUT)
            if process.returncode == 0:
                status = "success"
                error_message = None
                print(f"INFO: 任务 {task_id} 已成功完成")
            else:
                status = "failed"
                error_message = stderr if stderr else f"Process exited with code {process.returncode}"
                print(f"错误：任务 {task_id} 失败：{error_message}")
        except subprocess.TimeoutExpired:
            process.kill()
            stdout, stderr = process.communicate()
            status = "failed"
            error_message = f"Task timed out after {DEFAULT_TASK_TIMEOUT} seconds"
            print(f"错误：任务 {task_id} 超时")
        output = f"STDOUT:\n{stdout}\n\nSTDERR:\n{stderr}" if stderr else stdout
        update_task_execution(tasks_db_path, execution_id, status, error_message, output)
        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        update_task_last_run(tasks_db_path, task_id, timestamp)
    except Exception as e:
        print(f"错误：执行任务{task_id}时出错：{str(e)}")
        error_message = traceback.format_exc()
        update_task_execution(tasks_db_path, execution_id, "failed", error_message)
        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        update_task_last_run(tasks_db_path, task_id, timestamp)


def check_for_tasks():
    tasks_db_path = get_tasks_db_path()
    try:
        print("调试：正在检查待处理任务...")
        pending_tasks = get_pending_tasks(tasks_db_path)
        if not pending_tasks:
            print("调试：未找到待处理任务")
            return
        print(f"INFO: 发现 {len(pending_tasks)} 个待处理任务")
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            for task in pending_tasks:
                task_id = task["id"]
                command = task["command"]
                print(f"INFO: 正在调度任务 {task_id}: {task['name']} (上次运行: {task['last_run']})")
                executor.submit(execute_task, task_id, command)
    except Exception as e:
        print(f"错误：在check_for_tasks中出错：{str(e)}")
        print(f"错误: {traceback.format_exc()}")


def check_missed_tasks():
    tasks_db_path = get_tasks_db_path()
    try:
        print("INFO: 检查停机期间遗漏的任务...")
        pending_tasks = get_pending_tasks(tasks_db_path)
        if pending_tasks:
            print(f"INFO: 发现 {len(pending_tasks)} 个待运行任务（包括暂停期间错过的内容）")
        else:
            print("INFO: 未发现错过任务")
    except Exception as e:
        print(f"错误：检查遗漏任务时出错：{str(e)}")


def signal_handler(sig, frame):
    global running
    print("INFO: 收到关闭信号，正在停止调度器...")
    running = False


def main():
    global running
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    print("INFO: 启动任务调度器")
    tasks_db_path = get_tasks_db_path()
    cleanup_stuck_tasks()
    scheduler_dir = os.path.dirname(tasks_db_path)
    os.makedirs(scheduler_dir, exist_ok=True)
    scheduler_db_path = os.path.join(scheduler_dir, "scheduler.sqlite")
    jobstores = {"default": SQLAlchemyJobStore(url=f"sqlite:///{scheduler_db_path}")}
    scheduler = BackgroundScheduler(jobstores=jobstores, daemon=True)
    scheduler.add_job(
        check_for_tasks,
        IntervalTrigger(minutes=1),
        id="check_tasks",
        name="Check for pending tasks",
        replace_existing=True,
    )
    scheduler.start()
    print("INFO: 调度器已启动，每分钟检查一次任务")
    check_for_tasks()
    check_missed_tasks()
    try:
        while running:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        print("INFO: 调度器被中断")
    finally:
        scheduler.shutdown()
        print("INFO: 调度器关闭完成")


if __name__ == "__main__":
    main()
