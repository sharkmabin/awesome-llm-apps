#!/usr/bin/env python3
"""
Streamlit App for LLM Interaction Callbacks Demo
"""

import streamlit as st
import sys
import os
import asyncio
from agent import run_agent

# Page configuration
st.set_page_config(
    page_title="LLM交互回调",
    page_icon="🤖",
    layout="wide"
)

# Title and description
st.title("🤖 LLM交互回调演示")
st.markdown("""
此演示展示了如何使用回调监控 LLM 请求和响应。
查看控制台输出以了解详细的 LLM 交互跟踪！
""")

# Sidebar with information
with st.sidebar:
    st.header("📊 大语言模型监控")
    st.markdown("""
    **请求回调**：在发送大语言模型请求时触发
    - 记录模型名称和提示
    - 记录请求时间戳
    - 跟踪提示长度
    
    **响应回调**：在接收大语言模型响应时触发
    - 计算响应持续时间
    - 跟踪令牌使用
    - 估算 API 费用
    """)

# Main chat interface
st.header("💬 与LLM监控聊天")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("随便问我点什么..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("🤖 大语言模型正在处理..."):
            response = asyncio.run(run_agent(prompt))
            st.markdown(response)
    
    # Add assistant response to chat
    st.session_state.messages.append({"role": "assistant", "content": response})

# Quick test buttons
st.markdown("---")
st.header("⚡ 快速测试")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔬 科学测试"):
        with st.chat_message("user"):
            st.markdown("用简单的话解释量子计算")
        with st.chat_message("assistant"):
            with st.spinner("🤖 大语言模型正在处理..."):
                response = asyncio.run(run_agent("Explain quantum computing in simple terms"))
                st.markdown(response)

with col2:
    if st.button("📝 诗歌测试"):
        with st.chat_message("user"):
            st.markdown("写一首关于人工智能的短诗")
        with st.chat_message("assistant"):
            with st.spinner("🤖 大语言模型正在处理..."):
                response = asyncio.run(run_agent("Write a short poem about AI"))
                st.markdown(response)

with col3:
    if st.button("🌍 环境测试"):
        with st.chat_message("user"):
            st.markdown("可再生能源有哪些好处？")
        with st.chat_message("assistant"):
            with st.spinner("🤖 大语言模型正在处理..."):
                response = asyncio.run(run_agent("What are the benefits of renewable energy?"))
                st.markdown(response)

# Clear chat button
if st.button("🗑️ 清除聊天记录"):
    st.session_state.messages = []
    st.rerun()

# Information about callbacks
st.markdown("---")
st.header("📋 大语言模型回调输出")
st.markdown("""
**检查您的控制台/终端** 以查看 LLM 交互输出：

```
🤖 LLM 请求到 gemini-3-flash-preview
⏰ 请求时间：10:30:15
📋 智能体：llm_monitor_agent

📝 LLM 响应来自 gemini-3-flash-preview
⏱️ 耗时：1.45s
🔢 Token 数量：156
💰 预估费用：$0.0004
```""")

# Footer
st.markdown("---")
st.markdown("*观看控制台输出以查看大语言模型交互回调！*") 