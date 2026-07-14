## 🗞️ AI 新闻记者智能体

这个 Streamlit 应用是一个 AI 驱动的新闻记者智能体，使用 OpenAI GPT-4o 生成高质量文章。它自动化文章研究、写作和编辑流程，让你轻松围绕任意主题创建有吸引力的内容。

### 功能
- 在 Web 上搜索给定主题的相关信息
- 撰写结构良好、信息丰富且有吸引力的文章
- 编辑并优化生成内容，使其达到 New York Times 的高标准

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_journalist_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM provider）并获取 API key。

4. 获取你的 SerpAPI Key

- 注册 [SerpAPI account](https://serpapi.com/) 并获取 API key。

5. 运行 Streamlit 应用
```bash
streamlit run journalist_agent.py
```

### 工作原理？

AI Journalist Agent 使用三个主要组件：
- Searcher：负责基于给定主题生成搜索词，并使用 SerpAPI 在 Web 上搜索相关 URL。
- Writer：使用 NewspaperToolkit 从提供的 URL 中检索文本，并基于提取信息撰写高质量文章。
- Editor：协调 Searcher 和 Writer 之间的工作流，并对生成文章进行最终编辑和优化。
