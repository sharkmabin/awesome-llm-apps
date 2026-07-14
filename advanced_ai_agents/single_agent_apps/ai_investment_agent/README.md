## 📈 AI 投资智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-ai-investment-agent-with-gpt-4o)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这个 AI 驱动的投资智能体使用 Agno 的 AgentOS framework 构建，可分析股票并生成详细投资报告。通过结合 GPT-5.2 和 Yahoo Finance 数据，该应用提供有价值洞察，帮助你做出明智投资决策。

### 功能
- 比较两只股票的表现
- 获取全面公司信息
- 获取最新公司新闻和分析师建议
- 由 AgentOS 驱动的精美 Web UI

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_investment_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key

- 注册 [OpenAI account](https://platform.openai.com/) 并获取 API key。
- 导出你的 API key：
```bash
export OPENAI_API_KEY="your-api-key-here"
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

4. 运行 AgentOS 应用
```bash
python investment_agent.py
```

5. 打开 Web 浏览器，访问控制台输出中提供的 URL，通过 playground 界面与 AI 投资智能体交互。

6. 连接你的 AgentOS

要通过 AgentOS Control Plane（从浏览器）管理、监控并与你的金融智能体交互，你需要连接正在运行的 AgentOS 实例：

**分步指南：**

- 访问官方文档：[Connecting Your OS](https://docs.agno.com/agent-os/connecting-your-os)
- 按指南步骤注册你的本地 AgentOS 并建立连接。
