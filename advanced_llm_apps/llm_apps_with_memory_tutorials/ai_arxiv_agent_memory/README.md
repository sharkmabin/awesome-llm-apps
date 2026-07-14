## 📚 带记忆的 AI Research Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整的分步教程](https://www.theunwindai.com/p/build-ai-research-agent-with-memory-to-search-academic-papers)，学习如何从零开始构建该应用，并了解详细的代码讲解、说明和最佳实践。**

这个 Streamlit 应用实现了一个 AI 驱动的研究助手，帮助用户在 arXiv 上搜索学术论文，同时保留用户兴趣和过往交互的记忆。它使用 OpenAI 的 GPT-4o-mini model 处理搜索结果，使用 MultiOn 进行 web browsing，并使用 Mem0 与 Qdrant 维护用户上下文。

### 功能

- 用于查询 arXiv papers 的搜索界面
- AI 驱动的搜索结果处理，提高可读性
- 持久保存用户兴趣和过往搜索的记忆
- 使用 OpenAI 的 GPT-4o-mini model 进行智能处理
- 使用 Mem0 和 Qdrant 实现记忆存储与检索

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 确保 Qdrant 正在运行：
应用期望 Qdrant 运行在 localhost:6333。如果你的设置不同，请调整代码中的配置。

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

4. 运行 Streamlit App
```bash
streamlit run ai_arxiv_agent_memory.py
```
