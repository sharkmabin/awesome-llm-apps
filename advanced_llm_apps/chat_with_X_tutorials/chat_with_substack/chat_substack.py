import streamlit as st
from embedchain import App
import tempfile

# Define the embedchain_bot function
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

st.title("与 Substack 新闻简报聊天 📝")
st.caption("该应用程序允许您使用 OpenAI API 与 Substack 通讯进行聊天")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API 密钥", type="password")

if openai_access_token:
    # Create a temporary directory to store the database
    db_path = tempfile.mkdtemp()
    # Create an instance of Embedchain App
    app = embedchain_bot(db_path, openai_access_token)

    # Get the Substack blog URL from the user
    substack_url = st.text_input("输入 Substack 订阅号 URL", type="default")

    if substack_url:
        # Add the Substack blog to the knowledge base
        app.add(substack_url, data_type='substack')
        st.success(f"已将 {substack_url} 添加到知识库！")

        # Ask a question about the Substack blog
        query = st.text_input("询问关于substack简报的任何问题！")

        # Query the Substack blog
        if query:
            result = app.query(query)
            st.write(result)
