import streamlit as st
import asyncio
from agent import iterate_spec_until_acceptance


st.set_page_config(page_title="循环智能体演示", page_icon=":repeat:", layout="wide")

st.title("🔁 带 Gemini 3 Flash 的迭代计划优化器(循环智能体)")
st.markdown(
    """
此演示运行一个 LoopAgent，该 agent 会重复执行子智能体以迭代优化计划。

Loop 特性：
- 按顺序在循环中执行其子智能体
- 当会话的 `accepted` 标志被设置或达到目标迭代次数时终止
- 在迭代之间共享相同的会话状态，因此计数器/标志会持续存在
"""
)

user_id = "demo_loop_user"

st.header("运行迭代优化")
topic = st.text_area(
    "Topic",
    value="AI-powered customer support platform launch plan",
    height=100,
    placeholder="应该迭代优化的计划/话题？",
)

col_a, col_b = st.columns([1, 1])
with col_a:
    target_iterations = st.number_input(
        "目标迭代次数（可能提前停止）", min_value=1, max_value=20, value=3, step=1
    )
with col_b:
    st.caption(
        "设置合理的迭代次数。如果会话状态标志 `accepted` 变为 True，则循环可能会提前停止。"
    )

if st.button("运行循环优化", type="primary"):
    if topic.strip():
        st.info("在循环中优化计划…")
        with st.spinner("正在处理…"):
            try:
                results = asyncio.run(
                    iterate_spec_until_acceptance(user_id, topic, int(target_iterations))
                )
                st.success("循环完成")

                st.subheader("最终优化计划")
                st.write(results.get("final_plan", ""))

                st.subheader("运行元数据")
                st.write({
                    "iterations": results.get("iterations"),
                    "stopped_reason": results.get("stopped_reason"),
                })
            except Exception as e:
                st.error(f"错误: {e}")
    else:
        st.error("请输入主题")

with st.sidebar:
    st.header("工作原理")
    st.markdown(
        """
        - 使用 `LoopAgent` 和 3 个子智能体:
          1) `plan_refiner` (LLM) 优化计划
          2) `increment_iteration` 更新会话状态中的迭代计数器
          3) `check_completion` 完成时升级（接受标志或达到目标）
        - 每次迭代重复使用相同的 `InvocationContext` 和会话状态
        - 如果 `accepted` 为 True 或达到 `target_iterations` 则停止循环。
        """
    )


