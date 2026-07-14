# 🔍 AI SEO Audit Team

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-seo-audit-team-with-gemini)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个 AI SEO Audit Team。**

**AI SEO Audit Team** 是一个基于 Google ADK 构建的自主多智能体工作流。它接收网页 URL，抓取实时页面，研究实时 SERP 竞争情况，并生成一份精炼且按优先级排序的 SEO 优化报告。该应用使用 **通过 MCP (Model Context Protocol) 接入的 Firecrawl** 进行准确页面抓取，并使用 Google 的 Gemini 2.5 Flash 进行分析和报告生成。

## 功能

- **端到端页面 SEO 评估**
  - 自动抓取任意公开 URL (Firecrawl MCP)
  - 对标题、heading、内容深度、内部/外部链接和技术信号进行结构化审计
- **竞争性 SERP 情报**
  - 针对推断出的主要关键词进行 Google Search 研究
  - 分析头部竞争对手、内容格式、标题模式和常见问题
- **可执行建议**
  - 带原因和预期影响的优先级优化路线图
  - 关键词策略、schema 机会、内部链接想法和衡量计划
  - 可直接交给相关方或用于创建工单的清晰 Markdown 报告
- **ADK Dev UI 集成**
  - 每个智能体步骤的 Trace 视图（抓取 → SERP → 报告）
  - 通过 `.env` 轻松管理环境变量

## 智能体工作流

| 步骤 | 智能体 | 职责 |
| --- | --- | --- |
| 1 | **Page Auditor Agent** | 调用 `firecrawl_scrape`，检查页面结构，总结技术/内容信号，并推断目标关键词。 |
| 2 | **Serp Analyst Agent** | 消化 SERP 数据，提取模式、机会、PAA 问题和差异化角度。 |
| 3 | **Optimization Advisor Agent** | 将审计和 SERP 洞察合并为 Markdown 报告，给出清晰优先级和后续步骤。 |

所有智能体都使用 ADK 的 `SequentialAgent` 顺序运行，并通过共享 session 在阶段之间传递状态。

## 要求

### 系统要求
- **Python 3.10+**，用于 Google ADK
- **Node.js**（用于通过 npx 运行 Firecrawl MCP server）

### Python 依赖

安装 Python 依赖：

```bash
pip install -r requirements.txt
```

### API Keys

你需要有效的 API keys：

- `GOOGLE_API_KEY` – Gemini (Google AI Studio)，用于 LLM + Google Search
- `FIRECRAWL_API_KEY` – Firecrawl MCP server（[在这里获取](https://firecrawl.dev/app/api-keys)）

设置环境变量（例如添加到 shell profile，或在终端中使用 `export`）：

```bash
export GOOGLE_API_KEY=your_gemini_key
export FIRECRAWL_API_KEY=your_firecrawl_key
```

或者，如果你愿意，也可以把这些变量放进 `.env` 文件。

## 使用 ADK Dev UI 运行应用

1. **激活你的环境**（可选但推荐）：
   ```bash
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_seo_audit_team
   ```

2. **安装依赖**（如果尚未安装）：
   ```bash
   pip install -r requirements.txt
   ```

3. 从项目根目录**启动 ADK web UI**：
   ```bash
   adk web
   ```

4. 在 UI 中：
   - 选择 `ai_seo_audit_team` 应用。
   - 按提示提供目标 URL。
   - 在 **Trace** 面板中观察智能体执行过程（Firecrawl → Google Search → Report）。

## 使用建议

- 确保目标 URL 无需认证即可公开访问。
- 该工作流针对每次运行一个 URL 做了优化；每次独立审计请启动一个新 session。
- 最终报告可以直接复制到文档、工单中，或分享给相关方。

## 文件夹结构

```
ai_seo_audit_team/
├── agent.py          # Multi-agent workflow definitions
├── requirements.txt  # Minimal dependencies
├── __init__.py       # Module initialization
└── README.md         # You are here
```

## 后续步骤与可扩展性

- 通过 ADK Eval Sets 添加自动化评估，用于回归测试。
- 将 Markdown 报告接入 Slack/email 连接器或工单系统。
- 如果你偏好非 Google 搜索 API，可以替换为其他 SERP 提供方（Serper、Tavily）。
- 使用共享 session state 扩展更多智能体（例如内容简报生成器、schema builder）。

祝审计顺利！🚀
