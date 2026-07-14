## 🎙️ Voice RAG with OpenAI SDK

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-voice-rag-agent)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

该脚本演示如何使用 OpenAI 的 SDK 和 Streamlit 构建支持语音的 Retrieval-Augmented Generation (RAG) 系统。该应用允许用户上传 PDF 文档、提出问题，并使用 OpenAI 的文本转语音能力接收文本和语音响应。

### 功能

- 使用 OpenAI 的 SDK 创建支持语音的 RAG 系统
- 支持 PDF 文档处理和分块
- 使用 Qdrant 作为向量数据库，实现高效相似度搜索
- 实现带多种语音选项的实时文本转语音
- 提供用户友好的 Streamlit 界面
- 允许下载生成的音频响应
- 支持多文档上传和跟踪

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/voice_rag_openaisdk
```

2. 安装所需依赖：
```bash
pip install -r requirements.txt
```

3. 设置你的 API keys：
- 获取你的 [OpenAI API key](https://platform.openai.com/)
- 设置 [Qdrant Cloud](https://cloud.qdrant.io/) 账号，并获取 API key 和 URL
- 创建包含凭据的 `.env` 文件：
```bash
OPENAI_API_KEY='your-openai-api-key'
OPENAI_BASE_URL=https://rehdasu.cn/v1
QDRANT_URL='your-qdrant-url'
QDRANT_API_KEY='your-qdrant-api-key'
```

4. 运行 Voice RAG 应用：
```bash
streamlit run rag_voice.py
```

5. 打开浏览器并访问控制台输出中提供的 URL，与 Voice RAG 系统交互。

### 工作原理？

1. **Document Processing:**
   - 通过 Streamlit 界面上传 PDF 文档
   - 使用 LangChain 的 RecursiveCharacterTextSplitter 将文档拆分为块
   - 使用 FastEmbed 对每个块进行嵌入，并存储到 Qdrant

2. **Query Processing:**
   - 将用户问题转换为嵌入
   - 从 Qdrant 检索相似文档
   - 处理智能体生成清晰、适合口语表达的响应
   - TTS 智能体为语音合成优化响应

3. **Voice Generation:**
   - 使用 OpenAI 的 TTS 将文本响应转换为语音
   - 用户可以从多个语音选项中选择
   - 音频可以直接播放或下载为 MP3

4. **Features:**
   - 实时音频流
   - 多种语音个性选项
   - 文档来源跟踪
   - 音频响应下载能力
   - 文档处理进度跟踪
