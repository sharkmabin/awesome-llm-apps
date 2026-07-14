# 👀 RAG App with Hybrid Search

这是一个强大的文档问答应用，利用 Hybrid Search (RAG) 和 Claude 的高级语言能力提供全面答案。该系统使用 RAGLite 实现稳健的文档处理和检索，并使用 Streamlit 提供直观的聊天界面；它将特定文档知识与 Claude 的通用智能无缝结合，提供准确且上下文相关的响应。

## 功能

- **Hybrid Search 问答**
    - 针对文档特定查询提供基于 RAG 的答案
    - 针对通用知识问题兜底到 Claude

- **文档处理**：
  - PDF 文档上传与处理
  - 自动文本分块和嵌入
  - 结合语义匹配和关键词匹配的 hybrid search
  - 通过 reranking 改进上下文选择

- **多模型集成**：
  - Claude 用于文本生成 - 已用 Claude 3 Opus 测试
  - OpenAI 用于 embeddings - 已用 text-embedding-3-large 测试
  - Cohere 用于 reranking - 已用 Cohere 3.5 reranker 测试

## 前置条件

你需要以下 API keys 和数据库设置：

1. **Database**：在 [Neon](https://neon.tech) 创建免费的 PostgreSQL 数据库：
   - 在 Neon 注册/登录
   - 创建新项目
   - 复制连接字符串（类似：`postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`）

2. **API Keys**：
   - [OpenAI API key](https://platform.openai.com/api-keys) 用于 embeddings
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - [Anthropic API key](https://console.anthropic.com/settings/keys) 用于 Claude
   - [Cohere API key](https://dashboard.cohere.com/api-keys) 用于 reranking

## 如何开始？

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/rag_tutorials/hybrid_search_rag
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

3. **安装 spaCy Model**：
   ```bash
   pip install https://github.com/explosion/spacy-models/releases/download/xx_sent_ud_sm-3.7.0/xx_sent_ud_sm-3.7.0-py3-none-any.whl
   ```

4. **运行应用**：
   ```bash
   streamlit run main.py
   ```

## 使用方式

1. 启动应用
2. 在侧边栏输入你的 API keys：
   - OpenAI API key
   - Anthropic API key
   - Cohere API key
   - Database URL（可选，默认使用 SQLite）
3. 点击 "Save Configuration"
4. 上传 PDF 文档
5. 开始提问！
   - 文档特定问题会使用 RAG
   - 通用问题会直接使用 Claude

## 数据库选项

该应用支持多种数据库后端：

- **PostgreSQL**（推荐）：
  - 在 [Neon](https://neon.tech) 创建免费的 serverless PostgreSQL 数据库
  - 获得即时配置和 scale-to-zero 能力
  - 连接字符串格式：`postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`

- **MySQL**:
  ```
  mysql://user:pass@host:port/db
  ```
- **SQLite**（本地开发）：
  ```
  sqlite:///path/to/db.sqlite
  ```

## 贡献

欢迎贡献！请随时提交 Pull Request。
