# 🎯 教程 4：使用工具的 智能体

欢迎进入工具的世界！本教程将教你创建能够使用**不同类型工具**来执行特定任务的 智能体。正是在这里，你的 智能体 会变得真正强大，并具备执行真实世界操作的能力。

## 🎯 你将学到什么

- **Built-in 工具**：使用 Google ADK 的预构建能力
- **Function 工具**：将自定义 Python 函数创建为工具
- **Third-party 工具**：集成 LangChain、CrewAI 和其他框架
- **MCP 工具**：与 Model Context Protocol 集成

## 🧠 核心概念：ADK 中的工具

工具是 **智能体 可以调用的函数**，用于执行特定任务。可以把它们理解为 智能体 的“手”——它们让 智能体 能够：
- 搜索 web 并访问实时信息
- 执行代码并进行计算
- 调用外部 API 和服务
- 访问数据库和文件系统
- 与其他 AI 框架交互

## 🔧 ADK 中的工具类型

### 1. **Built-in 工具**
Google ADK 提供强大的预构建工具：
- **Search 工具**：Web search 能力
- **Code Execution 工具**：安全运行 Python code
- **RAG 工具**：检索增强生成
- **Cloud 工具**：Google Cloud 集成

*注意：Built-in 工具 仅适用于 Gemini models*

### 2. **Function 工具**
你创建的自定义 Python 函数：
- 数学计算
- 数据处理
- API 调用
- 文件操作
- 业务逻辑

### 3. **Third-party 工具**
与其他框架集成：
- **LangChain 工具**：Web scraping、document loaders 等
- **CrewAI 工具**：专用 智能体 工具
- **Custom Integrations**：任意外部服务

### 4. **MCP 工具**
与 Model Context Protocol 集成：
- **External MCP Servers**：连接到现有 MCP servers
- **Custom MCP Servers**：创建你自己的 MCP server
- **Protocol Communication**：支持 SSE 和 Streamable HTTP

## 🚀 教程结构

本教程包含**四个完整示例**：

### 📍 **示例 1：Built-in 工具**
**位置**：`./4_1_builtin_tools/`
- 学习使用 Google ADK 的预构建工具
- 实现 web search 能力
- 探索 code execution 工具

### 📍 **示例 2：Function 工具**
**位置**：`./4_2_function_tools/`
- 将自定义 Python 函数创建为工具
- 构建数学和实用工具
- 实现 API 集成工具

### 📍 **示例 3：Third-party 工具**
**位置**：`./4_3_thirdparty_tools/`
- 集成 LangChain 工具
- 使用 CrewAI 专用工具
- 创建自定义集成

### 📍 **示例 4：MCP 工具**
**位置**：`./4_4_mcp_tools/`
- 连接到 Model Context Protocol servers
- 使用 filesystem 和 Wikipedia MCP 工具
- 创建自定义 MCP servers

## 📁 项目结构

```
4_tool_using_agent/
├── README.md                    # This tutorial overview
├── 4_1_builtin_tools/          # Built-in tools examples
├── 4_2_function_tools/         # Function tools examples
├── 4_3_thirdparty_tools/       # Third-party tools examples
└── 4_4_mcp_tools/              # MCP tools examples
```

每个示例目录都遵循标准结构：
- **Python file**：包含 智能体 实现和 Streamlit app
- **README.md**：设置和使用文档
- **requirements.txt**：依赖列表

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何有效使用 Google ADK 的 built-in 工具
- ✅ 如何创建并集成自定义 function 工具
- ✅ 如何利用 third-party 工具 ecosystems
- ✅ 如何连接到并创建 MCP servers
- ✅ 何时使用每种工具类型
- ✅ 工具设计与集成的最佳实践

## 💡 专业提示

- **从 Built-ins 开始**：尽可能使用 Google 的工具，它们经过优化
- **清晰描述**：为你的工具编写详细 docstrings
- **错误处理**：始终处理工具中可能出现的错误
- **工具选择**：帮助 AI 理解何时使用每个工具
- **测试**：组合工具前先独立测试每个工具

## 🎯 真实场景应用

使用工具的 智能体 对以下场景非常重要：
- **信息检索**：搜索引擎、知识库
- **数据分析**：处理和分析数据
- **API 集成**：连接外部服务
- **自动化**：执行重复性任务
- **决策**：使用外部数据辅助决策

## 🚨 重要说明

- **模型兼容性**：Built-in 工具 仅适用于 Gemini models
- **工具混用**：不能在同一个 智能体 中混用 built-in 和 custom 工具
- **性能**：Built-in 工具 针对速度进行了优化
- **安全性**：Custom 工具 需要适当校验
