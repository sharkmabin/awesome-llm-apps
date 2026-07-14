## 🔎 与 Arxiv 研究论文聊天
这个 Streamlit 应用让你可以使用 GPT-4o 与 arXiv 进行交互式对话。arXiv 是一个庞大的学术论文仓库；借助这个 RAG 应用，你可以轻松访问并探索其中丰富的知识。

### 功能
- 与 arXiv 进行对话式交互
- 访问并探索大量研究论文
- 使用 OpenAI GPT-4o 生成智能回答

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/chat_with_X_tutorials/chat_with_research_papers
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
streamlit run chat_arxiv.py
```