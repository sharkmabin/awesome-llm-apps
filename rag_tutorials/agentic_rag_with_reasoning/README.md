# 🧐 Agentic RAG with Reasoning

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-agentic-rag-app-with-reasoning)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这是一个复杂的 RAG 系统，使用 Agno、Gemini 和 OpenAI 展示 AI 智能体的分步推理过程。该实现允许用户添加 Web 来源、提出问题，并实时观察具备推理能力的智能体思考过程。


## 功能

1. 交互式知识库管理
- 为 Web 内容动态添加 URL
- 默认知识来源：MCP vs A2A Protocol article
- 使用 LanceDB 进行持久化向量数据库存储
- 通过 session state 跟踪，防止重复加载 URL


2. 透明的推理过程
- 实时显示智能体的思考步骤
- 并排查看推理过程和最终答案
- 清晰呈现 RAG 流程


3. 高级 RAG 能力
- 使用 OpenAI embeddings 进行向量搜索，实现语义匹配
- 带引用的来源归因


## 智能体配置

- Gemini 2.5 Flash 用于语言处理
- OpenAI embedding model 用于向量搜索
- ReasoningTools 用于分步分析
- 可自定义智能体指令
- 默认知识来源：MCP vs A2A Protocol article

## 前置条件

你需要以下 API keys：

1. Google API Key

- 在 [aistudio.google.com](https://aistudio.google.com/apikey) 注册
- 前往 API Keys 区域
- 创建新的 API key

2. OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 在 [platform.openai.com](https://platform.openai.com/) 注册
- 前往 API Keys 区域
- 生成新的 API key

## 如何运行

1. **克隆仓库**：
    ```bash
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd rag_tutorials/agentic_rag_with_reasoning
    ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **运行应用：**
    ```bash
    streamlit run rag_reasoning_agent.py
    ```

4. **配置 API Keys：**

- 在第一个字段中输入 Google API key
- 在第二个字段中输入 OpenAI API key
- 该 app 需要两个 key 才能运行


5. **使用应用：**

- Default Knowledge Source：app 预加载了 MCP vs A2A Protocol article
- Add Knowledge Sources：使用侧边栏向知识库添加 URL
- Suggested Prompts：点击提示词按钮（What is MCP?、MCP vs A2A、Agent Communication）快速提问
- Ask Questions：在主输入字段中输入查询
- View Reasoning：在左侧面板实时查看智能体的思考过程展开
- Get Answers：在右侧面板获取带来源引用的完整响应

## 工作原理

该应用使用基于 Agno v2.0 的复杂 RAG pipeline：

### 知识库设置
- 使用 Agno 的 Knowledge class 从 URL 加载文档
- 使用 OpenAI 的 embedding model 自动对文本进行分块和嵌入
- 向量存储在 LanceDB 中，以便高效检索
- 向量搜索可对相关信息进行语义匹配
- URL 会在 session state 中跟踪，以防重复加载

### 智能体处理
- 用户查询会触发智能体的推理过程
- ReasoningTools 帮助智能体逐步思考
- 智能体在知识库中搜索相关信息
- Gemini 2.5 Flash 生成带引用的完整答案
- 流式事件会实时更新推理和内容

### UI 流程
- 输入 API keys → 知识库加载默认 MCP vs A2A article → 使用建议提示词或自定义提问
- 推理过程显示在左侧面板，答案生成显示在右侧面板
- 引用来源以提高透明度并便于验证
- 所有事件实时流式输出，以改善用户体验
