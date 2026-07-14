# 🔥 Firecrawl 智能体 - 使用 MCP 进行高级网页抓取

欢迎使用 **Firecrawl MCP 智能体**！这个强大的 智能体 演示如何通过 Model Context Protocol (MCP)，将 Firecrawl 的高级网页抓取能力与 Google ADK 集成。

## 🌟 你将学到什么

- **Firecrawl 集成**：连接到 Firecrawl 全面的网页抓取平台
- **高级网页抓取**：单页、批处理和整站爬取
- **AI 驱动的提取**：使用 LLM 从网页内容中提取结构化数据
- **研究能力**：通过多来源分析开展深度网页研究
- **真实场景应用**：用于数据提取和研究的实践示例

## 🚀 主要特性

### 🔧 完整工具集
- **单页抓取**：使用高级选项从单个 URL 提取内容
- **批处理**：通过并行处理高效抓取多个 URL
- **网站映射**：发现网站上的所有 URL 以便探索
- **网页搜索**：搜索网页并从结果中提取内容
- **整站爬取**：通过深度控制进行全面的网站分析
- **结构化提取**：使用 AI 从页面中提取特定数据点
- **深度研究**：结合多来源分析开展深入研究
- **LLMs.txt 生成**：为域名创建标准化的 AI 交互指南

### 🌍 高级能力
- **自动限速**：内置重试逻辑和退避策略
- **多种输出格式**：支持 Markdown、HTML 和 JSON
- **内容过滤**：用于内容选择和排除的高级选项
- **移动端/桌面端渲染**：在不同渲染模式之间选择
- **身份认证支持**：处理需要登录凭据的网站
- **JavaScript 渲染**：完整支持动态内容

## 📋 前置要求

### 必需依赖
1. **Node.js**：Firecrawl MCP server 必需
   ```bash
   # Install Node.js if not already installed
   # Visit https://nodejs.org/ for installation instructions
   ```

2. **Firecrawl API Key**：从 [Firecrawl.dev](https://firecrawl.dev) 获取你的 API key
   ```bash
   # Set your API key as an environment variable
   export FIRECRAWL_API_KEY=your_api_key_here
   ```

3. **Google ADK 依赖**：确保安装所需包
   ```bash
   pip install -r ../requirements.txt
   ```

## 🛠️ 设置说明

### 1. 环境配置
```bash
# Set your Firecrawl API key
export FIRECRAWL_API_KEY=fc-your_api_key_here

# Optional: Configure retry settings
export FIRECRAWL_RETRY_MAX_ATTEMPTS=5
export FIRECRAWL_RETRY_INITIAL_DELAY=2000
```

### 2. 安装依赖
```bash
# From the tutorials root directory
pip install -r requirements.txt
```

### 3. 运行 智能体
```bash
# From the tutorials root directory
adk web
```

然后从下拉菜单中选择 `firecrawl_mcp_agent`。

## 🎯 使用示例

### 基础网页抓取
```text
User: "Scrape the homepage of https://example.com"
Agent: Uses firecrawl_scrape to extract clean content in Markdown format
```

### 批量 URL 处理
```text
User: "Extract content from these three articles: [url1, url2, url3]"
Agent: Uses firecrawl_batch_scrape for efficient parallel processing
```

### 网站发现
```text
User: "Find all blog post URLs on https://blog.example.com"
Agent: Uses firecrawl_map to discover and list all available URLs
```

### 网页搜索与提取
```text
User: "Search for research papers on AI Agents in the last 4 weeks and extract key information"
Agent: Uses firecrawl_search to find relevant papers and extract summaries
```

### 结构化数据提取
```text
User: "Extract product details (name, price, description) from this e-commerce page"
Agent: Uses firecrawl_extract with custom schema for structured data
```

### 深度研究
```text
User: "Perform comprehensive research on sustainable energy technologies"
Agent: Uses firecrawl_deep_research for multi-source analysis and synthesis
```

### 网站爬取
```text
User: "Crawl the documentation section of https://docs.example.com"
Agent: Uses firecrawl_crawl with appropriate depth and filtering
```

## 🔧 可用工具

### 核心抓取工具
| 工具 | Purpose | Best For |
|------|---------|----------|
| `firecrawl_scrape` | 单页提取 | 已知 URL、特定页面 |
| `firecrawl_batch_scrape` | 多 URL 处理 | URL 列表、并行提取 |
| `firecrawl_map` | URL 发现 | 探索站点结构 |

### 高级工具
| 工具 | Purpose | Best For |
|------|---------|----------|
| `firecrawl_search` | 网页搜索 + 提取 | 查找相关内容 |
| `firecrawl_crawl` | 整站爬取 | 全面站点分析 |
| `firecrawl_extract` | 结构化数据提取 | 特定数据点 |
| `firecrawl_deep_research` | 多来源研究 | 复杂研究任务 |

### 实用工具
| 工具 | Purpose | Best For |
|------|---------|----------|
| `firecrawl_generate_llmstxt` | LLMs.txt 生成 | AI 交互指南 |
| `firecrawl_check_crawl_status` | 监控爬取进度 | 长时间运行的操作 |
| `firecrawl_check_batch_status` | 监控批处理进度 | 批处理操作跟踪 |

## 💡 最佳实践

### 工具选择指南
- **单个 URL**：使用 `firecrawl_scrape`
- **多个已知 URL**：使用 `firecrawl_batch_scrape`
- **发现 URL**：先使用 `firecrawl_map`
- **搜索网页**：使用 `firecrawl_search`
- **结构化数据**：使用 `firecrawl_extract`
- **深度研究**：使用 `firecrawl_deep_research`
- **整站分析**：使用 `firecrawl_crawl`（设置限制）

### 性能优化
- 对多个 URL 使用批处理操作，而不是逐个抓取
- 为爬取操作设置合适限制，避免超时
- 使用状态检查工具监控长时间运行的操作
- 尊重速率限制，并顾及目标网站

### 内容质量
- 使用 `onlyMainContent: true` 提取干净内容
- 利用内容过滤选项获得更好结果
- 选择合适的输出格式（文本用 Markdown，数据用 JSON）
- 针对特定数据需求使用结构化提取

## ⚙️ 配置选项

### 抓取参数
```python
# Example configuration for scrape operations
{
    "formats": ["markdown"],           # Output format
    "onlyMainContent": True,          # Extract main content only
    "waitFor": 1000,                  # Wait time for page load
    "timeout": 30000,                 # Request timeout
    "mobile": False,                  # Use mobile rendering
    "includeTags": ["article", "main"], # Include specific HTML tags
    "excludeTags": ["nav", "footer"]    # Exclude specific HTML tags
}
```

### 批处理
```python
# Example batch configuration
{
    "maxUrls": 50,                    # Maximum URLs to process
    "parallelLimit": 5,               # Parallel processing limit
    "options": {
        "formats": ["markdown"],
        "onlyMainContent": True
    }
}
```

### 爬取参数
```python
# Example crawl configuration
{
    "maxDepth": 2,                    # Crawl depth limit
    "limit": 100,                     # Maximum pages to crawl
    "allowExternalLinks": False,      # Stay within domain
    "deduplicateSimilarURLs": True    # Remove duplicate content
}
```

## 🚨 重要说明

### 速率限制
- Firecrawl 包含自动速率限制和重试逻辑
- 批处理操作会排队，可能需要一些时间完成
- 对长时间运行的任务要监控操作状态

### 资源管理
- 爬取操作可能消耗较多资源
- 设置合适限制，避免超时或过多 token 使用
- 对大型操作使用批处理状态检查

### API 使用
- 云端操作需要有效的 Firecrawl API key
- 高流量使用场景可考虑自托管部署
- 通过 Firecrawl dashboard 监控额度使用

## 🔍 故障排查

### 常见问题

**连接错误**
```bash
# Check Node.js installation
node --version

# Test Firecrawl MCP server
npx -y firecrawl-mcp
```

**API Key 问题**
```bash
# Verify API key is set
echo $FIRECRAWL_API_KEY

# Test API key validity
curl -H "Authorization: Bearer $FIRECRAWL_API_KEY" https://api.firecrawl.dev/v1/scrape
```

**找不到工具**
- 确保 ADK MCP server 已正确配置
- 检查 Node.js 是否已安装且可访问
- 验证 Firecrawl MCP 包可以安装

### 调试命令
```bash
# Test MCP server connection
npx @modelcontextprotocol/inspector

# Run agent with debug output
adk web --debug
```

## 📚 其他资源

- **[Firecrawl Documentation](https://docs.firecrawl.dev)** - 完整 API 参考
- **[Firecrawl MCP Server](https://github.com/mendableai/firecrawl-mcp-server)** - 源代码和示例
- **[MCP Specification](https://modelcontextprotocol.io/docs/spec)** - 协议细节
- **[ADK MCP Documentation](https://google.github.io/adk-docs/tools/mcp-tools/)** - 集成指南

## 🎯 真实场景应用

### 数据收集与研究
- 市场研究和竞品分析
- 学术研究和论文收集
- 新闻监控和趋势分析
- 产品目录提取
- 社交媒体内容分析

### 内容管理
- 网站迁移和内容审计
- SEO 分析和优化
- 内容质量评估
- 文档提取
- 知识库创建

### 商业智能
- 潜在客户生成和联系方式提取
- 价格监控和比较
- 评论和情感分析
- 行业趋势跟踪
- 法规合规监控
