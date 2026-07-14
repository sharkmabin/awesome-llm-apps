"""
Streamlit Web Interface for Tutorial 1: Your First Agent

This provides an interactive web interface to test the personal assistant agent
with different execution methods.
"""

import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from agents import Agent, Runner

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="个人助理智能体",
    page_icon="🎯",
    layout="wide"
)

# Title and description
st.title("🎯 个人助手智能体")
st.markdown("**教程 1**: 使用不同执行方法的第一个 OpenAI 智能体")

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    st.error("❌ 未找到 OPENAI_API_KEY。请创建一个包含 OpenAI API 密钥的 .env 文件。")
    st.stop()

# Create the agent
@st.cache_resource
def create_agent():
    return Agent(
        name="Personal Assistant",
        instructions="""
        You are a helpful personal assistant.
        
        Your role is to:
        1. Answer questions clearly and concisely
        2. Provide helpful information and advice
        3. Be friendly and professional
        4. Offer practical solutions to problems
        
        When users ask questions:
        - Give accurate and helpful responses
        - Explain complex topics in simple terms
        - Offer follow-up suggestions when appropriate
        - Maintain a positive and supportive tone
        
        Keep responses concise but informative.
        """
    )

agent = create_agent()

# Sidebar with execution method selection
st.sidebar.title("执行方法")
execution_method = st.sidebar.selectbox(
    "选择执行方法：",
    ["Synchronous", "Asynchronous", "Streaming"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 关于执行方法")

if execution_method == "Synchronous":
    st.sidebar.info("**同步**: 阻塞直到响应完成。简单直接。")
elif execution_method == "Asynchronous":
    st.sidebar.info("**异步**: 非阻塞执行。适用于并发操作。")
else:
    st.sidebar.info("**流式传输**: 实时响应流式传输。适用于长响应。")

# Main chat interface
st.markdown("### 聊天界面")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("向您的个人助手提问任何问题..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate assistant response
    with st.chat_message("assistant"):
        try:
            if execution_method == "Synchronous":
                with st.spinner("Thinking..."):
                    result = Runner.run_sync(agent, prompt)
                    response = result.final_output
                    st.markdown(response)
            
            elif execution_method == "Asynchronous":
                with st.spinner("正在异步处理..."):
                    async def get_async_response():
                        result = await Runner.run(agent, prompt)
                        return result.final_output
                    
                    response = asyncio.run(get_async_response())
                    st.markdown(response)
            
            else:  # Streaming
                response_placeholder = st.empty()
                response_text = ""
                
                async def stream_response():
                    full_response = ""
                    async for event in Runner.run_streamed(agent, prompt):
                        if hasattr(event, 'content') and event.content:
                            full_response += event.content
                            response_placeholder.markdown(full_response + "▌")
                    
                    response_placeholder.markdown(full_response)
                    return full_response
                
                response = asyncio.run(stream_response())
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            error_msg = f"❌ Error: {str(e)}"
            st.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Clear chat button
if st.sidebar.button("清空聊天记录"):
    st.session_state.messages = []
    st.rerun()

# Example prompts
st.sidebar.markdown("---")
st.sidebar.markdown("### 示例提示")

example_prompts = [
    "What are 3 productivity tips for remote work?",
    "Explain quantum computing in simple terms",
    "Write a short poem about technology",
    "How can I improve my focus and concentration?",
    "What's the difference between AI and machine learning?"
]

for prompt in example_prompts:
    if st.sidebar.button(prompt, key=f"example_{prompt[:20]}"):
        # Add the example prompt to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()

# Footer with tutorial information
st.markdown("---")
st.markdown("""
### 📚 教程信息

这是 OpenAI Agents SDK 入门课程的 **教程 1**。您将学习：
- ✅ 使用 Agent 类创建基本智能体
- ✅ 不同的执行方式（同步、异步、流式）  
- ✅ 使用指令配置智能体
- ✅ 使用 Streamlit 创建交互式网页界面

**下一步**：尝试 [教程 2: 结构化输出智能体](../2_structured_output_agent/) 来学习类型安全的响应。
""")
