## 📊 AI Finance Agent with xAI Grok

该应用创建了一个由 xAI 的 Grok 模型驱动的金融分析智能体，结合实时股票数据和网页搜索能力。它通过交互式 playground 界面提供结构化的金融洞察。

### 功能

- 由 xAI 的 Grok-4 Fast 模型驱动
- 通过 YFinance 进行实时股票数据分析
- 通过 DuckDuckGo 提供网页搜索能力
- 使用表格格式化输出金融数据
- 交互式 playground 界面

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/starter_ai_agents/xai_finance_agent
```

2. 安装所需依赖：

```bash
cd awesome-llm-apps/starter_ai_agents/xai_finance_agent
pip install -r requirements.txt
```

3. 获取你的 xAI API Key

- 注册 [xAI API account](https://console.x.ai/)
- 设置 XAI_API_KEY 环境变量。
```bash
export XAI_API_KEY='your-api-key-here'
```

4. 运行 AI 智能体团队
```bash
python xai_finance_agent.py
```

5. 打开浏览器并访问控制台输出中提供的 URL，通过 playground 界面与 AI 金融智能体交互。

6. 连接你的 AgentOS

要通过 AgentOS Control Plane（从浏览器中）管理、监控并与金融智能体交互，你需要连接正在运行的 AgentOS 实例：

**分步指南：**

- 访问官方文档：[Connecting Your OS](https://docs.agno.com/agent-os/connecting-your-os)
- 按照指南中的步骤注册本地 AgentOS 并建立连接。
