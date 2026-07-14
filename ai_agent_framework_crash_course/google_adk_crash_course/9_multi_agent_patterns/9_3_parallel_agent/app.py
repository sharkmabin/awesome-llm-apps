import streamlit as st
import asyncio
from agent import market_snapshot_team, gather_market_snapshot

st.set_page_config(page_title="并行智能体演示", page_icon=":fast_forward:", layout="wide")

st.title("⚡ 使用 Gemini 3 Flash 的市场快照（并行智能体）")
st.markdown(
    """
此演示使用 ParallelAgent 并行运行多个研究智能体：

- 市场趋势分析
- 竞争对手情报
- 融资和合作伙伴新闻

每个子智能体将其结果写入共享会话.state下的不同键中。后续步骤（或此 UI）可以读取合并的快照。
"""
)

user_id = "demo_parallel_user"

st.header("运行市场快照")
topic = st.text_input(
    "研究主题",
    value="AI-powered customer support platforms",
    placeholder="您想快速并行快照的市场/话题？",
)

if st.button("运行并行研究", type="primary"):
    if topic.strip():
        st.info("正在运行并行智能体… 市场趋势、竞争对手和融资新闻")
        with st.spinner("正在收集快照…"):
            try:
                results = asyncio.run(gather_market_snapshot(user_id, topic))
                st.success("快照准备就绪")

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.subheader("市场趋势")
                    st.write(results.get("market_trends", ""))
                with col2:
                    st.subheader("Competitors")
                    st.write(results.get("competitors", ""))
                with col3:
                    st.subheader("资金新闻")
                    st.write(results.get("funding_news", ""))
            except Exception as e:
                st.error(f"错误: {e}")
    else:
        st.error("请输入主题")

with st.sidebar:
    st.header("工作原理")
    st.markdown(
        """
        - 使用 `ParallelAgent` 并发执行子智能体
        - 每个子智能体在独立的调用分支上运行，但共享相同的 session.state
        - 不同的 `output_key` 防止共享状态中的覆盖
        - 此模式适用于在合成前进行扇出数据收集
        """
    )

