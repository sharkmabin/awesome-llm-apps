# 🔗 Third-party 工具

Third-party 工具 允许你集成来自 LangChain、CrewAI 等框架的**现有工具生态**。通过利用更广泛 AI 社区中经过验证的工具，它们可以大幅扩展 智能体 的能力。

## 🎯 你将学到什么

- **LangChain 集成**：使用 LangChain 丰富的工具库
- **CrewAI 工具**：利用 CrewAI 的专用 智能体 工具
- **工具适配器**：ADK 如何包装外部工具
- **生态优势**：使用成熟工具库的好处
- **最佳实践**：何时以及如何使用 third-party 工具

## 🧠 核心概念：Third-party 工具

Third-party 工具 是**为 ADK 包装的外部库**：
- **LangChain 工具**：Web scraping、document loaders、APIs
- **CrewAI 工具**：Web scraping、文件操作、专用函数
- **Custom Integrations**：任意外部服务或库
- **Wrapper Classes**：ADK 提供适配器以实现无缝集成

### 主要优势
- ✅ **丰富生态**：访问数百个预构建工具
- ✅ **经过验证**：被成千上万开发者使用过的成熟工具
- ✅ **社区支持**：活跃社区和文档
- ✅ **快速开发**：不必重复造轮子

## 🔧 可用 Third-party 集成

### 1. **LangChain 工具**
- **用途**：完整工具生态
- **示例**：Web scraping、文件操作、APIs
- **优势**：成熟且文档完善的工具

### 2. **CrewAI 工具**
- **用途**：专用 智能体 工具
- **示例**：Web scraping、文件操作、内容处理
- **优势**：针对 智能体 工作流s 优化

### 3. **Custom Integrations**
- **用途**：任意外部服务或库
- **示例**：数据库连接器、API clients
- **优势**：无限扩展能力

## 🚀 教程示例

此子示例包含两个实用实现：

### 📍 **LangChain 智能体**
**位置**：`./langchain_agent/`
- **Web Search**：用于实时信息的 DuckDuckGo search 集成
- **Wikipedia 集成**：访问百科知识和文章
- **研究能力**：结合多个来源进行综合研究
- **内容分析**：信息综合和来源引用

### 📍 **CrewAI 智能体**
**位置**：`./crewai_agent/`
- **网站操作**：网站内容搜索和 scraping 能力
- **文件系统工具**：目录搜索和文件读取操作
- **内容提取**：高级 web scraping 和数据提取
- **文档处理**：本地文件分析和内容处理

## 📁 项目结构

```
4_3_thirdparty_tools/
├── README.md                    # This file - third-party tools guide
├── requirements.txt             # Dependencies for third-party tools
├── ../env.example              # Environment variables template (shared)
├── langchain_agent/            # LangChain integration
│   ├── __init__.py
│   └── agent.py               # Agent with LangChain tools
└── crewai_agent/               # CrewAI integration
    ├── __init__.py
    └── agent.py               # Agent with CrewAI tools
```

## 🎯 学习目标

完成此子示例后，你将理解：
- ✅ 如何将 LangChain 工具 与 ADK 集成
- ✅ 如何在 ADK 智能体 中使用 CrewAI 工具
- ✅ Third-party 工具 集成的最佳实践
- ✅ 何时选择 third-party 工具，何时选择 custom 工具
- ✅ 如何处理工具兼容性问题

## 🔗 开始使用

1. **设置环境**：
   ```bash
   cd 4_3_thirdparty_tools

   # Copy the environment template
   cp ../env.example .env

   # Edit .env and add your Google AI API key
   # Get your API key from: https://aistudio.google.com/
   ```

2. **安装依赖**：安装所需 package
   ```bash
   pip install -r requirements.txt
   ```

3. **运行 智能体**：
   ```bash
   # Start the ADK web interface
   adk web

   # In the web interface, select:
   # - langchain_agent: For web search and Wikipedia research
   # - crewai_agent: For website scraping and file operations
   ```

4. **尝试 智能体**：
   - **LangChain 智能体**："Search for latest AI news", "Tell me about machine learning"
   - **CrewAI 智能体**："Scrape content from example.com", "Search for Python files in current directory"

5. **比较方法**：了解每种工具生态的差异和优势

## 💡 专业提示

- **选择成熟工具**：使用维护良好的库
- **阅读文档**：理解工具限制和要求
- **处理依赖**：谨慎管理外部库版本
- **测试集成**：验证工具与 ADK 的兼容性
- **监控性能**：某些工具可能比自定义实现更慢

## 🔧 集成模式

### 1. **LangChain 工具 Wrapper**
```python
from google.adk.tools.langchain_tool import LangchainTool
from langchain_community.tools import DuckDuckGoSearchRun

# Wrap LangChain tool for ADK
search_tool = LangchainTool(DuckDuckGoSearchRun())
```

### 2. **CrewAI 工具 Wrapper**
```python
from google.adk.tools.crewai_tool import CrewaiTool
from crewai_tools import ScrapeWebsiteTool, DirectorySearchTool, FileReadTool

# Basic tool - minimal configuration
scrape_tool = CrewaiTool(
    name="scrape_website",
    description="Scrape and extract content from websites",
    tool=ScrapeWebsiteTool(
        config=dict(
            llm=dict(
                provider="google",  # Use Google instead of default OpenAI
                config=dict(model="gemini-3-flash-preview"),
            ),
        )
    )
)

# Search tool - needs embeddings for semantic search
search_tool = CrewaiTool(
    name="website_search",
    description="Search for content within websites",
    tool=WebsiteSearchTool(
        config=dict(
            llm=dict(
                provider="google",
                config=dict(model="gemini-3-flash-preview"),
            ),
            embedder=dict(
                provider="google",
                config=dict(
                    model="gemini-embedding-001",
                    task_type="retrieval_document",
                ),
            ),
        )
    )
)
```

### 3. **Custom Integration Pattern**
```python
from google.adk.tools import FunctionTool
import external_library

def custom_integration(query: str) -> dict:
    """Integrate with external library."""
    result = external_library.process(query)
    return {"result": result, "status": "success"}

# Use as function tool
tool = FunctionTool(custom_integration)
```

## 🔧 常见 Third-party 工具

### LangChain 工具
- **DuckDuckGoSearchRun**：Web search
- **WebBaseLoader**：Web scraping
- **WikipediaQueryRun**：Wikipedia search
- **PythonREPLTool**：Python code execution
- **ShellTool**：Shell command execution

### CrewAI 工具
- **ScrapeWebsiteTool**：Web scraping 和内容提取
- **DirectorySearchTool**：文件系统搜索和探索
- **FileReadTool**：文件读取和内容分析

### Custom Integrations
- **Database connectors**：SQLAlchemy、MongoDB
- **API clients**：REST、GraphQL
- **File processors**：PDF、Excel、CSV
- **Cloud services**：AWS、GCP、Azure

## 🚨 重要注意事项

- **依赖**：Third-party 工具 会增加外部依赖
- **兼容性**：确保工具版本可与 ADK 配合使用
- **性能**：某些工具可能比自定义实现更慢
- **维护**：外部工具可能变更或被弃用
- **安全性**：校验外部工具的安全性和权限

### 🔧 **CrewAI Model Configuration**
⚠️ **重要**：CrewAI 工具 默认使用 OpenAI models。使用 Google ADK 时，请将它们配置为使用 Google models，以保持一致性：

```python
# ❌ Default - Uses OpenAI models
tool = WebsiteSearchTool()

# ✅ Correct configuration - All tools need both LLM and embeddings
tool = ScrapeWebsiteTool(
    config=dict(
        llm=dict(
            provider="google",
            config=dict(model="gemini-3-flash-preview"),
        ),
        embedder=dict(
            provider="google",
            config=dict(
                model="gemini-embedding-001",
                task_type="retrieval_document",
            ),
        ),
    )
)

# ✅ Same configuration pattern for all tools
tool = DirectorySearchTool(
    config=dict(
        llm=dict(
            provider="google",
            config=dict(model="gemini-3-flash-preview"),
        ),
        embedder=dict(
            provider="google",
            config=dict(
                model="gemini-embedding-001",
                task_type="retrieval_document",
            ),
        ),
    )
)
```

**要点：**
- **LLM Config**：始终设置 `provider="google"`，避免使用 OpenAI 默认值
- **Embeddings**：所有 CrewAI 工具 都需要它，以防回退到 OpenAI
- **可用 providers**：`google`、`openai`、`anthropic`、`ollama`、`llama2` 等

## 🔧 常见使用场景

### Web 和研究
- Web scraping 和内容提取
- 网站内容分析
- 文档处理
- 内容研究和分析

### 文件操作
- 文件系统搜索和探索
- 文件读取和内容分析
- 目录导航
- 本地文件处理

### 开发工具
- Code execution
- 文档搜索
- 版本控制操作
- 测试工具

### Cloud 和服务
- Cloud storage 操作
- Email 和消息传递
- 认证服务
- 监控和日志记录

## 📊 比较：Third-party vs Custom vs Built-in

| 方面 | Third-party | Custom | Built-in |
|--------|-------------|--------|----------|
| **开发时间** | 快 | 慢 | 立即可用 |
| **灵活性** | 中 | 高 | 低 |
| **性能** | 不定 | 高 | 最高 |
| **维护** | 外部 | 内部 | 无 |
| **功能** | 丰富 | 定制 | 基础 |
| **依赖** | 多 | 少 | 无 |
