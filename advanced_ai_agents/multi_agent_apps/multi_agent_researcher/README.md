## 📰 多智能体 AI 研究员

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-multi-agent-llm-app-with-gpt-4o)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这个 Streamlit 应用让你可以使用由 GPT-4o 驱动的 AI 助手团队，研究 HackerNews 上的热门故事和用户。

### 功能
- 研究 HackerNews 上的热门故事和用户
- 使用专门从事故事和用户研究的 AI 助手团队
- 基于你的研究查询生成博客文章、报告和社交媒体内容

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/multi_agent_researcher
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM provider）并获取 API key。

4. 运行 Streamlit 应用
```bash
streamlit run research_agent.py
```

### 工作原理？

- 运行应用后，系统会提示你输入 OpenAI API key。该 key 用于认证并访问 OpenAI language models。
- 提供有效 API key 后，会创建三个专业 AI 智能体：
    - **HackerNews Researcher**：专门使用 HackerNews API 获取 HackerNews 热门故事。
    - **Web Searcher**：使用 DuckDuckGo search 在 Web 上搜索主题的额外信息。
    - **Article Reader**：使用 newspaper4k tools 从文章 URL 中读取并提取内容。

- 这些智能体在 **HackerNews Team** 下作为协调团队协作，由它编排研究流程。
- 在提供的文本输入字段中输入你的研究查询。它可以是与 HackerNews 故事或用户相关的主题、关键词或具体问题。
- HackerNews Team 遵循结构化工作流：
    1. 首先根据你的查询在 HackerNews 中搜索相关故事
    2. 使用 Article Reader 从故事 URL 中提取详细内容
    3. 利用 Web Searcher 收集额外上下文和信息
    4. 最后提供带标题、摘要和参考链接的深入且有吸引力的总结
- 生成内容会被组织为一篇 Article，包含标题、摘要和参考链接，便于审查和使用。
