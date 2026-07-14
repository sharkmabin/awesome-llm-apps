import streamlit as st
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))
from agent import run_agent

st.set_page_config(page_title="Google ADK 插件教程", page_icon="🔌")

st.title("🔌 Google ADK 插件教程")
st.markdown("演示用于横切关注点的插件，如日志记录和监控。")

test_scenarios = {
    "Normal Conversation": "Hello! How are you?",
    "Simple Calculation": "Calculate 15 + 27",
    "Error Handling": "What is 10 divided by 0?"
}

selected_scenario = st.selectbox("选择测试场景：", list(test_scenarios.keys()))

if st.button("🚀 运行测试"):
    with st.spinner("Running..."):
        try:
            response = asyncio.run(run_agent(test_scenarios[selected_scenario]))
            st.success("**智能体响应：**")
            st.write(response)
        except Exception as e:
            st.error(f"错误: {str(e)}")

st.markdown("---")
custom_message = st.text_area("或输入您自己的消息：", placeholder="在此输入...")

if st.button("🚀 运行自定义消息"):
    if custom_message.strip():
        with st.spinner("Processing..."):
            try:
                response = asyncio.run(run_agent(custom_message))
                st.success("**智能体响应：**")
                st.write(response)
            except Exception as e:
                st.error(f"错误: {str(e)}")
    else:
        st.warning("请输入消息。")

with st.expander("📚 关于插件"):
    st.markdown("""
    **插件**是在智能体工作流生命周期各个阶段执行的自定义代码模块。
    
    **主要功能：**
    - 🔍 请求日志记录和修改
    - 🤖 智能体执行跟踪  
    - 🔧 工具使用监控
    - 📊 最终报告和分析
    
    **插件回调：**
    - `on_user_message_callback()` - 修改用户输入
    - `before_agent_callback()` - 跟踪智能体启动
    - `before_tool_callback()` - 跟踪工具使用
    - `after_run_callback()` - 生成报告
    """)

st.markdown("---")
st.markdown("*谷歌 ADK 速成课程的一部分*")
