# 🔄 Corrective RAG Agent
这是一个复杂的 Retrieval-Augmented Generation (RAG，检索增强生成) 系统，使用 LangGraph 实现纠错式多阶段工作流。该系统结合文档检索、相关性评分、查询转换和 Web 搜索，提供全面且准确的响应。

## 功能

- **智能文档检索**：使用 Qdrant vector store 进行高效文档检索
- **文档相关性评分**：使用 Claude 4.5 sonnet 评估文档相关性
- **查询转换**：在需要时优化查询，以改进搜索结果
- **Web 搜索兜底**：当本地文档不足时，使用 Tavily API 进行 Web 搜索
- **多模型方法**：结合 OpenAI embeddings 和 Claude 4.5 sonnet 处理不同任务
- **交互式 UI**：使用 Streamlit 构建，便于上传文档和查询

## 如何运行？

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd rag_tutorials/corrective_rag
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

3. **设置 API Keys**：
   你需要获取以下 API keys：
   - [OpenAI API key](https://platform.openai.com/api-keys)（用于 embeddings）
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - [Anthropic API key](https://console.anthropic.com/settings/keys)（用于作为 LLM 的 Claude 4.5 sonnet）
   - [Tavily API key](https://app.tavily.com/home)（用于 Web 搜索）
   - Qdrant Cloud Setup
      1. 访问 [Qdrant Cloud](https://cloud.qdrant.io/)
      2. 创建账号或登录
      3. 创建新的 cluster
      4. 获取你的凭证：
         - Qdrant API Key：可在 API Keys 区域找到
         - Qdrant URL：你的 cluster URL（格式：`https://xxx-xxx.aws.cloud.qdrant.io`）

4. **运行应用**：
   ```bash
   streamlit run corrective_rag.py
   ```

5. **使用应用**：
   - 上传文档或提供 URL
   - 在查询框中输入问题
   - 查看分步的 Corrective RAG 流程
   - 获取完整答案

## 技术栈

- **LangChain**：用于 RAG 编排和 chains
- **LangGraph**：用于工作流管理
- **Qdrant**：用于文档存储的向量数据库
- **Claude 4.5 sonnet**：用于分析和生成的主要语言模型
- **OpenAI**：用于文档 embeddings
- **Tavily**：用于 Web 搜索能力
- **Streamlit**：用于用户界面
