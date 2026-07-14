## 📄 与 PDF 聊天

### 🎓 免费分步教程
**👉 [点击这里查看完整的分步教程](https://www.theunwindai.com/p/build-an-llm-app-with-rag-using-llama-3-2-running-locally)，学习如何从零开始构建该应用，并了解详细的代码讲解、说明和最佳实践。**

这是一个使用 RAG 与 PDF 聊天的 LLM 应用，只需 30 行 Python 代码。该应用使用 Retrieval Augmented Generation (RAG)，根据上传 PDF 的内容为问题提供准确答案。

### 功能

- 上传 PDF 文档
- 围绕 PDF 内容提问
- 使用 RAG 和所选 LLM 获取准确答案

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/chat_with_X_tutorials/chat_with_pdf
```
2. 安装所需依赖

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商账号）并获取 API key。

4. 运行 Streamlit App
```bash
streamlit run chat_pdf.py
```
### 交互式应用演示
https://github.com/Shubhamsaboo/awesome-llm-apps/assets/31396011/12bdfc11-c877-4fc7-9e70-63f21d2eb977
