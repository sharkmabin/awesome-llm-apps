# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.arxiv import ArxivTools

# Set up the Streamlit app
st.title("与研究论文聊天 🔎🤖")
st.caption("该应用程序允许您使用 OpenAI GPT-4o 模型与 arXiv 研究论文进行聊天。")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API 密钥", type="password")

# If OpenAI API key is provided, create an instance of Assistant
if openai_access_token:
    # Create an instance of the Assistant
    assistant = Agent(
    model=OpenAIChat(
        id="gpt-4o",
        max_tokens=1024,
        temperature=0.9,
        api_key=openai_access_token) , tools=[ArxivTools()]
    )

    # Get the search query from the user
    query= st.text_input("输入搜索查询", type="default")
    
    if query:
        # Search the web using the AI Assistant
        response = assistant.run(query, stream=False)
        st.write(response.content)