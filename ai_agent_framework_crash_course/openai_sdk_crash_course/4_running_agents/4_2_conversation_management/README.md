# 对话管理

演示使用 `to_input_list()` 进行手动对话线程管理，以及使用 会话 进行自动管理。

## 🎯 本示例演示内容

- **手动线程管理**：使用 `result.to_input_list()` 管理对话历史
- **自动会话**：使用 `SQLiteSession` 进行记忆管理
- **对话上下文**：在多轮对话中保持状态
- **线程管理**：对话流程的不同处理方式

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp ../env.example .env
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行智能体**：
   ```python
   import asyncio
   from agent import manual_conversation_example, 会话_conversation_example

   # Test manual conversation management
   asyncio.run(manual_conversation_example())
   ```

## 💡 关键概念

- **to_input_list()**：手动管理对话历史
- **SQLiteSession**：自动持久化对话
- **上下文保留**：保持对话状态
- **会话存储**：内存存储与持久化存储

## 🔗 后续步骤

- [Execution Methods](../4_1_execution_methods/README.md) - 基础执行模式
- [Streaming Events](../4_4_streaming_events/) - 实时处理
