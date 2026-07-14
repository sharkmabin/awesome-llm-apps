import streamlit as st
import sys
import os
import json
import pandas as pd

# Add root to import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.benchmark import benchmark_math_agent  # Add this import
from data.load_gsm8k_data import load_jeebench_dataset
from rag.query_router import answer_math_question

st.set_page_config(page_title="数学智能体 🧮", layout="wide")
st.title("🧠 数学导师智能体仪表板")

tab1, tab2, tab3 = st.tabs(["📘 提一个问题", "📁 查看反馈", "📊 基准结果"])

# ---------------- TAB 1: Ask a Question ---------------- #
with tab1:
    st.subheader("📘 提一个数学问题")
    st.markdown("在下方输入任何数学问题。智能体将尝试逐步解释。")

    if "last_question" not in st.session_state:
        st.session_state["last_question"] = ""
    if "last_answer" not in st.session_state:
        st.session_state["last_answer"] = ""
    if "feedback_given" not in st.session_state:
        st.session_state["feedback_given"] = False

    user_question = st.text_input("您的问题：")

    if st.button("获取答案"):
        if user_question:
            with st.spinner("Thinking..."):
                answer = answer_math_question(user_question)
            st.session_state["last_question"] = user_question
            st.session_state["last_answer"] = answer
            st.session_state["feedback_given"] = False

    if st.session_state["last_answer"]:
        st.markdown("### ✅ 答案：")
        st.success(st.session_state["last_answer"])

        if not st.session_state["feedback_given"]:
            st.markdown("### 🙋 这有帮助吗？")
            col1, col2 = st.columns(2)

            with col1:
                if st.button("👍 是"):
                    feedback = "positive"
                    st.session_state["feedback_given"] = True
            with col2:
                if st.button("👎 否"):
                    feedback = "negative"
                    st.session_state["feedback_given"] = True

            if st.session_state["feedback_given"]:
                log_entry = {
                    "question": st.session_state["last_question"],
                    "answer": st.session_state["last_answer"],
                    "feedback": feedback
                }

                try:
                    os.makedirs("logs", exist_ok=True)
                    log_file = "logs/feedback_log.json"

                    if os.path.exists(log_file):
                        with open(log_file, "r") as f:
                            existing_logs = json.load(f)
                    else:
                        existing_logs = []

                    existing_logs.append(log_entry)

                    with open(log_file, "w") as f:
                        json.dump(existing_logs, f, indent=2)

                    st.success(f"✅ 反馈已记录为 '{feedback}'")
                    st.write("📝 日志条目:", log_entry)
                except Exception as e:
                    st.error(f"⚠️ 保存反馈时出错：{e}")

# ---------------- TAB 2: View Feedback ---------------- #
with tab2:
    st.subheader("📁 查看收集的反馈")
    try:
        with open("logs/feedback_log.json", "r") as f:
            feedback_logs = json.load(f)
        st.success("已加载反馈日志。")
        st.dataframe(pd.DataFrame(feedback_logs))
    except Exception as e:
        st.warning("未找到反馈日志或加载错误")
        st.text(str(e))

# ---------------- TAB 3: Benchmark Results ---------------- #

with tab3:
    st.subheader("📊 基准准确率报告")

    total_math = len(load_jeebench_dataset())

    st.caption(f"📘 来自 {total_math} 个数学问题的基准测试")

    num_questions = st.slider("Select number of math questions to benchmark", min_value=3, max_value=total_math, value=10)

    if st.button("▶️ 立即运行基准测试"):
        with st.spinner(f"基准测试{num_questions}道数学题..."):
            df_result, accuracy = benchmark_math_agent(limit=num_questions)

            # Save the result
            os.makedirs("benchmark", exist_ok=True)
            result_path = f"benchmark/results_math_{num_questions}.csv"
            df_result.to_csv(result_path, index=False)

            # Show result
            st.success(f"✅ 完成！准确率：{accuracy:.2f}%")
            st.metric("Accuracy", f"{accuracy:.2f}%")
            st.dataframe(df_result)
            st.download_button("下载结果", data=df_result.to_csv(index=False), file_name=result_path, mime="text/csv")