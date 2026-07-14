# 🐙 GitHub MCP Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-mcp-github-agent-in-less-than-50-lines-of-code)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个 Streamlit 应用，允许你通过 Model Context Protocol (MCP) 使用自然语言查询来探索和分析 GitHub 仓库。

**✨ 现在使用 GitHub 官方的 [GitHub MCP Server](https://github.com/github/github-mcp-server)！**

## 功能

- **Natural Language Interface**：用自然语言询问关于仓库的问题
- **Comprehensive Analysis**：探索 issues、pull requests、仓库活动和代码统计
- **Interactive UI**：用户友好的界面，包含示例查询和自定义输入
- **MCP Integration**：利用 Model Context Protocol 与 GitHub 的 API 交互
- **Real-time Results**：即时获得关于仓库活动和健康状况的洞察

## 设置

### 要求

- Python 3.8+
- Docker（用于官方 GitHub MCP server）
  - 从 [docker.com](https://www.docker.com/get-started) 下载并安装
  - 启动应用前确保 Docker 正在运行
- OpenAI API Key
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- GitHub Personal Access Token

### 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp-github-agent
   ```

2. 安装所需的 Python 包：
   ```bash
   pip install -r requirements.txt
   ```

3. 验证 Docker 已安装并正在运行：
   ```bash
   docker --version
   docker ps
   ```

4. 获取你的 API keys：
   - **OpenAI API Key**：从 [platform.openai.com/api-keys](https://platform.openai.com/api-keys) 获取
   - **GitHub Token**：在 [github.com/settings/tokens](https://github.com/settings/tokens) 创建，并赋予 `repo` scope

### 运行应用

1. 启动 Streamlit 应用：
   ```bash
   streamlit run github_agent.py
   ```

2. 在应用界面中：
   - 输入你的 OpenAI API key
   - 输入你的 GitHub token
   - 指定要分析的仓库
   - 选择查询类型或自行编写查询
   - 点击 "Run Query"

### 示例查询

#### Issues
- "Show me issues by label"
- "What issues are being actively discussed?"
- "Find issues labeled as bugs"

#### Pull Requests
- "What PRs need review?"
- "Show me recent merged PRs"
- "Find PRs with conflicts"

#### Repository
- "Show repository health metrics"
- "Show repository activity patterns"
- "Analyze code quality trends"
