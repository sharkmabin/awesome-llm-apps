# Basic 会话

演示如何使用 SQLiteSession 进行基础 会话 记忆管理，从而自动维护对话历史。

## 🎯 本示例演示内容

- **内存中 会话**：用于开发的临时 会话 存储
- **持久化 会话**：用于生产环境的文件型 会话 存储
- **多轮对话**：自动保留上下文
- **会话 记忆**：不再需要手动处理 `.to_input_list()`

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp ../env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行 智能体**：
   ```python
   import asyncio
   from agent import in_memory_会话_example, persistent_会话_example

   # 测试内存中 会话
   asyncio.run(in_memory_会话_example())

   # 测试持久化 会话
   asyncio.run(persistent_会话_example())
   ```

## 💡 关键概念

- **SQLiteSession**：自动对话记忆管理
- **内存中与持久化**：根据用例选择存储方式
- **会话 IDs**：通过唯一标识符组织对话
- **自动上下文**：无需手动串联对话

## 🧪 可用示例

### 内存中 会话
- 临时对话存储
- 进程结束后丢失
- 非常适合开发和测试

### 持久化 会话
- 基于文件的对话存储
- 应用重启后仍然保留
- 生产应用必不可少

### 多轮对话
- 更长的对话流程
- 自动保留上下文
- 自然的对话推进

## 🔗 下一步

- [Memory Operations](../7_2_memory_operations/README.md) - 高级记忆操作
- [Multi 会话](../7_3_multi_会话/README.md) - 管理多个对话
