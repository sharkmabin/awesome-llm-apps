## 💻 Local Lllama-3.1 with RAG
这是一个 Streamlit app，允许你使用本地 Llama-3.1 和 Retrieval Augmented Generation (RAG，检索增强生成) 与任意网页聊天。该 app 完全在你的电脑上运行，100% 免费且无需互联网连接。


### 功能
- 输入网页 URL
- 针对网页内容提问
- 使用 RAG 和在你电脑本地运行的 Llama-3.1 模型获取准确答案

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/llama3.1_local_rag
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 运行 Streamlit App
```bash
streamlit run llama3.1_local_rag.py
```

### 工作原理

- 该 app 使用 WebBaseLoader 加载网页数据，并使用 RecursiveCharacterTextSplitter 将其拆分为 chunks。
- 它使用 Chroma 创建 Ollama embeddings 和 vector store。
- 该 app 设置一个 RAG (Retrieval-Augmented Generation) chain，根据用户问题检索相关文档。
- 调用 Llama-3.1 模型，使用检索到的上下文生成答案。
- 该 app 显示用户问题的答案。
