# 🤔 Agentic RAG with Gemini Flash Thinking

这是一个 RAG Agentic 系统，使用新的 Gemini 2.0 Flash Thinking model 和 gemini-exp-1206、Qdrant 进行向量存储，并用 Agno（之前为 phidata）编排智能体。该应用具备智能查询重写、文档处理和 Web 搜索兜底能力，可提供全面的 AI 驱动响应。

## 功能

- **文档处理**
  - PDF 文档上传与处理
  - Web 页面内容提取
  - 自动文本分块和嵌入
  - 向量存储到 Qdrant cloud

- **智能查询**
  - 查询重写以提升检索效果
  - 基于 RAG 的文档检索
  - 带阈值过滤的相似度搜索
  - 自动兜底到 Web 搜索
  - 答案来源归因

- **高级能力**
  - Exa AI Web 搜索集成
  - Web 搜索的自定义域名过滤
  - 上下文感知的响应生成
  - 聊天历史管理
  - 查询改写智能体

- **模型特定功能**
  - Gemini Thinking 2.0 Flash 用于聊天和推理
  - Gemini Embedding model 用于向量嵌入
  - Agno Agent framework 用于编排
  - 基于 Streamlit 的交互式界面

## 前置条件

### 1. Google API Key
1. 前往 [Google AI Studio](https://aistudio.google.com/apikey)
2. 注册或登录你的账号
3. 创建新的 API key

### 2. Qdrant Cloud 设置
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
cd rag_tutorials/gemini_agentic_rag
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 运行应用：
```bash
streamlit run agentic_rag_gemini.py
```

## 使用方式

1. 在侧边栏配置 API keys：
   - 输入你的 Google API key
   - 添加 Qdrant 凭证
   - （可选）添加用于 Web 搜索的 Exa AI key

2. 上传文档：
   - 使用文件上传器上传 PDF
   - 输入 Web 内容的 URL

3. 提问：
   - 在聊天界面输入查询
   - 查看重写后的查询和来源
   - 在相关时查看 Web 搜索结果

4. 管理你的 session：
   - 按需清除聊天历史
   - 配置 Web 搜索域名
   - 监控已处理文档
