# 🚀 教程 4：运行智能体

全面掌握 OpenAI Agents SDK 的执行系统。本教程基于[官方运行智能体文档](https://openai.github.io/openai-agents-python/running_agents/)，覆盖运行智能体的各个方面，包括执行方法、流式处理、智能体循环、异常处理和高级配置。

## 🎯 你将学到什么

- **三种执行方法**：`Runner.run()`、`Runner.run_sync()`、`Runner.run_streamed()`
- **智能体循环**：理解 LLM 调用、工具执行和移交
- **流式事件**：通过详细事件处理实现实时响应
- **异常处理**：正确管理所有 SDK 异常
- **高级运行配置**：护栏、追踪和工作流控制

## 🧠 核心概念：智能体循环

当你调用任意 Runner 方法时，SDK 会执行一个复杂循环，处理完整的智能体工作流：

```
┌─────────────────────────────────────────────────────────────┐
│                    THE AGENT LOOP                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  START: Runner.run(agent, input)                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. CALL LLM                             │
│  │     LLM     │    ◦ Current agent + input                 │
│  │   CALL      │    ◦ Generate response                     │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    2. PROCESS OUTPUT                       │
│  │   OUTPUT    │    ◦ Final output? → END                   │
│  │  ANALYSIS   │    ◦ Tool calls? → Execute tools           │
│  └─────────────┘    ◦ Handoff? → Switch agent               │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. CONTINUE LOOP                        │
│  │   REPEAT    │    ◦ Append results to input               │
│  │   LOOP      │    ◦ Check max_turns limit                 │
│  └─────────────┘    ◦ Loop until final output               │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程演示**五种关键运行模式**：

### **1. 执行方法** (`4_1_execution_methods/`)
- 同步、异步和流式执行对比
- 性能与用例分析
- 理解基础智能体循环

### **2. 对话管理** (`4_2_conversation_management/`)
- 使用 `to_input_list()` 手动管理对话线程
- 使用 会话 自动管理对话
- 线程 ID 和分组管理

### **3. 运行配置** (`4_3_run_configuration/`)
- 模型覆盖和设置
- 追踪配置与元数据
- 工作流命名和组织

### **4. 流式事件** (`4_4_streaming_events/`)
- 详细的流式事件处理
- `RunResultStreaming` 对象用法
- 实时响应处理模式

### **5. 异常处理** (`4_5_exception_handling/`)
- 所有 SDK 异常：`MaxTurnsExceeded`、`ModelBehaviorError` 等
- 正确的错误处理模式
- 恢复和重试策略

## 📁 项目结构

```
4_running_agents/
├── README.md                           # This file - comprehensive guide
├── requirements.txt                    # Dependencies
├── 4_1_execution_methods/
│   ├── __init__.py
│   └── agent.py                       # Three execution methods (45 lines)
├── 4_2_conversation_management/
│   ├── __init__.py
│   └── agent.py                       # Manual vs automatic threading (40 lines)
├── 4_3_run_configuration/
│   ├── __init__.py
│   └── agent.py                       # RunConfig examples (55 lines)
├── 4_4_streaming_events/
│   ├── __init__.py
│   └── agent.py                       # Detailed streaming handling (50 lines)
├── 4_5_exception_handling/
│   ├── __init__.py
│   └── agent.py                       # All exception types (60 lines)
├── agent_runner.py                    # Streamlit demo interface (recommended)
└── env.example                        # Environment variables
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 完整的智能体执行循环，以及每一步何时发生
- ✅ 如何在同步、异步和流式执行之间选择
- ✅ 面向实时应用的详细流式事件处理
- ✅ 面向生产就绪应用的正确异常处理
- ✅ 面向复杂工作流的高级运行配置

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
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **测试执行方法**：
   ```bash
   python -m 4_1_execution_methods.agent
   ```

4. **尝试对话管理**：
   ```bash
   python -m 4_2_conversation_management.agent
   ```

5. **探索运行配置**：
   ```bash
   python -m 4_3_run_configuration.agent
   ```

6. **测试流式事件**：
   ```bash
   python -m 4_4_streaming_events.agent
   ```

7. **练习异常处理**：
   ```bash
   python -m 4_5_exception_handling.agent
   ```

## 🔧 关键运行概念

### 1. **智能体循环流程**
- **LLM 调用**：智能体处理输入并生成响应
- **输出分析**：检查最终输出、工具调用或移交
- **工具执行**：运行所有工具调用并追加结果
- **移交处理**：如果发生移交，则切换到新的智能体
- **循环继续**：重复直到得到最终输出或达到 max_turns

### 2. **三种执行方法**
```python
# 1. Async (non-blocking, returns RunResult)
result = await Runner.run(agent, "message")

# 2. Sync (blocking, wraps async under hood)
result = Runner.run_sync(agent, "message")

# 3. Streaming (async, returns RunResultStreaming)
async for event in Runner.run_streamed(agent, "message"):
    # Process events in real-time
    pass
```

### 3. **流式事件类型**
根据文档，流式处理会在 LLM 生成响应时提供实时事件，包括部分文本、工具调用和完成事件。

### 4. **异常层级**
- **AgentsException**：基础异常类
- **MaxTurnsExceeded**：循环迭代次数过多
- **ModelBehaviorError**：LLM 输出问题（格式错误的 JSON 等）
- **UserError**：SDK 使用错误
- **InputGuardrailTripwireTriggered**：输入验证失败
- **OutputGuardrailTripwireTriggered**：输出验证失败

## 🧪 示例用例

### 执行方法
- **同步**：简单脚本、批处理、快速响应
- **异步**：Web 应用、并发用户、非阻塞操作
- **流式**：长内容生成、实时聊天、进度更新

### 对话管理
- **手动**：自定义对话逻辑、特殊线程需求
- **会话**：标准聊天应用、自动历史管理

### 异常处理
- **生产应用**：优雅错误恢复、用户友好的消息
- **开发**：调试智能体行为、理解失败原因

## 💡 运行智能体最佳实践

1. **选择正确方法**：脚本用同步，应用用异步，长响应用流式
2. **处理异常**：始终用合适的异常处理包装 Runner 调用
3. **合理配置**：生产设置使用 RunConfig
4. **监控性能**：跟踪执行时间和资源使用
5. **管理对话**：根据需求选择手动管理或 会话

## 🔗 后续步骤

完成本教程后，你可以继续学习：
- **[Tutorial 5: Context Management](../5_context_management/README.md)** - 高级状态管理
- **[Tutorial 6: 护栏 & Validation](../6_护栏_validation/README.md)** - 输入/输出安全
- **[Tutorial 7: 会话](../7_会话/README.md)** - 记忆和对话管理

## 🚨 故障排查

- **异步问题**：始终对 `Runner.run()` 和 `Runner.run_streamed()` 使用 `await`
- **流式问题**：处理部分事件和连接中断
- **异常处理**：捕获具体异常类型以获得更好的错误恢复
- **性能**：监控 max_turns 设置，避免无限循环
- **配置**：确认 RunConfig 设置与你的用例需求匹配

## 💡 实用技巧

- **从简单开始**：先使用 `run_sync`，需要并发时再迁移到 `run`
- **明智使用流式**：仅为超过 30 秒的响应保留流式处理
- **异常策略**：在生产代码中规划每种异常类型
- **配置一致性**：使用 RunConfig 获得可重复的执行模式
- **监控循环**：使用 tracing 理解复杂智能体交互
