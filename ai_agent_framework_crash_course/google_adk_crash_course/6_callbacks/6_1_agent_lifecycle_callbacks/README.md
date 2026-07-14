# 6.1 智能体 生命周期回调

本教程演示如何使用 `before_agent_callback` 和 `after_agent_callback` 来监控 智能体执行生命周期。

## 🎯 学习目标

- 理解 智能体 生命周期回调
- 学习如何监控 智能体执行耗时
- 了解如何在回调之间共享 state
- 练习实现性能监控

## 📁 项目结构

```
6_1_agent_lifecycle_callbacks/
├── agent.py          # Agent with lifecycle callbacks
├── app.py            # Streamlit web interface
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## 🔧 设置

1. **安装依赖：**
   ```bash
   pip install -r requirements.txt
   ```

2. **设置 API key：**
   ```bash
   # Create .env file
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

## 🚀 运行演示

### 命令行演示
```bash
python agent.py
```

### Web 界面
```bash
streamlit run app.py
```

## 🧠 核心概念：智能体 生命周期监控

智能体 生命周期回调允许你监控 智能体执行的开始和结束，让你了解 智能体 何时开始任务以及何时完成任务。

### **智能体 生命周期流程**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Input    │───▶│  Agent Start    │───▶│  Agent End      │
│                 │    │   Callback      │    │   Callback      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                       │
                              ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │  Agent Logic    │    │  Performance    │
                       │  Execution      │    │  Metrics        │
                       └─────────────────┘    └─────────────────┘
```

### **回调执行时间线**

```
Timeline: ──────────────────────────────────────────────────────────▶

User Message
    │
    ▼
┌─────────────────┐
│ before_agent    │ ← Records start time, agent info
│ _callback       │
└─────────────────┘
    │
    ▼
┌─────────────────┐
│ Agent Logic     │ ← Core agent processing
│ Execution       │
└─────────────────┘
    │
    ▼
┌─────────────────┐
│ after_agent     │ ← Calculates duration, logs completion
│ _callback       │
└─────────────────┘
    │
    ▼
Response to User
```

## 📖 代码讲解

### **1. 回调函数**

这些回调成对工作，用于监控完整的 智能体 生命周期：

**Before 回调 (`before_agent_callback`)：**
- 记录执行开始时间戳
- 将开始时间存入 会话 state，供 after 回调 使用
- 记录 智能体执行开始信息（智能体 名称、时间）
- 返回 `None` 以允许正常执行

**After 回调 (`after_agent_callback`)：**
- 从 会话 state 取回开始时间
- 计算总执行时长
- 记录完成信息和性能指标
- 返回 `None` 以使用原始结果

### **2. 回调之间的 State 管理**

```
Session State Flow:
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ before_callback │───▶│  Session State  │───▶│ after_callback  │
│ stores:         │    │                 │    │ retrieves:      │
│ - start_time    │    │ - request_start │    │ - start_time    │
│                 │    │   _time         │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **3. 智能体 设置**

该 智能体 配置了两个生命周期回调：
- `before_agent_callback`：监控 智能体执行开始
- `after_agent_callback`：监控 智能体执行完成
- 使用 `InMemoryRunner` 以正确触发回调

## 🧪 测试示例

### **示例输出格式**

```
🚀 Agent LifecycleDemoAgent started at 19:15:30
⏰ Start time: 2024-01-15 19:15:30

✅ Agent LifecycleDemoAgent completed
⏱️ Duration: 1.23s
⏰ End time: 2024-01-15 19:15:31
📊 Performance: 1.23s | LifecycleDemoAgent

```

### **每个指标说明什么**

- **🚀 开始时间**：智能体 开始处理的时间
- **✅ 完成时间**：智能体 完成处理的时间
- **⏱️ 时长**：总执行时间（秒）
- **📊 性能**：格式化的性能摘要

## 🔍 关键概念

### **智能体 生命周期监控**
- **执行开始**：跟踪 智能体 何时开始处理
- **执行结束**：跟踪 智能体 何时完成任务
- **性能计时**：计算总执行时长
- **State 共享**：在回调之间传递计时数据

### **CallbackContext**
- **agent_name**：正在执行的 智能体 名称
- **invocation_id**：本次执行的唯一标识符
- **state**：在回调之间持久存在的 会话 state

### **State 管理**
- 使用 `callback_context.state.to_dict()` 获取当前 state
- 使用 `callback_context.state.update()` 修改 state
- state 会在 before 和 after 回调之间共享

## 🎯 用例

- **性能监控**：跟踪执行时间
- **日志记录**：记录 智能体 活动
- **分析**：收集使用统计
- **调试**：监控 智能体 行为
- **自定义逻辑**：添加前置/后置处理

## 🚨 常见错误

1. **忘记 await 会话 创建：**
   ```python
   # ❌ Wrong
   session_service.create_session(...)

   # ✅ Correct
   await session_service.create_session(...)
   ```

2. **使用错误的回调签名：**
   ```python
   # ❌ Wrong
   def after_agent_callback(context, result):

   # ✅ Correct
   def after_agent_callback(callback_context: CallbackContext):
   ```

3. **没有使用 InMemoryRunner：**
   ```python
   # ❌ Wrong - callbacks won't trigger
   agent.run(message)

   # ✅ Correct
   runner.run_async(...)
   ```

## ⚠️ 关键实现说明

**事件循环完成**：如果你在收到 `is_final_response()` 后立即中断事件循环，`after_agent_callback` 将不会触发。

**正确模式**：允许事件循环自然完成：
```python
# ❌ Wrong - breaks loop early, after_agent_callback won't run
if event.is_final_response() and event.content:
    response_text = event.content.parts[0].text.strip()
    break  # This prevents after_agent_callback from running

# ✅ Correct - let loop complete naturally
if event.is_final_response() and event.content:
    response_text = event.content.parts[0].text.strip()
    # Don't break - let the loop complete to ensure callbacks run
```

这是 ADK 的一个已知行为：过早中断循环会阻止清理回调执行。

## 🔗 下一步

- 尝试 Tutorial 6.2: LLM Interaction 回调
- 试验回调之间的 state 管理
- 添加自定义日志或分析
- 为慢响应实现性能告警
