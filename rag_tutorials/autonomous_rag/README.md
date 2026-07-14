# 🤖 AutoRAG: Autonomous RAG with GPT-4o and Vector Database

**🎓 免费分步教程**

**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-autonomous-rag-app-using-gpt-4o-and-vector-database)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这个 Streamlit 应用使用 OpenAI 的 GPT-4o 模型和 PgVector 数据库，实现了一个 Autonomous Retrieval-Augmented Generation (RAG，检索增强生成) 系统。它允许用户上传 PDF 文档，将其加入知识库，并结合知识库和 Web 搜索中的上下文向 AI assistant 提问。
功能

### 功能
- 用于与 AI assistant 交互的聊天界面
- PDF 文档上传与处理
- 使用 PostgreSQL 和 Pgvector 集成知识库
- 使用 DuckDuckGo 提供 Web 搜索能力
- 持久化存储 assistant 数据和对话

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/autonomous_rag
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 确保 PgVector Database 正在运行：
该 app 期望 PgVector 运行在 [localhost:5532](http://localhost:5532/)。如果你的设置不同，请调整代码中的配置。

```bash
docker run -d \
  -e POSTGRES_DB=ai \
  -e POSTGRES_USER=ai \
  -e POSTGRES_PASSWORD=ai \
  -e PGDATA=/var/lib/postgresql/data/pgdata \
  -v pgvolume:/var/lib/postgresql/data \
  -p 5532:5432 \
  --name pgvector \
  phidata/pgvector:16
```

4. 运行 Streamlit App
```bash
streamlit run autorag.py
```
