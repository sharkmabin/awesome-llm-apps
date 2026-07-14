## 📝 AI 会议准备智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-multi-agent-ai-meeting-preparation-assistant)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这个 Streamlit 应用利用多个 AI 智能体创建全面会议准备材料。它使用 OpenAI 的 GPT-4、Anthropic 的 Claude 和用于 Web 搜索的 Serper API，生成上下文分析、行业洞察、会议策略和高管简报。

### 功能

- 用于全面会议准备的多智能体 AI 系统
- 使用 OpenAI 的 GPT-4 和 Anthropic 的 Claude models
- 使用 Serper API 提供 Web 搜索能力
- 生成详细上下文分析、行业洞察、会议策略和高管简报

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_meeting_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 Anthropic API Key

- 注册 [Anthropic account](https://console.anthropic.com)（或你选择的 LLM provider）并获取 API key。

4. 获取你的 SerpAPI Key

- 注册 [Serper API account](https://serper.dev/) 并获取 API key。

5. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM provider）并获取 API key。

6. 运行 Streamlit 应用
```bash
streamlit run meeting_agent.py
```