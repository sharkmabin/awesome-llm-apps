# Import the required libraries
from embedchain.pipeline import Pipeline as App
from embedchain.loaders.github import GithubLoader
import streamlit as st
import os

loader = GithubLoader(
    config={
        "token":"Your GitHub Token",
        }
    )

# Create Streamlit app
st.title("与 GitHub 代码库聊天 💬")
st.caption("此应用允许您使用OpenAI API与GitHub仓库进行聊天")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API 密钥", type="password")

# If OpenAI API key is provided, create an instance of App
if openai_access_token:
    os.environ["OPENAI_API_KEY"] = openai_access_token
    # Create an instance of Embedchain App
    app = App()
    # Get the GitHub repo from the user
    git_repo = st.text_input("输入 GitHub 仓库", type="default")
    if git_repo:
        # Add the repo to the knowledge base
        app.add("repo:" + git_repo + " " + "type:repo", data_type="github", loader=loader)
        st.success(f"已将 {git_repo} 添加到知识库！")
        # Ask a question about the Github Repo
        prompt = st.text_input("询问关于 GitHub 仓库的任何问题")
        # Chat with the GitHub Repo
        if prompt:
            answer = app.chat(prompt)
            st.write(answer)