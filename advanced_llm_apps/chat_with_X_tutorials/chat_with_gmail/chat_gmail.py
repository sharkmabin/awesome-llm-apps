import tempfile
import streamlit as st
from embedchain import App

# Define the embedchain_bot function
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

# Create Streamlit app
st.title("与您的 Gmail 邮箱聊天 📧")
st.caption("该应用程序允许您使用 OpenAI API 与您的 Gmail 邮箱进行聊天")

# Get the OpenAI API key from the user
openai_access_token = st.text_input("输入您的 OpenAI API 密钥", type="password")

# Set the Gmail filter statically
gmail_filter = "to: me label:inbox"

# Add the Gmail data to the knowledge base if the OpenAI API key is provided
if openai_access_token:
    # Create a temporary directory to store the database
    db_path = tempfile.mkdtemp()
    # Create an instance of Embedchain App
    app = embedchain_bot(db_path, openai_access_token)
    app.add(gmail_filter, data_type="gmail")
    st.success(f"已将收件箱中的邮件添加到知识库！")

    # Ask a question about the emails
    prompt = st.text_input("询问关于您的邮件的任何问题")

    # Chat with the emails
    if prompt:
        answer = app.query(prompt)
        st.write(answer)