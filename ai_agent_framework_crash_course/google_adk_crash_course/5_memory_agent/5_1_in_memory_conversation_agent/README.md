# 🧠 Tutorial 5.1: 内存对话 智能体

欢迎迈出会话管理的第一步！本教程将教你如何使用 `InMemorySessionService` 创建一个能在单个 会话 内记住对话的 AI 智能体。

## 🎯 你将学到什么

- **InMemorySessionService**：用于临时对话的基础会话管理
- **会话 创建**：如何创建和管理对话 会话
- **State 管理**：存储和检索对话上下文
- **Event 跟踪**：记录对话历史
- **多轮对话**：构建能记住上下文的 智能体

## 🧠 核心概念：内存 会话

**InMemorySessionService** 将 会话 数据存储在计算机的 RAM（内存）中。这意味着：
- ✅ **访问快速** - 不需要数据库查询
- ✅ **设置简单** - 不需要外部依赖
- ❌ **临时存储** - 程序停止时数据会丢失
- ❌ **无持久化** - 程序重启后无法记住

非常适合：
- 开发和测试
- 临时对话
- 记忆功能原型
- 单 会话 应用

## 🔧 关键组件

### 1. **InMemorySessionService**
```python
from google.adk.sessions import InMemorySessionService
```

### 2. **会话 生命周期**
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   CREATE    │───▶│   USE       │───▶│   CLOSE     │
│  SESSION    │    │  SESSION    │    │  SESSION    │
└─────────────┘    └─────────────┘    └─────────────┘
```

### 3. **会话 数据结构**
```python
{
    "session_id": "unique_session_id",
    "user_id": "user_identifier",
    "state": {
        "conversation_history": [...],
        "user_preferences": {...},
        "current_context": "..."
    },
    "events": [
        {"type": "user_input", "content": "...", "timestamp": "..."},
        {"type": "agent_response", "content": "...", "timestamp": "..."}
    ]
}
```

## 🚀 教程概览

在本教程中，我们将创建一个 **Personal Assistant 智能体**，它能够：
- 记住你的名字和偏好
- 跟踪对话历史
- 提供个性化回复
- 演示基础会话管理

## 📁 项目结构

```
5_1_in_memory_conversation/
├── README.md              # This file - concept explanation
├── requirements.txt       # Dependencies
├── agent.py              # Main agent with session management
└── app.py                # Streamlit web interface
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何创建和管理 会话
- ✅ 如何存储和检索对话 state
- ✅ 如何跟踪对话 events
- ✅ 如何构建多轮对话
- ✅ 基础 会话 生命周期管理

## 🚀 开始使用

1. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置你的环境**：
   ```bash
   # Create a .env file with your Google AI API key
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

3. **运行 智能体**：
   ```bash
   # Start the Streamlit app
   streamlit run app.py
   ```

4. **测试记忆**：
   - 告诉 智能体 你的名字："My name is John"
   - 询问你的偏好："What do you know about me?"
   - 进行一次对话，观察它如何记住上下文

## 🔍 代码讲解

### 关键 会话 管理代码：

```python
# 1. Create session service
session_service = InMemorySessionService()

# 2. Create a new session
session = await session_service.create_session(
    app_name="personal_assistant",
    user_id="user123"
)

# 3. Update session state
await session_service.update_session_state(
    session_id=session.session_id,
    state={"user_name": "John", "preferences": ["travel", "music"]}
)

# 4. Add events to track conversation
await session_service.add_event(
    session_id=session.session_id,
    event_type="user_input",
    content="My name is John"
)
```

## 🎯 测试你的 智能体

尝试以下对话流程来测试记忆：

### 流程 1：个人信息
```
User: "My name is Alice"
Agent: "Nice to meet you, Alice! How can I help you today?"

User: "What's my name?"
Agent: "Your name is Alice! I remember you told me that."
```

### 流程 2：偏好
```
User: "I love pizza and hiking"
Agent: "Great! I'll remember that you love pizza and hiking."

User: "What are my interests?"
Agent: "Based on our conversation, you love pizza and hiking!"
```

### 流程 3：上下文连续性
```
User: "I'm planning a trip"
Agent: "That sounds exciting! Since you mentioned hiking, would you like recommendations for hiking destinations?"

User: "Yes, where should I go?"
Agent: "Given your love for hiking, I'd recommend..."
```

## 🔗 下一步

完成本教程后，你将可以继续：
- **[Tutorial 5.2: Persistent Conversation](../5_2_persistent_conversation_agent/README.md)** - 学习基于数据库的 会话 存储
- **[Tutorial 5.3: Cloud Memory](../README.md)** - 探索基于云的记忆方案

## 💡 专业提示

- **测试多轮对话**：进行较长对话，观察记忆如何生效
- **监控 会话 State**：使用 Web 界面检查 智能体 记住了什么
- **尝试 State 实验**：在 会话 state 中存储不同类型的数据
- **理解限制**：记住内存 会话 是临时的

## 🚨 重要说明

- **数据丢失**：重启应用时，内存 会话 会丢失
- **单进程**：会话 只在同一个 Python 进程中有效
- **内存使用**：大型对话历史会消耗 RAM
- **仅限开发**：内存 会话 用于开发，不用于生产环境
