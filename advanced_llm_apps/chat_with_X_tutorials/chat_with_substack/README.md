## 📝 与 Substack Newsletter 聊天
这是一个 Streamlit 应用，允许你使用 OpenAI API 和 Embedchain 库与 Substack newsletter 聊天。该应用利用 GPT-4，根据指定 Substack newsletter 的内容为问题提供准确答案。

## 功能
- 输入 Substack 博客 URL
- 围绕 Substack newsletter 的内容提问
- 使用 OpenAI API 和 Embedchain 获取准确答案

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/chat_with_X_tutorials/chat_with_substack
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商账号）并获取 API key。

4. 运行 Streamlit App
```bash
streamlit run chat_substack.py
```