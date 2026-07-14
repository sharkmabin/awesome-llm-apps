## 📨 与 Gmail Inbox 聊天

### 🎓 免费分步教程
**👉 [点击这里查看完整的分步教程](https://www.theunwindai.com/p/build-rag-app-to-chat-with-your-gmail-inbox)，学习如何从零开始构建该应用，并了解详细的代码讲解、说明和最佳实践。**

这是一个使用 RAG 与 Gmail 聊天的 LLM 应用，只需 30 行 Python 代码。该应用使用 Retrieval Augmented Generation (RAG)，根据你的 Gmail Inbox 内容为问题提供准确答案。

### 功能

- 连接你的 Gmail Inbox
- 围绕邮件内容提问
- 使用 RAG 和所选 LLM 获取准确答案

### 安装

1. 克隆仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail
```
2. 安装所需依赖

```bash
pip install -r requirements.txt
```

3. 设置你的 Google Cloud 项目并启用 Gmail API：

- 前往 [Google Cloud Console](https://console.cloud.google.com/) 并创建新项目。
- 导航到 "APIs & Services > OAuth consent screen" 并配置 OAuth consent screen。
- 提供必要的 app 信息并发布 OAuth consent screen。
- 启用 Gmail API 并创建 OAuth client ID credentials。
- 下载 JSON 格式的凭据，并将其保存为工作目录中的 `credentials.json`。

4. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商账号）并获取 API key。

4. 运行 Streamlit App

```bash
streamlit run chat_gmail.py
```

