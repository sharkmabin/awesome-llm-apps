# 🗄️ Tutorial 5.2: 持久化对话 智能体

欢迎学习持久化会话管理！本教程将教你如何使用带 SQLite 的 `DatabaseSessionService` 创建一个能跨多个 会话 记住对话的 AI 智能体。

## 🎯 你将学到什么

- **DatabaseSessionService**：使用 SQLite 的持久化 会话 存储
- **跨 会话 记忆**：在程序重启后仍能记住对话
- **数据库管理**：设置和管理 会话 数据库
- **数据持久化**：长期存储对话历史
- **会话 恢复**：检索之前的对话

## 🧠 核心概念：持久化 会话

**DatabaseSessionService** 将 会话 数据存储在 SQLite 数据库文件中。这意味着：
- ✅ **持久化存储** - 数据在程序重启后仍然存在
- ✅ **跨 会话 记忆** - 跨 会话 记住对话
- ✅ **数据完整性** - SQLite 提供 ACID 合规性
- ✅ **可扩展** - 可以处理多个用户和 会话
- ❌ **需要设置** - 需要初始化数据库
- ❌ **基于文件** - 限于单台机器

非常适合：
- 生产应用
- 多用户系统
- 长期对话历史
- 数据分析和洞察

## 🔧 关键组件

### 1. **DatabaseSessionService**
```python
from google.adk.sessions import DatabaseSessionService
```

### 2. **数据库结构**
```
┌─────────────────────────────────────────────────────────────┐
│                    SQLITE DATABASE                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   SESSIONS  │  │    STATE    │  │   EVENTS    │         │
│  ├─────────────┤  ├─────────────┤  ├─────────────┤         │
│  │ session_id  │  │ session_id  │  │ event_id    │         │
│  │ user_id     │  │ state_data  │  │ session_id  │         │
│  │ app_name    │  │ updated_at  │  │ event_type  │         │
│  │ created_at  │  └─────────────┘  │ content     │         │
│  └─────────────┘                   │ timestamp   │         │
│                                    └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
```

### 3. **带持久化的 会话 生命周期**
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   CREATE    │───▶│   USE       │───▶│   CLOSE     │
│  SESSION    │    │  SESSION    │    │  SESSION    │
│  (DB)       │    │  (DB)       │    │  (DB)       │
└─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Database   │    │  Database   │    │  Database   │
│  Created    │    │  Updated    │    │  Archived   │
└─────────────┘    └─────────────┘    └─────────────┘
```

## 🚀 教程概览

在本教程中，我们将创建一个 **Simple Persistent 智能体**，它能够：
- 在程序重启后仍记住对话
- 使用 SQLite 数据库进行持久化存储
- 演示基础跨 会话 记忆
- 展示它与内存 会话 的区别

## 📁 项目结构

```
5_2_persistent_conversation/
├── README.md              # This file - concept explanation
├── requirements.txt       # Dependencies
├── agent.py              # Main agent with database session management
├── app.py                # Streamlit web interface
└── sessions.db           # SQLite database (created automatically)
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何使用 SQLite 设置 DatabaseSessionService
- ✅ 如何创建持久化 会话
- ✅ 如何跨 会话 检索对话历史
- ✅ 如何管理数据库连接和事务
- ✅ 如何构建能长期记忆的 智能体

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

4. **测试持久化**：
   - 与 智能体 进行一次对话
   - 关闭浏览器/app
   - 重启 app
   - 继续对话，它会记得！

## 🔍 代码讲解

### 关键数据库 会话 管理代码：

```python
# 1. Create database session service
session_service = DatabaseSessionService(
    db_url="sqlite:///sessions.db"
)

# 2. Initialize database (creates tables)
await session_service.initialize()

# 3. Create or retrieve session
session = await session_service.get_session(
    app_name="demo",
    user_id="user123",
    session_id="session_user123"
)

# 4. Use with Runner for agent execution
async for event in runner.run_async(
    user_id=user_id,
    session_id=session_id,
    new_message=user_content
):
    # Handle response
```

## 🎯 测试你的 智能体

尝试以下持久化测试：

### 测试 1：跨 会话 记忆
```
Session 1:
User: "My name is Bob"
Agent: "Nice to meet you, Bob!"

Session 2 (after restart):
User: "What's my name?"
Agent: "Your name is Bob!"
```

### 测试 2：兴趣记忆
```
Session 1:
User: "I love coding"
Agent: "That's great! Coding is a wonderful skill."

Session 2 (after restart):
User: "What do I love?"
Agent: "You love coding!"
```

### 测试 3：数据库验证
```
1. Have a conversation
2. Check for sessions.db file in project directory
3. Restart the app
4. Continue conversation - it remembers!
```

## 🔗 下一步

完成本教程后，你将可以继续：
- **[Tutorial 5.3: Cloud Memory](../README.md)** - 学习基于云的 会话 存储
- **高级数据库模式** - 多用户 会话 管理
- **数据分析** - 分析对话模式

## 💡 专业提示

- **数据库位置**：SQLite 文件会在你的项目目录中创建
- **备份策略**：考虑备份 会话.db 文件
- **性能**：SQLite 对中小型应用速度很快
- **扩展**：对于大型应用，可考虑 PostgreSQL 或云数据库

## 🚨 重要说明

- **数据库文件**：项目目录中会创建一个 `会话.db` 文件
- **数据持久化**：对话在程序重启后仍会保留
- **文件权限**：确保项目目录有写入权限
- **备份**：数据库文件包含所有对话数据，请备份！
