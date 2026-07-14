# 🚀 Google ADK 速成课程

这是一套全面的教程系列，用于从基础到进阶概念学习 Google 的 Agent Development Kit (ADK)。本速成课程旨在帮助你从零开始，逐步掌握如何使用 Google ADK 构建 AI 智能体。

> **📌 注意：本课程已更新为使用新的 Gemini 3 Flash 模型！**<br>
> 本课程中的所有教程都使用 **Gemini 3 Flash** 模型（例如 `gemini-3-flash-preview`）。

## 📚 什么是 Google ADK？

Google ADK (Agent Development Kit) 是一个灵活且模块化的框架，用于**开发和部署 AI 智能体**。它针对 Gemini 和 Google 生态进行了优化，同时也具备**模型无关**和**部署无关**的特性，因此可以与其他框架兼容。

### 主要特性：
- **灵活编排**：使用工作流 智能体 或由 LLM 驱动的动态路由来定义工作流
- **多 智能体 架构**：通过多个专用 智能体 构建模块化应用
- **丰富的工具生态**：使用预构建工具、创建自定义函数，或集成第三方库
- **可部署就绪**：将 智能体 容器化并部署到任意位置
- **内置评估**：系统化评估 智能体 性能
- **安全与保障**：为可信 智能体 提供内置模式

## 🎯 学习路径

本速成课程通过动手教程覆盖 Google ADK 的核心概念：

### 📚 **教程**

1. **[1_starter_agent](./1_starter_agent/README.md)** - 你的第一个 ADK 智能体
   - 基础 智能体 创建
   - 理解 ADK 工作流
   - 简单文本处理

2. **[2_model_agnostic_agent](./2_model_agnostic_agent/README.md)** - 模型无关的 智能体 开发
   - **[2.1 OpenAI 智能体](./2_model_agnostic_agent/README.md)** - OpenAI 集成
   - **[2.2 Anthropic Claude 智能体](./2_model_agnostic_agent/README.md)** - Claude 集成

3. **[3_structured_output_agent](./3_structured_output_agent/README.md)** - 类型安全的响应
   - **[3.1 Customer Support Ticket 智能体](./3_structured_output_agent/3_1_customer_support_ticket_agent/README.md)** - Pydantic schemas
   - **[3.2 Email 智能体](./3_structured_output_agent/3_2_email_agent/README.md)** - 结构化数据校验

4. **[4_tool_using_agent](./4_tool_using_agent/README.md)** - 带工具的 智能体
   - **[4.1 Built-in 工具](./4_tool_using_agent/4_1_builtin_tools/README.md)** - Search、Code Execution
   - **[4.2 Function 工具](./4_tool_using_agent/4_2_function_tools/README.md)** - 自定义 Python 函数
   - **[4.3 Third-party 工具](./4_tool_using_agent/4_3_thirdparty_tools/README.md)** - LangChain、CrewAI
   - **[4.4 MCP 工具](./4_tool_using_agent/4_4_mcp_tools/README.md)** - MCP 工具 集成

5. **[5_memory_agent](./5_memory_agent/README.md)** - 记忆与会话管理
   - **[5.1 In-Memory Conversation](./5_memory_agent/5_1_in_memory_conversation_agent/README.md)** - 基础会话管理
   - **[5.2 Persistent Conversation](./5_memory_agent/5_2_persistent_conversation_agent/README.md)** - 使用 SQLite 进行数据库存储

6. **[6_回调](./6_回调/README.md)** - 回调模式与监控
   - **[6.1 智能体 Lifecycle 回调](./6_回调/6_1_agent_lifecycle_回调/README.md)** - 监控 智能体 创建与清理
   - **[6.2 LLM Interaction 回调](./6_回调/6_2_llm_interaction_回调/README.md)** - 跟踪模型请求与响应
   - **[6.3 工具 Execution 回调](./6_回调/6_3_tool_execution_回调/README.md)** - 监控工具调用与结果

7. **[7_plugins](./7_plugins/README.md)** - 用于横切关注点的插件系统
   - 全局回调管理
   - 请求/响应修改
   - 错误处理与日志记录
   - 使用情况分析与监控

8. **[8_simple_multi_agent](./8_simple_multi_agent/README.md)** - 多 智能体 编排
   - **[8.1 Multi-智能体 Researcher](./8_simple_multi_agent/README.md)** - 使用专用 智能体 的研究流水线
   - 带子 智能体 的协调器 智能体
   - 顺序工作流：Research → Summarize → Critique
   - Web search 集成与综合分析

9. **9_multi_agent_patterns** - 多 智能体 模式
   - **[9.1 Sequential 智能体](./9_multi_agent_patterns/9_1_sequential_agent/README.md)** — 子 智能体 的确定性流水线（例如 Draft → Critique → Improve）
   - **[9.2 Loop 智能体](./9_multi_agent_patterns/9_2_loop_agent/README.md)** — 具有明确停止条件的迭代优化（最大迭代次数或退出工具）。一个 tweet 创作循环演示了该模式。
   - **[9.3 Parallel 智能体](./9_multi_agent_patterns/9_3_parallel_agent/README.md)** — 并发执行多个子 智能体 并合并结果。

## 🛠️ 前置条件

开始本速成课程前，请确保你具备：

- 已安装 **Python 3.11+**
- 来自 [Google AI Studio](https://aistudio.google.com/) 的 **Google AI API Key**
- 对 Python 和 API 有基本了解

## 📖 如何使用本课程

每个教程都采用一致的结构：

- **README.md**：概念说明和学习目标
- **Python file**：包含 智能体 实现和 Streamlit app
- **requirements.txt**：教程所需依赖

### 学习方法：
1. **阅读 README** 来理解概念
2. **查看代码** 来了解实现
3. **运行示例** 来观察实际效果
4. **修改代码进行实验**
5. **准备好后进入下一个教程**

## 🎯 教程特色

每个教程都包含：
- ✅ **清晰的概念说明**
- ✅ **最小化且可运行的代码示例**
- ✅ **真实场景用例**
- ✅ **分步说明**
- ✅ **最佳实践和技巧**

## 📚 其他资源

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Reference](https://ai.google.dev/docs)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## 🤝 贡献

欢迎贡献改进、bug 修复或额外教程。每个教程都应：
- 自包含且可运行
- 包含清晰文档
- 遵循既有结构
- 使用最小化且易于理解的代码
