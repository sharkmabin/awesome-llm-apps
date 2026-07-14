from services.celery_tasks import app

worker_options = [
    "worker",
    "--loglevel=INFO",
    "--concurrency=4",
    "--hostname=beifong_worker@%h",
    "--pool=threads",
]

if __name__ == "__main__":
    print("正在启动Beifong播客智能体工作者...")
    app.worker_main(worker_options)