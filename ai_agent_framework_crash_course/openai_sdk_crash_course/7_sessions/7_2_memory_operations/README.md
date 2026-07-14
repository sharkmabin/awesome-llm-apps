# Memory Operations

演示高级 会话 记忆操作，包括条目操作、对话纠正和 会话 管理。

## 🎯 本示例演示内容

- **get_items()**：以编程方式检索对话历史
- **add_items()**：手动添加对话项
- **pop_item()**：移除并纠正对话轮次
- **clear_会话()**：重置对话历史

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
   from agent import basic_memory_operations, conversation_corrections

   # 测试记忆操作
   asyncio.run(basic_memory_operations())

   # 测试对话纠正
   asyncio.run(conversation_corrections())
   ```

## 💡 关键概念

- **记忆检查**：理解对话结构
- **手动条目管理**：添加自定义对话条目
- **对话纠正**：撤销和修改交互
- **会话 清理**：清空对话历史

## 🧪 可用操作

### 基础记忆操作
- 检索对话项
- 添加自定义对话条目
- 检查 会话 内容

### 对话纠正
- 使用 `pop_item()` 撤销回复
- 纠正用户问题
- 修改对话流程

### 会话 管理
- 清空对话历史
- 开始全新对话
- 管理 会话 生命周期

### 记忆检查
- 分析对话结构
- 限制检索的条目数量
- 理解记忆模式

## 🔗 下一步

- [Basic 会话](../7_1_basic_会话/README.md) - 会话 基础
- [Multi 会话](../7_3_multi_会话/README.md) - 多对话管理
