## 🔥 Agentic RAG with EmbeddingGemma

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-local-agentic-rag-app-with-google-embeddinggemma)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这个 Streamlit 应用演示了一个智能体式 Retrieval-Augmented Generation (RAG，检索增强生成) 智能体：使用 Google 的 EmbeddingGemma 生成嵌入，使用 Llama 3.2 作为语言模型，并通过 Ollama 在本地运行。

### 功能

- **本地 AI 模型**：使用 EmbeddingGemma 生成向量嵌入，并使用 Llama 3.2 生成文本
- **PDF 知识库**：动态添加 PDF URL 来构建知识库
- **向量搜索**：使用 LanceDB 进行高效的相似度搜索
- **交互式 UI**：提供美观的 Streamlit 界面，用于添加来源和发起查询
- **流式响应**：实时生成响应，并展示工具调用过程

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/agentic_rag_embedding_gemma
```

2. 安装所需依赖：
```bash
pip install -r requirements.txt
```

3. 确保已安装并运行 Ollama，且具备所需模型：
   - 拉取模型：`ollama pull embeddinggemma:latest` 和 `ollama pull llama3.2:latest`
   - 如果 Ollama server 尚未运行，请启动它

4. 运行 Streamlit app：
```bash
streamlit run agentic_rag_embeddinggemma.py
```
   （注意：app 文件位于根目录）

5. 在浏览器中打开提供的 URL（通常是 http://localhost:8501），即可与 RAG 智能体交互。

### 工作原理

1. **知识库设置**：在侧边栏添加 PDF URL，以加载并索引文档。
2. **嵌入生成**：EmbeddingGemma 创建用于语义搜索的向量嵌入。
3. **查询处理**：对用户查询进行嵌入，并在知识库中搜索。
4. **响应生成**：Llama 3.2 基于检索到的上下文生成答案。
5. **工具集成**：智能体使用搜索工具获取相关信息。

### 要求

- Python 3.8+
- 已安装并运行 Ollama
- 所需模型：`embeddinggemma:latest`、`llama3.2:latest`

### 使用的技术

- **Agno**：用于构建 AI 智能体的框架
- **Streamlit**：Web app 框架
- **LanceDB**：向量数据库
- **Ollama**：本地 LLM server
- **EmbeddingGemma**：Google 的嵌入模型
- **Llama 3.2**：Meta 的语言模型
