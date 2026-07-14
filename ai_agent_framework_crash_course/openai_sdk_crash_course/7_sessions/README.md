# 🎯 教程 7：会话 与记忆管理

使用 会话 掌握自动对话记忆！本教程将教你如何使用 OpenAI Agents SDK 内置的 会话 memory，在多次 智能体 运行之间维持对话历史，而无需手动管理记忆。

## 🎯 你将学到什么

- **自动记忆**：会话 会自动处理对话历史
- **SQLite 会话**：持久化和内存中的对话存储
- **记忆操作**：添加、检索和管理对话项
- **会话 管理**：多个 会话 与自定义实现

## 🧠 核心概念：什么是 会话？

会话 提供**自动对话记忆**，让你不必在每一轮之间手动处理 `.to_input_list()`。你可以把 会话 理解为一个**智能对话数据库**，它可以：

- 自动存储所有对话历史
- 在每次 智能体 运行前检索上下文
- 为不同 会话 IDs 维护独立对话
- 支持应用重启后的持久化存储

```
┌─────────────────────────────────────────────────────────────┐
│                    SESSION WORKFLOW                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  USER INPUT                                                 │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. RETRIEVE HISTORY                     │
│  │   SESSION   │◀─────────────────────────────────────────┐ │
│  │   MEMORY    │                                          │ │
│  └─────────────┘    2. PREPEND TO INPUT                   │ │
│       │                                                   │ │
│       ▼                                                   │ │
│  ┌─────────────┐                                          │ │
│  │    AGENT    │    3. PROCESS WITH CONTEXT               │ │
│  │   RUNNER    │                                          │ │
│  └─────────────┘                                          │ │
│       │                                                   │ │
│       ▼                                                   │ │
│  ┌─────────────┐    4. STORE NEW ITEMS                    │ │
│  │   RESPONSE  │──────────────────────────────────────────┘ │
│  │  GENERATED  │                                            │
│  └─────────────┘                                            │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程演示**三种关键 会话 模式**：

### **1. 基础 SQLite 会话** (`basic_会话.py`)
- 内存中和持久化的 会话 存储
- 自动对话历史管理
- 简单的多轮对话

### **2. 高级记忆操作** (`memory_operations.py`)
- 使用 `get_items()`、`add_items()`、`pop_item()` 操作记忆
- 对话纠正和修改
- 会话 管理操作

### **3. 多个 会话** (`multi_会话.py`)
- 管理不同的对话上下文
- 会话 隔离与组织
- 自定义 会话 实现

## 📁 项目结构

```
7_sessions/
├── README.md                   # This file - concept explanation
├── requirements.txt            # Dependencies
├── streamlit_sessions_app.py   # Interactive Streamlit demo (recommended)
├── 7_1_basic_sessions/
│   ├── agent.py               # SQLite sessions basics
│   └── README.md              # Basic sessions documentation
├── 7_2_memory_operations/
│   ├── agent.py               # Advanced memory operations
│   └── README.md              # Memory operations documentation
├── 7_3_multi_sessions/
│   ├── agent.py               # Multiple session management
│   └── README.md              # Multi-sessions documentation
└── env.example                # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何使用 SQLiteSession 进行自动记忆管理
- ✅ 内存中 会话 与持久化 会话 的区别
- ✅ 用于对话管理的高级记忆操作
- ✅ 如何管理多个并发 会话
- ✅ 何时使用 会话，何时使用手动对话管理

## 🚀 开始使用

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置环境变量**：
   ```bash
   cp env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **启动交互式演示（推荐）**：
   ```bash
   streamlit run streamlit_会话_app.py
   ```

   或运行单个示例：

4. **测试基础 会话**：
   ```bash
   python 7_1_basic_会话/agent.py
   ```

5. **尝试记忆操作**：
   ```bash
   python 7_2_memory_operations/agent.py
   ```

6. **测试多个 会话**：
   ```bash
   python 7_3_multi_会话/agent.py
   ```

## 🧪 示例用例

### 基础 会话
- "What city is the Golden Gate Bridge in?" → "What state is it in?"
- "My name is Alice" → "What's my name?"
- "I work as a developer" → "What do I do for work?"

### 记忆操作
- 使用 `pop_item()` 纠正之前的消息
- 使用 `clear_会话()` 清空对话历史
- 添加自定义对话项

### 多个 会话
- 不同用户：`user_123`、`user_456`
- 不同上下文：`support_ticket_789`、`sales_inquiry_101`
- 不同应用：`chatbot_会话`、`assistant_会话`

## 🔧 关键 会话 模式

### 1. **基础 会话 用法**
```python
from agents import Agent, Runner, SQLiteSession

agent = Agent(name="Assistant", instructions="Reply concisely.")
session = SQLiteSession("conversation_123")

result = await Runner.run(agent, "Hello", session=session)
```

### 2. **持久化与内存中**
```python
# In-memory (lost when process ends)
session = SQLiteSession("user_123")

# Persistent file-based
session = SQLiteSession("user_123", "conversations.db")
```

### 3. **记忆操作**
```python
# Get conversation history
items = await session.get_items()

# Add custom items
await session.add_items([{"role": "user", "content": "Hello"}])

# Remove last item (for corrections)
last_item = await session.pop_item()

# Clear all history
await session.clear_session()
```

## 💡 会话 设计最佳实践

1. **有意义的 会话 IDs**：使用 `user_12345` 或 `support_ticket_789` 这类描述性 ID
2. **持久化存储**：生产应用中使用基于文件的 会话
3. **会话 隔离**：将不同对话上下文保存在独立 会话 中
4. **记忆管理**：使用 `pop_item()` 进行对话纠正
5. **清理**：当对话需要重新开始时清空 会话

## 🔗 下一步

完成本教程后，你可以继续学习：
- **[教程 8：移交 与 Delegation](../8_handoffs_delegation/README.md)** - 智能体移交 与任务委派
- **[教程 9：Multi-智能体 Orchestration](../9_multi_agent_orchestration/README.md)** - 复杂的多 智能体 工作流
- **[教程 10：生产环境模式](../10_tracing_observability/README.md)** - 真实场景中的部署策略

## 🚨 故障排查

- **记忆未持久化**：确保你使用的是带数据库路径的文件型 SQLiteSession
- **会话 冲突**：为不同对话上下文使用唯一 会话 IDs
- **性能问题**：高流量应用可考虑实现自定义 会话 后端
- **数据库错误**：检查 SQLite 数据库文件的文件权限

## 💡 实用技巧

- **从简单开始**：开发和测试阶段先使用内存中 会话
- **规划 会话 架构**：构建前先设计好 会话 ID 策略
- **监控内存使用**：跟踪对话长度并实现清理策略
- **测试 会话 持久性**：验证对话在应用重启后仍然保留
- **考虑扩展**：为生产系统规划自定义 会话 实现
