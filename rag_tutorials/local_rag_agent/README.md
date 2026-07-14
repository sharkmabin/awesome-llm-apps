## 🦙 Local RAG Agent with Llama 3.2

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-local-rag-agent)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

该应用通过 Ollama 使用 Llama 3.2，并以 Qdrant 作为向量数据库，实现了一个 Retrieval-Augmented Generation (RAG，检索增强生成) 系统。使用 Agno v2.0 构建。


### 功能
- 完全本地的 RAG 实现
- 通过 Ollama 由 Llama 3.2 提供能力
- 使用 Qdrant 进行向量搜索
- 交互式 AgentOS interface
- 无外部 API 依赖
- 使用 Agno v2.0 Knowledge class 进行文档管理

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
```

2. 安装所需依赖：

```bash
cd awesome-llm-apps/rag_tutorials/local_rag_agent
pip install -r requirements.txt
```

3. 在本地安装并启动 [Qdrant](https://qdrant.tech/) 向量数据库

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. 安装 [Ollama](https://ollama.com/download)，并拉取用于 LLM 的 Llama 3.2，以及作为 OllamaEmbedder embedder 的 OpenHermes
```bash
ollama pull llama3.2
ollama pull openhermes
```

5. 运行 AI RAG Agent
```bash
python local_rag_agent.py
```

6. 打开浏览器并访问控制台输出中提供的 URL（通常为 `http://localhost:7777`），通过 AgentOS interface 与 RAG 智能体交互。

### 注意
- 知识库会在首次运行时加载 Thai Recipes PDF。首次运行后，你可以注释掉 `knowledge_base.add_content()` 行以避免重复加载。
- AgentOS interface 提供用于与智能体交互的 Web-based UI。

