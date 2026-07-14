## 🧠 使用 Llama 3.1 和个人记忆的本地 ChatGPT
这个 Streamlit 应用使用 Llama 3.1 实现完全本地的 ChatGPT-like 体验，并为每个用户提供个性化记忆存储。所有组件，包括语言模型、embeddings 和 vector store，都会在本地运行，无需外部 API keys。

### 功能
- 完全本地实现，无外部 API 依赖
- 通过 Ollama 使用 Llama 3.1 提供支持
- 为每个用户提供个人记忆空间
- 使用 Nomic Embed 在本地生成 embedding
- 使用 Qdrant 进行 vector storage

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory
```

2. 安装所需依赖：

```bash
cd awesome-llm-apps/rag_tutorials/local_rag_agent
pip install -r requirements.txt
```

3. 在本地安装并启动 [Qdrant](https://qdrant.tech/documentation/guides/installation/) vector database

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. 安装 [Ollama](https://ollama.com/download) 并拉取 Llama 3.1
```bash
ollama pull llama3.1
```

5. 运行 Streamlit App
```bash
streamlit run local_chatgpt_memory.py
```