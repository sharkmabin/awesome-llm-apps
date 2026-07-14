# 📰 Always-on Hacker News Briefing Agent

AgentScout 是一个使用 Google ADK 构建的常驻 Hacker News 简报智能体。它会扫描 Hacker News 上关于 AI 智能体、MCP、coding agents、工作流自动化和 LLM apps 的高信号内容，然后将最佳链接转化为简洁的工程简报。

该应用可以作为交互式 ADK agent 运行，也可以作为定时后端服务运行。你可以使用 ADK Web 手动请求简报，也可以运行 FastAPI scheduler hook，让 Cloud Scheduler 触发每日 Hacker News 简报，并通过 Gmail、Slack、Linear、Jira 或内部摘要工作流发送。

![Always-on Hacker News Briefing Agent architecture](assets/always-on-hn-briefing-agent.png)

## 功能

- **Hacker News monitoring**：从 Hacker News 查找 AI agent、MCP、coding agent、automation 和 LLM app 相关故事。
- **Signal ranking**：根据相关性、points、comments 和首页位置为故事评分。
- **Brief generation**：生成简洁的文本和 HTML 简报，包含摘要、链接和下一步行动。
- **Google ADK agent**：暴露 `root_agent`，让用户可在 ADK Web 中请求简报。
- **Scheduler-ready backend**：包含用于 Cloud Scheduler 或其他自动化系统的 HTTP 和 Pub/Sub endpoints。
- **Gmail and webhook delivery**：当 `dry_run=false` 时，通过 Gmail API 或通用 webhook 发送简报。
- **Safe delivery flow**：默认使用 dry-run 模式，除非显式配置凭据，否则跳过发送。

## 工作原理

1. AgentScout 从确定性示例数据或实时 Hacker News 首页收集故事。
2. 它筛选 AI agent 和 LLM app 主题。
3. 它为工程师和产品构建者排序最有用的故事。
4. 它将每日简报渲染为文本和 HTML。
5. ADK Web、HTTP trigger 或 Pub/Sub push endpoint 返回结果。
6. 如果启用了发送，scheduler API 会通过 Gmail 发送简报，或将其发布到 `AGENTSCOUT_WEBHOOK_URL`。

## 要求

- Python 3.10+
- 用于 ADK Web 的 Gemini API key
- 用于直接邮件发送的可选 Gmail OAuth credentials
- 用于 Slack、Linear、Jira、GitHub Issues、SendGrid 或内部工作流的可选 webhook URL

## 安装

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/always_on_agents/always_on_hn_briefing_agent
pip install -r requirements.txt
export GOOGLE_API_KEY="your_gemini_api_key"
```

## 选项 1：在 ADK Web 中运行

当你想与智能体聊天并手动请求简报时，使用 ADK Web。

```bash
adk web .
```

打开 ADK Web UI 并选择 `always_on_hn_briefing_agent`。

尝试如下 prompts：

```text
Give me today's AgentScout brief.
```

```text
Scout the top 3 Hacker News stories about AI agents and LLM apps.
```

```text
Show me the highest-signal Hacker News items about MCP, coding agents, and workflow automation.
```

## 选项 2：本地运行 Scheduler API

当你希望 AgentScout 像常驻后端服务一样运行时，使用 scheduler API。这也是你可以部署到 Cloud Run 后面并由 Cloud Scheduler 触发的同一接口。

启动 scheduler backend：

```bash
uvicorn scheduler_api:app --host 0.0.0.0 --port 8000
```

在另一个终端中，预览一次不发送的定时运行：

```bash
curl "http://127.0.0.1:8000/agent-scout/dry-run?top_n=3&live=false"
```

以 dry-run 模式触发 scheduler path：

```bash
curl -X POST "http://127.0.0.1:8000/agent-scout/trigger" \
  -H "Content-Type: application/json" \
  -d '{"dry_run": true, "top_n": 5, "live": false}'
```

Dry-run 模式会返回渲染后的简报和发送状态，但不会发送任何内容。

为当前进程启用实时 Hacker News 扫描：

```bash
export AGENTSCOUT_LIVE_HN=true
```

你也可以按请求覆盖 live mode：

```bash
curl -X POST "http://127.0.0.1:8000/agent-scout/trigger" \
  -H "Content-Type: application/json" \
  -d '{"dry_run": true, "top_n": 5, "live": true}'
```

## 选项 3：启用定时发送

发送是 opt-in 的。除非请求体包含 `"dry_run": false` 且已配置一种发送方式，否则 AgentScout 不会发送邮件或调用 webhook。

发送模式行为：

- `AGENTSCOUT_DELIVERY=gmail` 通过 Gmail API 发送。
- `AGENTSCOUT_DELIVERY=webhook` 发布到 `AGENTSCOUT_WEBHOOK_URL`。
- 如果未设置 `AGENTSCOUT_DELIVERY`，当 Gmail 完整配置时 AgentScout 使用 Gmail，否则当配置了 webhook URL 时使用 webhook。

### Gmail 发送

当你希望 AgentScout 将每日简报直接发送到邮箱时，使用 Gmail。创建具有 Gmail API 访问权限的 Google OAuth client，使用 `https://www.googleapis.com/auth/gmail.send` scope 生成 refresh token，然后设置：

```bash
export AGENTSCOUT_DELIVERY="gmail"
export AGENTSCOUT_EMAIL_TO="you@example.com"
export AGENTSCOUT_EMAIL_FROM="you@example.com"
export AGENTSCOUT_GMAIL_CLIENT_ID="your_google_oauth_client_id"
export AGENTSCOUT_GMAIL_CLIENT_SECRET="your_google_oauth_client_secret"
export AGENTSCOUT_GMAIL_REFRESH_TOKEN="your_gmail_refresh_token"

curl -X POST "http://127.0.0.1:8000/agent-scout/trigger" \
  -H "Content-Type: application/json" \
  -d '{"dry_run": false, "top_n": 5, "live": true}'
```

AgentScout 会发送包含纯文本和 HTML 两种版本简报的 multipart email。

### Webhook 发送

当你想将简报路由到 Slack、Linear、Jira、GitHub Issues、SendGrid 或自己的内部工作流时，使用 webhook 发送。

```bash
export AGENTSCOUT_DELIVERY="webhook"
export AGENTSCOUT_WEBHOOK_URL="https://example.com/agent-brief-webhook"
export AGENTSCOUT_WEBHOOK_TOKEN="optional_bearer_token"

curl -X POST "http://127.0.0.1:8000/agent-scout/trigger" \
  -H "Content-Type: application/json" \
  -d '{"dry_run": false, "top_n": 5, "live": true}'
```

webhook 会接收 `subject`、`text`、`html`、`stories` 和 `next_actions`。

## Cloud Scheduler Hook

将 scheduler API 部署到 Cloud Run 或其他 HTTP service 后面，在该环境中配置 Gmail 或 webhook 发送，然后从 Cloud Scheduler 调用以下 endpoints 之一。

直接 HTTP trigger：

```text
https://YOUR_CLOUD_RUN_URL/agent-scout/trigger
```

请求体：

```json
{
  "dry_run": false,
  "top_n": 5,
  "live": true
}
```

测试 schedule 时将 `dry_run` 设置为 `true`。只有在配置好 Gmail 或 webhook 发送后，才将其设置为 `false`。

推荐的工作日简报 schedule：

```text
0 9 * * 1-5
```

Pub/Sub push endpoint：

```text
https://YOUR_CLOUD_RUN_URL/agent-scout/pubsub
```

对于 Pub/Sub push，将相同 JSON payload 作为 base64-encoded message data 发送。

## 示例输出

```json
{
  "subject": "AgentScout Hacker News brief - 2026-06-08",
  "watch_mode": "sample",
  "stories": [
    {
      "title": "Show HN: An open-source framework for reliable AI agent workflows",
      "points": 428,
      "comments": 116,
      "summary": "Framework discussion with practical tradeoffs around orchestration, retries, state, and tool execution."
    }
  ],
  "next_actions": [
    "Open the highest-comment thread and extract objections or implementation patterns."
  ]
}
```
