# 🐋 Deepseek Local RAG Reasoning Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-local-rag-reasoning-agent-with-deepseek-r1)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这是一个强大的推理智能体，将本地 Deepseek 模型与 RAG 能力结合。该应用使用 Deepseek（通过 Ollama）、Snowflake 生成 embeddings、Qdrant 进行向量存储，并用 Agno 编排智能体；它既支持简单的本地聊天，也支持具备完整文档处理和 Web 搜索能力的高级 RAG 增强交互。

## 功能

- **双运行模式**
  - Local Chat Mode：直接与本地 Deepseek 交互
  - RAG Mode：结合文档上下文和 Web 搜索集成进行增强推理 - llama3.2

- **文档处理** (RAG Mode)
  - PDF 文档上传与处理
  - Web 页面内容提取
  - 自动文本分块和嵌入
  - 向量存储到 Qdrant cloud

- **智能查询** (RAG Mode)
  - 基于 RAG 的文档检索
  - 带阈值过滤的相似度搜索
  - 自动兜底到 Web 搜索
  - 答案来源归因

- **高级能力**
  - Exa AI Web 搜索集成
  - Web 搜索的自定义域名过滤
  - 上下文感知的响应生成
  - 聊天历史管理
  - 思考过程可视化

- **模型特定功能**
  - 灵活的模型选择：
    - Deepseek r1 1.5b（更轻量，适合大多数笔记本电脑）
    - Deepseek r1 7b（能力更强，需要更好的硬件）
  - Snowflake Arctic Embedding model (SOTA) 用于向量嵌入
  - Agno Agent framework 用于编排
  - 基于 Streamlit 的交互式界面

## 前置条件

### 1. Ollama 设置
1. 安装 [Ollama](https://ollama.ai)
2. 拉取 Deepseek r1 model(s)：
```bash
# For the lighter model
ollama pull deepseek-r1:1.5b

# For the more capable model (if your hardware supports it)
ollama pull deepseek-r1:7b

ollama pull snowflake-arctic-embed
ollama pull llama3.2
```

### 2. Qdrant Cloud 设置（用于 RAG Mode）
1. 访问 [Qdrant Cloud](https://cloud.qdrant.io/)
2. 创建账号或登录
3. 创建新的 cluster
4. 获取你的凭证：
   - Qdrant API Key：可在 API Keys 区域找到
   - Qdrant URL：你的 cluster URL（格式：`https://xxx-xxx.cloud.qdrant.io`）

### 3. Exa AI API Key（可选）
1. 访问 [Exa AI](https://exa.ai)
2. 注册账号
3. 生成用于 Web 搜索能力的 API key

## 如何运行

1. 克隆仓库：
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/deepseek_local_rag_agent
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 运行应用：
```bash
streamlit run deepseek_rag_agent.py
```
