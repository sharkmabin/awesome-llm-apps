# 💼 AI 招聘智能体团队

这是一个 Streamlit 应用，使用多个 AI 智能体模拟全服务招聘团队，自动化并简化招聘流程。每个智能体代表不同的招聘专家角色，从简历分析、候选人评估，到面试安排和沟通协作，共同提供全面招聘解决方案。该系统把技术招聘人员、HR 协调员和日程安排专家的能力整合到一个连贯的自动化工作流中。

## 功能

#### 专业 AI 智能体

- Technical Recruiter Agent：分析简历并评估技术技能
- Communication Agent：处理专业邮件沟通
- Scheduling Coordinator Agent：管理面试安排和协调
- 每个智能体都有特定专长，并协作完成全面招聘


#### 端到端招聘流程
- 自动简历筛选和分析
- 针对岗位的技术评估
- 专业候选人沟通
- 自动面试安排
- 集成反馈系统

## 运行应用前的重要事项

- 为招聘人员创建/使用一个新的 Gmail account
- 为该 Gmail account 启用 2-Step Verification，并生成 App Password
- App Password 是一个 16 位代码（使用时不要带空格），应在这里生成 - [Google App Password](https://support.google.com/accounts/answer/185833?hl=en)。请按步骤生成密码，格式类似 'afec wejf awoj fwrv'（去掉空格后输入到 streamlit app）
- 创建/使用一个 Zoom account，并前往 Zoom App Marketplace 获取 API 凭据：
[Zoom Marketplace](https://marketplace.zoom.us)
- 前往 Developer Dashboard 并创建新 app，选择 Server to Server OAuth 并获取凭据。你会看到 3 个凭据：Client ID、Client Secret 和 Account ID
- 之后，你需要给 app 添加一些 scopes，以便通过邮件创建并发送候选人的 Zoom 链接。
- Scopes 包括 meeting:write:invite_links:admin, meeting:write:meeting:admin, meeting:write:meeting:master, meeting:write:invite_links:master, meeting:write:open_app:admin, user:read:email:admin, user:read:list_users:admin, billing:read:user_entitlement:admin, dashboard:read:list_meeting_participants:admin [最后 3 个是可选的]

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_recruitment_agent_team

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 用于访问 GPT-4o 的 OpenAI API key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - Zoom API 凭据（Account ID、Client ID、Client Secret）
   - 招聘人员邮箱的 Email App Password

3. **运行应用**
   ```bash
   streamlit run ai_recruitment_agent_team.py
   ```

## 系统组件

- **Resume Analyzer Agent**
  - 技能匹配算法
  - 经验验证
  - 技术评估
  - 筛选决策

- **Email Communication Agent**
  - 专业邮件起草
  - 自动通知
  - 反馈沟通
  - 跟进管理

- **Interview Scheduler Agent**
  - Zoom 会议协调
  - 日历管理
  - 时区处理
  - 提醒系统

- **Candidate Experience**
  - 简单上传界面
  - 实时反馈
  - 清晰沟通
  - 精简流程

## 技术栈

- **Framework**：Phidata
- **Model**：OpenAI GPT-4o
- **Integration**：Zoom API、来自 Phidata 的 EmailTools Tool
- **PDF Processing**：PyPDF2
- **Time Management**：pytz
- **State Management**：Streamlit Session State


## 免责声明

该工具旨在辅助招聘流程，但不应完全取代招聘决策中的人工判断。所有自动化决策都应由人工招聘人员审查并最终批准。

## 未来增强

- 与 ATS 系统集成
- 高级候选人评分
- 视频面试能力
- 技能评估集成
- 多语言支持
