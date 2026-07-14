# Import necessary libraries
import os
import tempfile
import streamlit as st
from embedchain import App

# Define the embedchain_bot function
def embedchain_bot(db_path):
    return App.from_config(
        config={
            "llm": {"provider": "ollama", "config": {"model": "llama3:instruct", "max_tokens": 250, "temperature": 0.5, "stream": True, "base_url": 'http://localhost:11434'}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "ollama", "config": {"model": "llama3:instruct", "base_url": 'http://localhost:11434'}},
        }
    )

st.title("与 PDF 聊天")
st.caption("此应用允许您使用本地运行的Llama3与PDF进行聊天！")

# Create a temporary directory to store the PDF file
db_path = tempfile.mkdtemp()
# Create an instance of the embedchain App
app = embedchain_bot(db_path)

# Upload a PDF file
pdf_file = st.file_uploader("上传 PDF 文件", type="pdf")

# If a PDF file is uploaded, add it to the knowledge base
if pdf_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(pdf_file.getvalue())
        app.add(f.name, data_type="pdf_file")
    os.remove(f.name)
    st.success(f"已将 {pdf_file.name} 添加到知识库！")

# Ask a question about the PDF
prompt = st.text_input("询问关于 PDF 的问题")
# Display the answer
if prompt:
    answer = app.chat(prompt)
    st.write(answer)