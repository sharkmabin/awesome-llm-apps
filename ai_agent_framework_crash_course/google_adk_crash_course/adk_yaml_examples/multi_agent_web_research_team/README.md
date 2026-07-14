# 多智能体 Web Research System（基于 YAML）

这是一个使用 Google ADK 构建的复杂多智能体系统。它使用 Firecrawl MCP 工具进行 Web scraping，并协调专业研究智能体和摘要智能体之间的协作。

## Architecture

该系统由以下部分组成：

1. **Main Coordinator 智能体** (`root_agent.yaml`) - 编排整个工作流
2. **Research 智能体** (`research_agent.yaml`) - 使用 Firecrawl MCP 工具进行 Web scraping 和内容分析
3. **Summary 智能体** (`summary_agent.yaml`) - 创建全面的报告和摘要
4. **Firecrawl MCP Integration** - 使用正确子智能体配置的高级 Web scraping

## Features

- 🔍 **高级 Web Scraping**：使用 Firecrawl MCP 工具进行可靠的内容提取
- 🔬 **智能内容分析**：Research 智能体 提取洞察、模式和关键数据
- 📝 **全面报告生成**：Summary 智能体 创建结构化报告和建议
- 🤖 **多智能体协调**：Main 智能体 无缝编排整个工作流
- 🔐 **安全 API 管理**：通过环境变量管理 Firecrawl API key
- ⚡ **子智能体 MCP 支持**：在子智能体中正确配置 MCP 工具

## Setup

### 前置要求

1. 安装 Google ADK：
   ```bash
   pip install google-adk
   ```

2. 从 [firecrawl.dev](https://firecrawl.dev/) 获取 Firecrawl API key

3. 在 `.env` 文件中设置环境变量：

   **Option A: Google AI Studio（推荐用于开发）**
   ```bash
   GOOGLE_GENAI_USE_VERTEXAI=0
   GOOGLE_API_KEY=<your-google-gemini-api-key>
   FIRECRAWL_API_KEY=<your-firecrawl-api-key>
   ```

   **Option B: Vertex AI（推荐用于生产）**
   ```bash
   GOOGLE_GENAI_USE_VERTEXAI=1
   GOOGLE_CLOUD_PROJECT=<your-gcp-project-id>
   GOOGLE_CLOUD_LOCATION=us-central1
   FIRECRAWL_API_KEY=<your-firecrawl-api-key>
   ```

   **获取 API Keys：**
   - **Google AI Studio**：从 [Google AI Studio](https://aistudio.google.com/) 获取你的 API key
   - **Vertex AI**：使用 [Google Cloud Authentication](https://cloud.google.com/docs/authentication) 设置身份验证
   - **Firecrawl**：从 [Firecrawl](https://firecrawl.dev/) 获取你的 API key

### Installation

1. 进入智能体目录：
   ```bash
   cd ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher
   ```

2. 验证 ADK 安装：
   ```bash
   adk --version
   ```

## Usage

### 运行智能体

选择以下方法之一运行你的智能体：

1. **Web Interface**（推荐用于测试）：
   ```bash
   adk web
   ```

2. **Command Line**：
   ```bash
   adk run
   ```

3. **API Server**（用于集成）：
   ```bash
   adk api_server
   ```

## 智能体配置

### Main 智能体 (`root_agent.yaml`)

协调智能体负责：
- 将任务委派给专业子智能体
- 协调 research 智能体和 summary 智能体
- 综合生成最终的全面报告
- 向子智能体提供清晰指令

### Research 智能体 (`research_agent.yaml`)

专注于 Web scraping 和内容分析：
- **Firecrawl MCP 工具**：使用 `firecrawl_scrape` 和 `firecrawl_search`
- **内容分析**：提取关键发现和洞察
- **模式识别**：识别趋势和关系
- **数据提取**：突出重要引用和数据点
- **研究建议**：建议进一步调查的方向

**可用的 Firecrawl 工具：**
- `firecrawl_scrape`：从单个 URL 抓取内容
- `firecrawl_search`：搜索 Web 以查找相关内容
- `firecrawl_batch_scrape`：高效抓取多个 URL
- `firecrawl_map`：发现网站上的 URL
- `firecrawl_crawl`：全面的网站爬取

### Summary 智能体 (`summary_agent.yaml`)

专注于报告生成：
- 创建执行摘要
- 按主题组织信息
- 生成关键要点
- 提供可执行建议

## 工作流

1. **输入**：用户提供 URL 或研究主题
2. **委派**：Main 智能体 向 research_智能体 传递清晰指令
3. **Web Scraping**：Research 智能体 使用 Firecrawl MCP 工具提取内容
4. **分析**：Research 智能体 分析抓取内容以提取洞察
5. **摘要**：Summary 智能体 创建全面报告
6. **综合**：Main 智能体 将发现整合为最终报告

## Environment Variables

### Google AI Studio Configuration
| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_GENAI_USE_VERTEXAI` | 设置为 0 以使用 Google AI Studio | Yes |
| `GOOGLE_API_KEY` | 来自 AI Studio 的 Google Gemini API key | Yes |
| `FIRECRAWL_API_KEY` | 用于 Web scraping 的 Firecrawl API key | Yes |

### Vertex AI Configuration
| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_GENAI_USE_VERTEXAI` | 设置为 1 以使用 Vertex AI | Yes |
| `GOOGLE_CLOUD_PROJECT` | 你的 Google Cloud Project ID | Yes |
| `GOOGLE_CLOUD_LOCATION` | GCP region（例如 us-central1） | Yes |
| `FIRECRAWL_API_KEY` | 用于 Web scraping 的 Firecrawl API key | Yes |

### Authentication Methods

**Google AI Studio：**
- 简单的 API key 身份验证
- 最适合开发和测试
- 不需要 Google Cloud 设置

**Vertex AI：**
- 企业级身份验证
- 最适合生产部署
- 需要 Google Cloud Project 设置
- 支持 grounding 和 safety settings 等高级功能


## 示例用法

### Web Interface
1. 运行 `adk web`
2. 在浏览器中打开提供的 URL
3. 输入 URL 或研究主题（例如："Scrape and analyze https://example.com" 或 "Research AI trends"）
4. 观察多智能体系统处理你的请求

### Command Line
```bash
adk run
# Enter your research query when prompted
```

## Troubleshooting

### 常见问题

1. **API Key Errors**：确保所有必需 API keys 都已在 `.env` 中设置
2. **ADK Not Found**：确保已安装 ADK，并且已激活 Python environment
3. **Firecrawl Errors**：验证你的 Firecrawl API key 有效且有足够 credits
4. **MCP Connection Issues**：检查 Node.js 和 npm 是否正确安装
5. **Authentication Issues**：
   - **Google AI Studio**：验证你的 API key 有效且拥有正确权限
   - **Vertex AI**：确保已正确设置 Google Cloud 身份验证（`gcloud auth application-default login`）
   - **Project ID**：验证你的 Google Cloud Project ID 对 Vertex AI 是正确的


## References

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [智能体 Config Reference](https://google.github.io/adk-docs/agents/config/)
- [Firecrawl Documentation](https://docs.firecrawl.dev/)
- [MCP 工具](https://google.github.io/adk-docs/tools/mcp-tools/)
