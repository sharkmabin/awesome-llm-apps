## 🎬 AI 电影制作智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-movie-production-agent-with-claude-3-5-sonnet)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这个 Streamlit 应用是一个 AI 驱动的电影制作助手，使用 Claude 3.5 Sonnet model 帮助你把电影想法变成现实。它自动化剧本写作和选角流程，让你轻松创建有吸引力的电影概念。

### 功能
- 根据你的电影想法、类型和目标受众生成剧本大纲
- 结合演员过往表现和当前档期，为主要角色建议合适演员
- 提供简明电影概念概览

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_movie_production_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 Anthropic API Key

- 注册 [Anthropic account](https://console.anthropic.com)（或你选择的 LLM provider）并获取 API key。

4. 获取你的 SerpAPI Key

- 注册 [SerpAPI account](https://serpapi.com/) 并获取 API key。

5. 运行 Streamlit 应用
```bash
streamlit run movie_production_agent.py
```

### 工作原理？

AI Movie Production Agent 使用三个主要组件：
- **ScriptWriter**：基于给定电影想法和类型，开发带角色描述和关键情节点的吸引人剧本大纲。
- **CastingDirector**：结合过往表现和当前档期，为主要角色建议合适演员。
- **MovieProducer**：监督整个流程，协调 ScriptWriter 和 CastingDirector，并提供简明电影概念概览。
