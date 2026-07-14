## 💬 与 GitHub Repo 聊天

这是一个使用 RAG 与 GitHub Repo 聊天的 LLM 应用，只需 30 行 Python 代码。该应用使用 Retrieval Augmented Generation (RAG)，根据指定 GitHub repository 的内容为问题提供准确答案。

### 功能

- 输入 GitHub Repository 名称
- 围绕 GitHub repository 的内容提问
- 使用 OpenAI API 和 Embedchain 获取准确答案

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_github
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商账号）并获取 API key。

4. 获取你的 GitHub Access Token

- 创建一个具备所需权限的 [personal access token](https://docs.github.com/en/enterprise-server@3.6/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token)，用于访问目标 GitHub repository。

4. 运行 Streamlit App
```bash
streamlit run chat_github.py
```

### 工作原理

- 应用会提示用户输入 OpenAI API key，用于对 OpenAI API 请求进行身份验证。

- 它会使用提供的 GitHub Access Token 初始化 Embedchain App 类实例和 GithubLoader。

- 用户会被提示输入 GitHub repository URL，然后应用会通过 GithubLoader 将其加入 Embedchain app 的知识库。

- 用户可以通过文本输入围绕该 GitHub repository 提问。

- 当用户提出问题时，应用会调用 Embedchain app 的 chat 方法，根据 GitHub repository 的内容生成答案。

- 应用会向用户显示生成的答案。
