# Import the required libraries
import tempfile
from embedchain import App
from embedchain.loaders.github import GithubLoader
import streamlit as st
import os

GITHUB_TOKEN = os.getenv("Your GitHub Token")

def get_loader():
    loader = GithubLoader(
        config={
            "token": GITHUB_TOKEN
        }
    )
    return loader

if "loader" not in st.session_state:
    st.session_state['loader'] = get_loader()

loader = st.session_state.loader

# Define the embedchain_bot function
def embedchain_bot(db_path):
    return App.from_config(
        config={
            "llm": {"provider": "ollama", "config": {"model": "llama3:instruct", "max_tokens": 250, "temperature": 0.5, "stream": True, "base_url": 'http://localhost:11434'}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "ollama", "config": {"model": "llama3:instruct", "base_url": 'http://localhost:11434'}},
        }
    )

def load_repo(git_repo):
    global app
    # Add the repo to the knowledge base
    print(f"正在将{git_repo}添加到知识库！")
    app.add("repo:" + git_repo + " " + "type:repo", data_type="github", loader=loader)
    st.success(f"已将 {git_repo} 添加到知识库！")


def make_db_path():
    ret = tempfile.mkdtemp(suffix="chroma")
    print(f"已在 {ret} 创建 Chroma 数据库")    
    return ret

# Create Streamlit app
st.title("与 GitHub 代码库聊天 💬")
st.caption("此应用允许您使用在Ollama上运行的Llama-3与GitHub仓库进行聊天")

# Initialize the Embedchain App
if "app" not in st.session_state:
    st.session_state['app'] = embedchain_bot(make_db_path())

app = st.session_state.app

# Get the GitHub repo from the user
git_repo = st.text_input("输入 GitHub 仓库", type="default")

if git_repo and ("repos" not in st.session_state or git_repo not in st.session_state.repos):
    if "repos" not in st.session_state:
        st.session_state["repos"] = [git_repo]
    else:
        st.session_state.repos.append(git_repo)
    load_repo(git_repo)


# Ask a question about the Github Repo
prompt = st.text_input("询问关于 GitHub 仓库的任何问题")
# Chat with the GitHub Repo
if prompt:
    answer = st.session_state.app.chat(prompt)
    st.write(answer)