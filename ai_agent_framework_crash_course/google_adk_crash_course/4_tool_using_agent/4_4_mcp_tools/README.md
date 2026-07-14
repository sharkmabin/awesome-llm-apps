# 🌐 MCP 工具集成

欢迎阅读 **Model Context Protocol (MCP)** 集成指南！本示例演示如何通过标准化的 MCP 协议，将你的 ADK 智能体 连接到外部数据源和工具。

## 🎯 你将学到什么

- **MCP 基础**：理解 Model Context Protocol
- **ADK ↔ MCP 集成**：使用 `MCPToolset` 连接 MCP 服务器
- **外部工具访问**：利用 MCP 服务器提供的工具
- **服务器通信**：同时使用本地和远程 MCP 服务器
- **真实场景应用**：结合文件系统和 Wikipedia 的实践示例

## 🧠 核心概念：Model Context Protocol

**Model Context Protocol (MCP)** 是一项开放标准，使 AI 智能体 能够：
- 以一致的方式访问外部数据源
- 使用远程服务器上的工具
- 与各种应用程序通信
- 在多轮交互中保持上下文

### MCP 如何与 ADK 协作

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  ADK Agent  │◄──►│ MCPToolset  │◄──►│ MCP Server  │
│             │    │             │    │             │
│   Gemini    │    │   Bridge    │    │   Tools     │
└─────────────┘    └─────────────┘    └─────────────┘
```

**MCPToolset** 充当桥梁，负责：
- 连接 MCP 服务器（本地或远程）
- 自动发现可用工具
- 将 MCP 工具转换为 ADK 兼容格式
- 管理连接生命周期

## 🔧 集成模式

### 1. **使用外部 MCP 服务器**
连接到现有 MCP 服务器：
- **Filesystem Server**：文件操作
- **Wikipedia Server**：知识检索
- **Database Server**：数据访问
- **API Server**：外部服务集成

### 2. **通信协议**
- **Server-Sent Events (SSE)**：用于远程服务器的实时通信
- **Standard I/O**：用于 MCP 服务器的本地进程通信

## 🚀 本教程中的示例

### 📍 **示例 1：Filesystem 智能体**
**位置**：`./filesystem_agent/`
- 连接到 filesystem MCP server
- 执行文件操作（读取、写入、列出）
- 处理本地文件系统交互
- 使用 Standard I/O 通信

### 🔥 **示例 2：Firecrawl 智能体**
**位置**：`./firecrawl_agent/`
- 连接到 Firecrawl MCP server 以进行高级网页抓取
- 执行单页抓取、批处理和网站爬取
- 通过 AI 驱动的分析提取结构化数据
- 结合多来源综合分析开展深度网页研究
- 使用 Standard I/O 通信并集成云端 API


## 📁 项目结构

```
4_4_mcp_tools/
├── README.md                    # This file - MCP integration guide
├── requirements.txt             # MCP dependencies
├── filesystem_agent/            # Filesystem MCP integration
│   ├── __init__.py             # Package initialization
│   ├── agent.py                # Main agent implementation
│   └── README.md               # Filesystem agent guide
├── firecrawl_agent/             # Firecrawl web scraping integration
│   ├── __init__.py             # Package initialization
│   ├── agent.py                # Main agent implementation
│   └── README.md               # Firecrawl agent guide
```

## 🎯 主要特性

- **无缝集成**：`MCPToolset` 处理所有 MCP 协议细节
- **自动发现**：自动发现工具并使其可用
- **多种协议**：同时支持 stdio 和 SSE 通信
- **错误处理**：为网络和服务器问题提供稳健的错误管理
- **资源管理**：正确清理连接和资源

## 📋 前置要求

运行这些示例前：

1. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置环境**：
   ```bash
   # From the root tutorials directory
   cp env.example .env
   # Edit .env and add your Google AI API key
   ```

3. **用于 MCP 服务器的 Node.js**（用于社区服务器）：
   ```bash
   # Install Node.js if not already installed
   # Required for npm/npx based MCP servers
   ```

## 🔄 工作原理

### 连接流程
1. 使用连接参数**初始化 MCPToolset**
2. **建立连接**到 MCP 服务器
3. 通过 MCP 协议**发现工具**
4. 将工具**适配**为 ADK 格式
5. 在 智能体 对话中**使用工具**
6. 完成后**清理**连接

### 代码示例
```python
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters

# Create MCP toolset for external server
toolset = MCPToolset(
    connection_params=StdioServerParameters(
        command='npx',
        args=['-y', '@modelcontextprotocol/server-filesystem', '/path/to/folder']
    )
)

# Create agent with MCP tools
agent = LlmAgent(
    model='gemini-3-flash-preview',
    name='mcp_agent',
    instruction='Use MCP tools to help users',
    tools=[toolset]
)
```

## 🚀 开始使用

### 快速开始
1. **选择一个示例**进行探索：
   - **Filesystem 智能体**：用于文件操作
   - **Firecrawl 智能体**：用于高级网页抓取和研究

2. **阅读每个示例目录中的指南**

3. **使用 ADK Web 运行**：
   ```bash
   # From the root tutorials directory
   adk web
   ```

## 🔗 示例演练

### Filesystem 智能体 示例
```python
# Connect to filesystem MCP server
toolset = MCPToolset(
    connection_params=StdioServerParameters(
        command='npx',
        args=['-y', '@modelcontextprotocol/server-filesystem', '/path/to/folder']
    )
)

# Ask agent to use filesystem tools
# "List files in the current directory"
# "Read the contents of sample.txt"
```

### Firecrawl 智能体 示例
```python
# Connect to Firecrawl MCP server
toolset = MCPToolset(
    connection_params=StdioServerParameters(
        command='npx',
        args=['-y', 'firecrawl-mcp'],
        env={'FIRECRAWL_API_KEY': 'your_api_key'}
    )
)

# Ask agent to use web scraping tools
# "Scrape the homepage of https://example.com"
# "Find all blog post URLs on https://blog.example.com"
# "Search for recent AI research papers and extract summaries"
# "Extract product details from this e-commerce page: [URL]"
```



## 💡 最佳实践

- **连接管理**：始终正确处理连接生命周期
- **错误处理**：为网络问题实现稳健的错误处理
- **资源清理**：对连接使用合适的清理模式
- **安全性**：验证输入并妥善处理身份认证
- **性能**：在高吞吐场景中考虑连接池

## 🔍 故障排查

### 常见问题
- **连接错误**：检查服务器 URL 和网络连通性
- **找不到工具**：确认服务器正在运行并已暴露工具
- **身份认证**：确保 API key 和凭据正确
- **版本兼容性**：检查 MCP 协议版本兼容性

### 调试命令
```bash
# Test MCP server connection
npx @modelcontextprotocol/inspector

# Check ADK agent logs
adk web --debug
```

## 🔗 下一步

完成本教程后：
- **[Tutorial 4: Memory 智能体](../../5_memory_agent/README.md)** - 添加记忆能力
- **[Tutorial 5: Workflow 智能体](../../7_plugins/README.md)** - 多步骤流程
- **[Tutorial 6: Multi-智能体 System](../../8_simple_multi_agent/README.md)** - 智能体 协作

## 📚 其他资源

- **[MCP Specification](https://modelcontextprotocol.io/docs/spec)** - 协议细节
- **[ADK MCP Documentation](https://google.github.io/adk-docs/tools/mcp-tools/)** - 集成指南
- **[Community MCP Servers](https://github.com/modelcontextprotocol/servers)** - 可直接使用的服务器

## 🎯 真实场景应用

MCP 工具支持：
- **知识检索**：访问 Wikipedia、数据库和文档
- **文件操作**：读取、写入和管理文件与目录
- **API 集成**：连接外部服务和 API
- **数据处理**：转换并分析来自各种来源的数据
- **自定义工具**：在多个 智能体 之间创建和共享专用工具
