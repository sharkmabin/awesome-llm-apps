# 🌐 Browser MCP Agent

https://github.com/user-attachments/assets/a01e09fa-131b-479a-8df3-2d1a61fd80f3

这是一个 Streamlit 应用，允许你通过 Model Context Protocol (MCP) 和集成 Playwright 的 [MCP-Agent](https://github.com/lastmile-ai/mcp-agent)，使用自然语言命令浏览网站并与其交互。

## 功能

- **Natural Language Interface**：用简单的自然语言命令控制浏览器
- **Full Browser Navigation**：访问网站并在页面间导航
- **Interactive Elements**：点击按钮、填写表单并滚动内容
- **Visual Feedback**：截取网页元素截图
- **Information Extraction**：从网页中提取并总结内容
- **Multi-step Tasks**：通过对话完成复杂的浏览序列

## 设置

### 要求

- Python 3.8+
- Node.js 和 npm（用于 Playwright）
  - 这是关键要求！应用使用 Playwright 控制 headless browser
  - 从 [nodejs.org](https://nodejs.org/) 下载并安装
- OpenAI or Anthropic API Key

### 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp_ai_agents/browser_mcp_agent
   ```

2. 安装所需的 Python 包：
   ```bash
   pip install -r requirements.txt
   ```

3. 验证 Node.js 和 npm 已安装：
   ```bash
   node --version
   npm --version
   ```
   两个命令都应返回版本号。如果没有，请安装 Node.js。

4. 设置你的 API keys。选择以下**一种**方式：

   **a) 通过环境变量（对 OpenAI 最简单）：**
   ```bash
   export OPENAI_API_KEY=your-openai-api-key
   export OPENAI_BASE_URL=https://rehdasu.cn/v1
   ```

   **b) 通过 `mcp_agent.secrets.yaml`（Ollama / 任何自定义 base URL 都需要）：**
   ```bash
   cp mcp_agent.secrets.yaml.example mcp_agent.secrets.yaml
   # edit mcp_agent.secrets.yaml and put your key under openai.api_key
   ```

### 使用本地 Ollama 模型运行

因为 `mcp-agent` 与 OpenAI 兼容端点通信，而 Ollama 在 `http://localhost:11434/v1` 暴露了这样的端点，所以该智能体只需修改配置即可使用本地模型运行，无需改代码或添加额外依赖。参见 [#329](https://github.com/Shubhamsaboo/awesome-llm-apps/issues/329) 中的讨论。

1. 安装并启动 Ollama，然后拉取支持工具调用的模型：
   ```bash
   ollama pull llama3.2
   ollama serve
   ```

2. 编辑 `mcp_agent.config.yaml`，并将 `openai:` block 替换为：
   ```yaml
   openai:
     base_url: "http://localhost:11434/v1"
     default_model: "llama3.2"
   ```

3. 在 `mcp_agent.secrets.yaml` 中设置任意非空 `api_key`（Ollama 会忽略它）：
   ```yaml
   openai:
     api_key: "ollama"
   ```

4. 正常运行即可：`streamlit run main.py`。此路径不需要 `OPENAI_API_KEY` 环境变量。

> 注意：浏览器自动化会受益于具备推理能力的模型。较小的本地模型可能难以处理多步骤 Playwright 任务。

### 运行应用

1. 启动 Streamlit 应用：
   ```bash
   streamlit run main.py
   ```

2. 在应用界面中：
   - 输入你的浏览命令
   - 点击 "Run Command"
   - 查看结果和截图

### 示例命令

#### 基础导航
- "Go to www.mcp-agent.com"
- "Go back to the previous page"

#### 交互
- "Click on the login button"
- "Scroll down to see more content"

#### 内容提取
- "Summarize the main content of this page"
- "Extract the navigation menu items"
- "Take a screenshot of the hero section"

#### 多步骤任务
- "Go to the blog, find the most recent article, and summarize its key points"

## 架构

该应用使用：
- Streamlit 构建用户界面
- MCP (Model Context Protocol) 将 LLM 与工具连接起来
- Playwright 进行浏览器自动化
- [MCP-Agent](https://github.com/lastmile-ai/mcp-agent/) 作为智能体框架
- OpenAI 的模型解释命令并生成响应
