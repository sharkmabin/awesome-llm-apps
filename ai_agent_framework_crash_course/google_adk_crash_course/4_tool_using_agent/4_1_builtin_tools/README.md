# 🔍 Built-in 工具

Google ADK 提供强大的**预构建工具**，这些工具针对性能和可靠性进行了优化。它们可以与 Gemini models 无缝集成，并提供 web search 和 code execution 等核心能力。

## 🎯 你将学到什么

- **Search 工具**：用于实时信息的 web search 能力
- **Code Execution 工具**：安全的 Python code execution 环境
- **工具限制**：理解何时使用 built-in 工具，何时使用 custom 工具
- **最佳实践**：优化 built-in 工具 使用方式

## 🧠 核心概念：Built-in 工具

Built-in 工具 是 **Google ADK 的原生能力**，它们提供：
- **高性能**：针对速度和可靠性优化
- **安全性**：内置安全机制和沙箱
- **Gemini 集成**：与 Google models 深度集成
- **免维护**：无需维护自定义代码

### 重要限制
- ⚠️ **仅限 Gemini Models**：Built-in 工具 仅适用于 Gemini models
- ⚠️ **单一工具类型**：不能在同一个 智能体 中混用 built-in 和 custom 工具
- ⚠️ **自定义能力有限**：功能固定，无法修改行为

## 🔧 可用 Built-in 工具

### 1. **Search 工具**
- **用途**：面向实时信息的 web search
- **使用场景**：新闻、事实、当前事件、研究
- **优势**：快速、准确、结果及时

### 2. **Code Execution 工具**
- **用途**：安全执行 Python code
- **使用场景**：计算、数据处理、算法
- **优势**：安全沙箱环境

### 3. **RAG 工具**（高级）
- **用途**：检索增强生成
- **使用场景**：文档搜索、知识库
- **优势**：高效信息检索

## 🚀 教程示例

此子示例包含两个实用实现：

### 📍 **Search 智能体**
**位置**：`./search_agent/`
- 实现 web search 能力
- 处理实时信息查询
- 演示搜索结果处理

### 📍 **Code Execution 智能体**
**位置**：`./code_exec_agent/`
- 安全执行 Python code
- 进行数学计算
- 动态处理数据

## 📁 项目结构

```
1_builtin_tools/
├── README.md                    # This file - built-in tools guide
├── search_agent/               # Web search implementation
│   ├── __init__.py            # Makes it a Python package
│   ├── agent.py               # Search agent with Search Tool
├── code_exec_agent/           # Code execution implementation
│   ├── __init__.py            # Makes it a Python package
│   ├── agent.py               # Code execution agent
└── requirements.txt           # Dependencies for built-in tools
└── .env.example              # Example API key configuration
```

## 🎯 学习目标

完成此子示例后，你将理解：
- ✅ 如何有效使用 Google ADK 的 Search 工具
- ✅ 如何使用 built-in 工具 实现安全 code execution
- ✅ 何时选择 built-in 工具 而不是自定义方案
- ✅ Built-in 工具 的限制和最佳实践

## 🚀 开始使用

1. **设置环境**：
   ```bash
   cd 4_1_builtin_tools

   # Copy the environment template
   cp env.example .env

   # Edit .env and add your Google AI API key
   # Get your API key from: https://aistudio.google.com/
   ```

2. **安装依赖**：
   ```bash
   # Install required packages
   pip install -r requirements.txt
   ```
3. **运行 智能体**：
   ```bash
   # Start the ADK web interface
   adk web

   # In the web interface, select either:
   # - search_agent: For trying web search capabilities
   # - code_exec_agent: For testing code execution features
   ```

## 💡 专业提示

- **用于实时数据**：非常适合当前信息需求
- **利用 Gemini 集成**：Built-in 工具 针对 Gemini 进行了优化
- **简单更好**：如果 built-in 可用，就不要用 custom 工具 过度复杂化
- **充分测试**：投入生产前理解工具行为

## 🔧 常见使用场景

### Search 工具 应用
- **新闻更新**：获取主题相关的最新新闻
- **事实核查**：验证信息准确性
- **研究**：收集主题信息
- **市场数据**：当前价格、趋势

### Code Execution 应用
- **数学计算**：复杂计算
- **数据分析**：处理和分析数据
- **算法实现**：测试代码逻辑
- **可视化**：生成图表

## 🚨 重要说明

- **模型依赖**：仅适用于 Gemini models
- **不可混用**：不能与 custom 工具 组合
- **生产就绪**：Built-in 工具 已达到企业级可用
- **速率限制**：注意使用限制
