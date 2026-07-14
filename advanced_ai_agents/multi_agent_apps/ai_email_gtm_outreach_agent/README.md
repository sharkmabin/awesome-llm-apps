### AI Email GTM 外联智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-email-gtm-outreach-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个端到端多智能体 Streamlit 应用，使用 GPT-5 和 Exa 自动化 B2B 外联。它会发现相关公司，找到合适联系人（Founder's Office、GTM/Sales leadership、Partnerships/BD、Product Marketing），研究网站和 Reddit 洞察，并按你选择的风格起草定制邮件。

## 功能

- **多智能体工作流**：
  - **Company Finder**：使用 Exa 发现与你的定位和产品匹配的公司。
  - **Contact Finder**：为每家公司查找 2-3 位相关决策者和邮箱（如有需要，会清晰标记推断邮箱）。
  - **Researcher**：从公司网站和 Reddit 为每家公司提取 2-4 条有趣洞察，以实现真实个性化。
  - **Email Writer**：使用 GPT-5 生成简洁、结构化的外联邮件。

- **操作员控制**：
  - 要定位的 **Number of companies** (1-10)
  - **Email style**：Professional、Casual、Cold 或 Consultative
  - 实时逐阶段进度 UI，以及带清晰分隔的结果

- **安全优先**：
  - API keys 在 Streamlit 侧边栏输入，不会硬编码或提交

## 要求

从 `requirements.txt` 安装依赖：

```bash
pip install -r advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/requirements.txt
```

必需环境变量（通过侧边栏或 shell 设置）：

- `OPENAI_API_KEY`
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- `EXA_API_KEY`

## 如何运行

```bash
streamlit run advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/ai_email_gtm_outreach_agent.py
```

## 使用方法

1. 在左侧边栏输入你的 `OPENAI_API_KEY` 和 `EXA_API_KEY`。
2. 提供目标描述和服务产品。
3. 选择公司数量和邮件风格。
4. 点击 “Start Outreach”。观察阶段：Companies → Contacts → Research → Emails。
5. 审查公司、联系人、研究洞察，并下载或复制建议邮件。

## 备注

- 该应用通过 OpenAI 使用 `gpt-5` model。如果你的账户不可用，请在 `ai_email_gtm_outreach_agent.py` 中切换为你有权限访问的模型。
- Exa 用于 Web 发现；请确保你的 `EXA_API_KEY` 有效。

## 故障排查

- 如果应用卡在某个阶段，请验证 API keys 和网络连接。
- 如果出现 JSON 解析错误，请重新运行该阶段；模型偶尔会在 JSON 周围添加额外文本。
- 如遇速率限制，请减少公司数量。

