# RAG Agent with Cohere ⌘R

这是一个 RAG Agentic 系统，使用 Cohere 的新模型 Command-r7b-12-2024、Qdrant 进行向量存储、Langchain 实现 RAG，并使用 LangGraph 进行编排。该应用允许用户上传文档、针对文档提问，并在需要时兜底到 Web 搜索以获取 AI 驱动的响应。

## 功能

- **文档处理**
  - PDF 文档上传与处理
  - 自动文本分块和嵌入
  - 向量存储到 Qdrant cloud

- **智能查询**
  - 基于 RAG 的文档检索
  - 带阈值过滤的相似度搜索
  - 未找到相关文档时自动兜底到 Web 搜索
  - 答案来源归因

- **高级能力**
  - DuckDuckGo Web 搜索集成
  - 用于 Web research 的 LangGraph agent
  - 上下文感知的响应生成
  - 长答案摘要

- **模型特定功能**
  - Command-r7b-12-2024 model 用于 Chat 和 RAG
  - cohere embed-english-v3.0 model 用于 embeddings
  - 来自 langgraph 的 create_react_agent function
  - DuckDuckGoSearchRun 工具用于 Web 搜索

## 前置条件

### 1. Cohere API Key
1. 前往 [Cohere Platform](https://dashboard.cohere.ai/api-keys)
2. 注册或登录你的账号
3. 前往 API Keys 区域
4. 创建新的 API key

### 2. Qdrant Cloud 设置
1. 访问 [Qdrant Cloud](https://cloud.qdrant.io/)
2. 创建账号或登录
3. 创建新的 cluster
4. 获取你的凭证：
   - Qdrant API Key：可在 API Keys 区域找到
   - Qdrant URL：你的 cluster URL（格式：`https://xxx-xxx.aws.cloud.qdrant.io`）


## 如何运行

1. 克隆仓库：
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/rag_agent_cohere
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

```bash
streamlit run rag_agent_cohere.py
```

