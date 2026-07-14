# 📠 RAG Agent with Database Routing

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-rag-agent-with-database-routing)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这是一个 Streamlit 应用，演示带智能查询路由的高级 RAG Agent 实现。该系统结合多个专用数据库和智能兜底机制，确保对用户查询给出可靠且准确的响应。

## 功能

- **文档上传**：用户可以上传与特定公司相关的多个 PDF 文档。这些文档会被处理并存储到三个数据库之一：Product Information、Customer Support & FAQ 或 Financial Information。

- **自然语言查询**：用户可以用自然语言提问。系统使用 agno agent 作为路由器，自动将查询路由到最相关的数据库。

- **RAG 编排**：利用 Langchain 编排 retrieval augmented generation 流程，确保检索并呈现给用户的是最相关的信息。

- **兜底机制**：如果数据库中找不到相关文档，就使用带 DuckDuckGo 搜索工具的 LangGraph agent 执行 Web research 并提供答案。

## 如何运行？

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd rag_tutorials/rag_database_routing
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

3. **运行应用**：
   ```bash
   streamlit run rag_database_routing.py
   ```

4. **获取 OpenAI API Key**：获取 OpenAI API key，并在应用中设置。初始化应用使用的语言模型需要该 key。
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

5. **设置 Qdrant Cloud**
- 访问 [Qdrant Cloud](https://cloud.qdrant.io/)
- 创建账号或登录
- 创建新的 cluster
- 获取你的凭证：
   - Qdrant API Key：可在 API Keys 区域找到
   - Qdrant URL：你的 cluster URL（格式：https://xxx-xxx.aws.cloud.qdrant.io）

5. **上传文档**：使用文档上传区域将 PDF 文档添加到目标数据库。

6. **提问**：在查询区域输入问题。应用会将你的问题路由到合适的数据库并提供答案。

## 使用的技术

- **Langchain**：用于 RAG 编排，确保高效检索和生成信息。
- **Agno Agent**：作为路由智能体，用于确定给定查询最相关的数据库。
- **LangGraph Agent**：作为兜底机制，在必要时利用 DuckDuckGo 进行 Web research。
- **Streamlit**：提供用户友好的文档上传和查询界面。
- **Qdrant**：用于管理数据库，高效存储和检索文档 embeddings。

## 工作原理

**1. 查询路由**
系统使用三阶段路由方法：
- 跨所有数据库进行向量相似度搜索
- 对模糊查询使用基于 LLM 的路由
- 对未知主题使用 Web 搜索兜底

**2. 文档处理**
- 从 PDF 自动提取文本
- 带 overlap 的智能文本分块
- 生成向量嵌入
- 高效数据库存储

**3. 答案生成**
- 上下文感知检索
- 智能文档组合
- 基于置信度的响应
- Web research 集成
