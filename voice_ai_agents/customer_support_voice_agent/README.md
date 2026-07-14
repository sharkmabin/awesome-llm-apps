# 🎙️ Customer Support Voice Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-customer-support-voice-agent)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个由 OpenAI SDK 驱动的客服智能体应用，使用 OpenAI 的 GPT-4o 和 TTS 能力，对关于知识库的问题提供语音响应。系统使用 Firecrawl 爬取文档网站，将内容通过 Qdrant 处理为可搜索的知识库，并为用户查询提供文本和语音响应。

## 功能

- 知识库创建

  - 使用 Firecrawl 爬取文档网站
  - 使用 Qdrant 向量数据库存储并索引内容
  - 使用 FastEmbed 生成嵌入，以支持语义搜索能力
- **AI Agent Team**
  - **Documentation Processor**：分析文档内容，并为用户查询生成清晰简洁的响应
  - **TTS Agent**：将文本响应转换为自然的语音，并带有合适的节奏和重音
  - **Voice Customization**：支持多个 OpenAI TTS voices：
    - alloy, ash, ballad, coral, echo, fable, onyx, nova, sage, shimmer, verse

- **Interactive Interface**
  - 简洁的 Streamlit UI，带侧边栏配置
  - 实时文档搜索和响应生成
  - 内置音频播放器，并支持下载
  - 用于系统初始化和查询处理的进度指示器

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/voice_ai_agents/customer_support_voice_agent

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 从 [OpenAI Platform](https://platform.openai.com) 获取 OpenAI API key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - 从 [Qdrant Cloud](https://cloud.qdrant.io) 获取 Qdrant API key 和 URL
   - 获取用于文档爬取的 Firecrawl API key

3. **运行应用**
   ```bash
   streamlit run ai_voice_agent_docs.py
   ```

4. **使用界面**
   - 在侧边栏输入 API 凭据
   - 输入你想了解的文档 URL
   - 从下拉菜单中选择偏好的 voice
   - 点击 "Initialize System" 处理文档
   - 提问并接收文本和语音响应

## 功能详情

- **Knowledge Base Creation**
  - 从你的文档构建可搜索的知识库
  - 保留文档结构和元数据
  - 支持多页面爬取（默认配置限制为 5 页）

- **Vector Search**
  - 使用 FastEmbed 生成嵌入
  - 通过语义搜索能力查找相关内容
  - 使用 Qdrant 进行高效文档检索

- **Voice Generation**
  - 使用 OpenAI 的 TTS models 进行高质量文本转语音
  - 多种 voice 选项用于自定义
  - 自然语音模式，带有适当节奏和重音
