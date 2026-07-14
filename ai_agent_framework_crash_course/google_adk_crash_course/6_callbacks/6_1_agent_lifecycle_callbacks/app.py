#!/usr/bin/env python3
"""
Streamlit App for Agent Lifecycle Callbacks Demo
"""

import streamlit as st
import asyncio
from agent import llm_agent_with_callbacks, runner
from google.genai import types

# Page configuration
st.set_page_config(
    page_title="智能体生命周期回调演示",
    page_icon="🔄",
    layout="wide"
)

# Title and description
st.title("🔄 智能体生命周期回调演示")
st.markdown("""
此演示展示了如何使用 `before_agent_callback` 和 `after_agent_callback` 监控智能体执行。
查看控制台输出以了解回调时间信息。
""")

# Sidebar
with st.sidebar:
    st.header("📊 回调信息")
    st.markdown("""
    **回调前：**
    - 记录开始时间
    - 记录智能体执行开始
    
    **回调后：**
    - 计算执行时长
    - 记录完成时间
    """)
    
    st.header("🔧 技术详情")
    st.markdown("""
    - 使用 `InMemoryRunner` 进行会话管理
    - 回调函数接收包含智能体信息的 `CallbackContext`
    - 通过会话在回调函数间共享状态
    """)

# Main chat interface
st.header("💬 与智能体聊天")

# Define the get_response function
async def get_response(prompt_text: str) -> str:
    """Run agent with the given prompt"""
    user_id = "demo_user"
    session_id = "demo_session"
    
    # Get the bundled session service
    session_service = runner.session_service
    
    # Get or create session
    session = await session_service.get_session(
        app_name="agent_lifecycle_callback_demo", 
        user_id=user_id, 
        session_id=session_id
    )
    if not session:
        session = await session_service.create_session(
            app_name="agent_lifecycle_callback_demo",
            user_id=user_id,
            session_id=session_id
        )
    
    # Create user content
    user_content = types.Content(
        role='user',
        parts=[types.Part(text=prompt_text)]
    )
    
    # Run agent and get response
    response_text = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=user_content
    ):
        if event.is_final_response() and event.content:
            response_text = event.content.parts[0].text.strip()
            # Don't break - let the loop complete to ensure callbacks run
    
    return response_text

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("随意提问..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add assistant response to chat history
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Show loading message
        message_placeholder.markdown("🤔 Thinking...")
        
        # Get response
        response = asyncio.run(get_response(prompt))
        
        # Update placeholder with response
        message_placeholder.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Quick test buttons
st.markdown("---")
st.header("⚡ 快速测试")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("👋 欢迎测试"):
        with st.chat_message("user"):
            st.markdown("你好，最近怎么样？")
        with st.chat_message("assistant"):
            with st.spinner("🤖 智能体正在处理..."):
                response = asyncio.run(get_response("Hello, how are you?"))
                st.markdown(response)

with col2:
    if st.button("🧮 数学测试"):
        with st.chat_message("user"):
            st.markdown("2加2等于多少？")
        with st.chat_message("assistant"):
            with st.spinner("🤖 智能体正在处理..."):
                response = asyncio.run(get_response("What's 2 + 2?"))
                st.markdown(response)

with col3:
    if st.button("😄 笑话测试"):
        with st.chat_message("user"):
            st.markdown("给我讲个短笑话")
        with st.chat_message("assistant"):
            with st.spinner("🤖 智能体正在处理..."):
                response = asyncio.run(get_response("Tell me a short joke"))
                st.markdown(response)

# Clear chat button
if st.button("🗑️ 清除聊天"):
    st.session_state.messages = []
    st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>检查控制台/终端以获取回调时间信息</p>
</div>
""", unsafe_allow_html=True) 