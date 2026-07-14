# 🚀 Multi-MCP Intelligent Assistant

Multi-MCP Intelligent Assistant 是一个强大的生产力工具，集成多个 Model Context Protocol (MCP) servers，通过自然语言交互无缝访问 GitHub、Perplexity、Calendar 和 Gmail 服务。这个高级 AI 助手由 Agno 的 AI Agent 框架驱动，旨在成为你数字工作空间中的生产力倍增器。

## 功能

- **Multi-Agent System**
    - **GitHub Integration**：完整的仓库管理、issue 跟踪和代码分析
    - **Perplexity Research**：实时网页搜索和信息收集
    - **Calendar Management**：事件排期和会议协调
    - **Gmail Integration**：邮件管理和沟通工作流

- **Core Capabilities**：
  - 仓库管理（create、clone、fork、search）
  - Issue & PR 工作流（create、update、review、merge、comment）
  - 实时网页搜索和研究
  - 事件排期和可用时间管理
  - 邮件整理和自动响应
  - 跨平台工作流自动化

- **Advanced Features**：
  - 带流式响应的交互式 CLI
  - 对话记忆和上下文保留
  - 用于复杂工作流的工具链式调用
  - 会话专属的 user 和 session IDs
  - Markdown 格式响应
  - 主动工作流建议

- **Productivity Focus**：
  - 跨平台自动化（GitHub issues → Calendar events）
  - 研究驱动的开发工作流
  - 项目管理集成
  - 文档和知识分享

## 如何运行

按以下步骤设置并运行应用：

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/mcp_ai_agents/multi_mcp_agent
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **验证 Node.js 安装**（MCP servers 需要）：
    ```bash
    node --version
    npm --version
    npx --version
    ```
    如果未安装 Node.js，请从 [nodejs.org](https://nodejs.org/) 下载

4. **设置你的 API keys**：
    在项目目录中创建 `.env` 文件，并加入以下变量：
    ```env
    OPENAI_API_KEY=your-openai-api-key
    OPENAI_BASE_URL=https://rehdasu.cn/v1
    GITHUB_PERSONAL_ACCESS_TOKEN=your-github-token
    PERPLEXITY_API_KEY=your-perplexity-api-key
    ```

    - 从这里获取 OpenAI API key：https://platform.openai.com/api-keys
    - 从这里获取 GitHub Personal Access Token：https://github.com/settings/tokens（需要 `repo`、`user` 和 `admin:org` scopes）
    - 从这里获取 Perplexity API key：https://www.perplexity.ai/
    - 根据你的设置要求配置 OpenAI MCP Headers

5. **运行 Multi-MCP Agent**：
    ```bash
    python multi_mcp_agent.py
    ```

6. **开始交互**：
    - 助手会验证你的环境变量
    - 生成唯一的 user 和 session IDs
    - 初始化到所有 MCP servers 的连接
    - 启动交互式 CLI 界面

## 使用

1. **Environment Validation**：助手会自动检查所有必需的 API keys 和环境变量
2. **Session Management**：每个会话都会获得唯一 user 和 session IDs，用于跟踪和上下文
3. **Interactive Commands**：使用自然语言与集成服务交互：

### 示例命令

**GitHub 操作**：
- "Show my recent GitHub repositories"
- "Create a new issue in my project repo"
- "Search for Python code in my repositories"
- "Review the latest pull requests"

**研究与信息**：
- "Search for the latest AI developments"
- "What are the trending topics in machine learning?"
- "Find documentation for FastAPI"
- "Research best practices for microservices"

**Calendar 管理**：
- "Schedule a meeting for next week"
- "Show my upcoming appointments"
- "Find available time slots for a 2-hour meeting"

**跨平台工作流**：
- "Create a GitHub issue and schedule a follow-up meeting"
- "Research a topic and create a summary document"
- "Find trending repositories and add them to my watchlist"

4. **Session Control**：输入 'exit'、'quit' 或 'bye' 结束会话

## 架构

Multi-MCP Agent 利用：
- **Agno Framework**：用于智能体编排和工具管理
- **OpenAI GPT-4o**：作为核心语言模型
- **MCP Servers**：用于外部服务集成
- **Async Architecture**：用于高效并发操作
- **Memory System**：用于上下文保留和对话历史

## 说明

该助手使用 Node.js packages 连接到多个 MCP servers。请确保你有稳定的互联网连接，并为所有服务准备有效的 API keys。工具链式调用能力支持跨多个平台的复杂工作流，使其成为开发者和专业人士的强大生产力倍增器。
