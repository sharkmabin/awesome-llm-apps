import streamlit as st
import asyncio
from agent import chat, session_service

# Page configuration
st.set_page_config(page_title="持久化智能体", page_icon="🗄️")

# Title
st.title("🗄️ 持久化对话智能体")
st.markdown("`DatabaseSessionService` 的简单演示 - 智能体通过 SQLite 数据库记住程序重启后的对话。")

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
        with st.spinner("使用持久化内存进行思考..."):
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
    1. **数据库存储**：使用 SQLite 数据库 (sessions.db)
    2. **持久化记忆**：程序重启后仍能保留
    3. **跨会话记忆**：在多个会话间记住信息
    4. **简单状态**：基本的对话历史记录

    **测试**：告诉它你的名字，重启应用，然后问 "我的名字是什么？"
    
    **数据库**：查看项目目录中的 `sessions.db` 文件
    """)
    
    st.markdown("---")
    st.markdown("### 🗄️ 数据库信息")
    st.markdown("""
    **文件：** `sessions.db`
    **类型：** SQLite 数据库
    **持久性：** 支持重启后保存
    **位置：** 项目目录
    """) 