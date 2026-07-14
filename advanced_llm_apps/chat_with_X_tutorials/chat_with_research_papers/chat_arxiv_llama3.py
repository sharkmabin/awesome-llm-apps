# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.arxiv import ArxivTools

# Set up the Streamlit app
st.title("与研究论文聊天 🔎🤖")
st.caption("该应用程序允许您使用本地运行的 Llama-3 与 arXiv 研究论文进行聊天。")

# Create an instance of the Assistant
assistant = Agent(
model=Ollama(
    id="llama3.1:8b") , tools=[ArxivTools()], show_tool_calls=True
)

# Get the search query from the user
query= st.text_input("输入搜索查询", type="default")

if query:
    # Search the web using the AI Assistant
    response = assistant.run(query, stream=False)
    st.write(response.content)