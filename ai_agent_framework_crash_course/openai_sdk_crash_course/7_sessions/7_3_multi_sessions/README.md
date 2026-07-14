# Multi 会话

演示如何为不同用户、上下文和对话类型管理多个并发 会话。

## 🎯 本示例演示内容

- **多用户 会话**：为不同用户维护独立对话
- **基于上下文的 会话**：不同 会话 类型（支持、销售等）
- **共享 会话**：多个 智能体 使用同一段对话
- **会话 组织**：命名策略和管理模式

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
   from agent import multi_user_会话, context_based_会话

   # 测试多用户 会话
   asyncio.run(multi_user_会话())

   # 测试基于上下文的 会话
   asyncio.run(context_based_会话())
   ```

## 💡 关键概念

- **会话 隔离**：保持对话相互独立
- **基于用户的 会话**：单个用户的对话历史
- **上下文切换**：不同对话类型和目的
- **智能体移交**：在专用 智能体 之间共享 会话

## 🧪 可用模式

### 多用户 会话
- 为 Alice 和 Bob 使用独立 会话
- 隔离的对话历史
- 保留特定用户的上下文

### 基于上下文的 会话
- 支持工单对话
- 销售咨询对话
- 特定功能的 会话

### 共享 会话 智能体
- 客户移交场景
- 多个 智能体，单个对话
- 在 智能体 切换时保留上下文

### 会话 组织
- 基于用户命名：`user_123`
- 基于功能命名：`chat_feature_user_123`
- 基于线程命名：`thread_abc123`
- 基于时间戳命名：`user_123_20241215`

## 🔗 下一步

- [Basic 会话](../7_1_basic_会话/README.md) - 会话 基础
- [Memory Operations](../7_2_memory_operations/README.md) - 高级记忆操作
- [教程 8：移交 与 Delegation](../../8_handoffs_delegation/README.md) - 智能体移交
