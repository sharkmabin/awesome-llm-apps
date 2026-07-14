import streamlit as st
import asyncio
from agent import chat

# Page configuration
st.set_page_config(page_title="内存智能体", page_icon="🧠")

# Title
st.title("🧠 内存对话智能体")
st.markdown("`InMemorySessionService` 的简单演示 - 智能体记住会话内的对话。")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("说点什么..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = asyncio.run(chat("demo_user", prompt))
            st.markdown(response)
    
    # Add assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})

# Clear button
if st.button("清空聊天"):
    st.session_state.messages = []
    st.rerun()

# Sidebar info
with st.sidebar:
    st.header("ℹ️ 工作原理")
    st.markdown("""
    1. **会话创建**：为用户创建会话
    2. **状态存储**：保存对话历史
    3. **记忆检索**：使用之前的上下文
    4. **临时性**：应用重启时丢失
    
    **测试**：告诉它你的名字，然后问 "你叫我什么名字？"
    """) 