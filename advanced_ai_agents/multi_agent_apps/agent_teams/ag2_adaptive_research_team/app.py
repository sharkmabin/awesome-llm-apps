import os
import streamlit as st

from agents import DEFAULT_MODEL
from router import run_pipeline
from tools import build_local_index, load_documents

SEARXNG_BASE_URL = "https://searxng.site/search"


st.set_page_config(page_title="AG2 自适应研究团队", layout="wide")

st.title("AG2 自适应研究团队")
st.caption("智能体协作 + 智能体启用的路由，使用 AG2 构建")

with st.sidebar:
    st.header("API 配置")
    api_key = st.text_input("OpenAI API 密钥", type="password")
    model = st.text_input("Model", value=DEFAULT_MODEL)
    web_enabled = st.toggle("启用网页回退", value=True)
    st.markdown(
        "网页回退使用公共 SearxNG 实例，可能会受到速率限制。"
    )

st.subheader("1. 上传本地文档")
files = st.file_uploader(
    "上传 PDF 或文本文件",
    type=["pdf", "txt", "md"],
    accept_multiple_files=True,
)

st.subheader("2. 提问")
question = st.text_area("研究问题")

run_clicked = st.button("运行研究")

if run_clicked:
    if not api_key:
        st.error("请提供您的 OpenAI API 密钥。")
        st.stop()

    if not question.strip():
        st.error("请输入研究问题。")
        st.stop()

    os.environ["OPENAI_API_KEY"] = api_key

    documents = load_documents(files or [])
    local_index = build_local_index(documents)

    with st.spinner("正在运行AG2团队..."):
        result = run_pipeline(
            question=question,
            local_chunks=local_index,
            api_key=api_key,
            model=model,
            web_enabled=web_enabled,
            searxng_base_url=SEARXNG_BASE_URL,
        )

    st.subheader("路由决策")
    st.json(result.get("triage", {}))

    st.subheader("Evidence")
    st.json(result.get("evidence", []))

    st.subheader("Verifier")
    st.json(result.get("verifier", {}))

    st.subheader("最终答案")
    st.markdown(result.get("final_answer", ""))
