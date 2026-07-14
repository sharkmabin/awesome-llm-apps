#!/usr/bin/env python3
"""
Streamlit App for Tool Execution Callbacks Demo
"""

import streamlit as st
import sys
import os
import asyncio
from agent import run_agent

# Page configuration
st.set_page_config(
    page_title="工具执行回调",
    page_icon="🔧",
    layout="wide"
)

# Title and description
st.title("🔧 工具执行回调演示")
st.markdown("""
此演示展示了如何使用回调监控工具执行。
查看控制台输出以了解详细的工具执行跟踪！
""")

# Sidebar with information
with st.sidebar:
    st.header("📊 工具执行监控")
    st.markdown("""
    **工具回调前**  
    - 工具开始执行时触发  
    - 记录工具名称和输入参数  
    - 记录智能体名称  
    - 存储开始时间用于时长跟踪

    **工具回调后**  
    - 工具执行完成时触发  
    - 记录工具结果  
    - 计算并显示执行时长  
    - 处理错误（例如除零错误）
    """)
    
    st.markdown("---")
    st.markdown("### 🧮 可用工具")
    st.markdown("""
    **计算器工具**：
    - 加法：`add`
    - 减法：`subtract`
    - 乘法：`multiply`
    - 除法：`divide`
    """)

# Main chat interface
st.header("💬 与工具监控聊天")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("让我来帮你计算一些东西..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("🔧 工具正在执行..."):
            response = asyncio.run(run_agent(prompt))
            st.markdown(response)
    
    # Add assistant response to chat
    st.session_state.messages.append({"role": "assistant", "content": response})

# Quick test buttons
st.markdown("---")
st.header("⚡ 快速测试")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("➕ 加法测试"):
        test_message = "Calculate 15 + 27"
        st.session_state.messages.append({"role": "user", "content": test_message})
        with st.chat_message("user"):
            st.markdown(test_message)
        with st.chat_message("assistant"):
            with st.spinner("🔧 工具正在执行..."):
                response = asyncio.run(run_agent(test_message))
                st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with col2:
    if st.button("➗ 除法测试"):
        test_message = "What is 100 divided by 4?"
        st.session_state.messages.append({"role": "user", "content": test_message})
        with st.chat_message("user"):
            st.markdown(test_message)
        with st.chat_message("assistant"):
            with st.spinner("🔧 工具正在执行..."):
                response = asyncio.run(run_agent(test_message))
                st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with col3:
    if st.button("❌ 错误测试"):
        test_message = "Calculate 10 divided by 0"
        st.session_state.messages.append({"role": "user", "content": test_message})
        with st.chat_message("user"):
            st.markdown(test_message)
        with st.chat_message("assistant"):
            with st.spinner("🔧 工具正在执行..."):
                response = asyncio.run(run_agent(test_message))
                st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

# Clear chat button
if st.button("🗑️ 清除聊天记录"):
    st.session_state.messages = []
    st.rerun()

# Information about callbacks
st.markdown("---")
st.header("📋 工具回调输出")
st.markdown("""
**检查您的控制台/终端** 以查看工具执行输出：

```
🔧 工具 calculator_tool 已启动
📝 参数: {'operation': 'add', 'a': 15.0, 'b': 27.0}
📋 智能体: tool_execution_demo_agent

✅ 工具 calculator_tool 执行完成
⏱️ 耗时: 0.0012s
📄 结果: 15 + 27 = 42
```
""")

# Footer
st.markdown("---")
st.markdown("*观看控制台输出以查看工具执行回调！*") 