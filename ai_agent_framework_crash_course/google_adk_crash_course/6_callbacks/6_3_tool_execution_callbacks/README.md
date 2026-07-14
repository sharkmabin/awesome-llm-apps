# 🎯 Tutorial 6.3: 工具执行回调

## 🎯 你将学到什么
- **Before 工具 回调**：监控工具何时开始执行
- **After 工具 回调**：跟踪工具完成和结果
- **工具 Context**：理解如何监控工具执行

## 🧠 核心概念：工具执行监控

工具执行回调允许你监控 智能体 何时使用工具、跟踪工具执行生命周期，并分析结果。这能让你了解 智能体 如何与外部系统和 API 交互。

### **工具执行流程**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Tool Call     │───▶│  Before Tool    │───▶│  Tool Execution │
│   (Agent)       │    │   Callback      │    │   (External)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                       │
                              ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │  After Tool     │    │  Tool Result    │
                       │   Callback      │    │   (Agent)       │
                       └─────────────────┘    └─────────────────┘
```

### **回调执行时间线**
```
Time → 0ms    5ms    10ms   15ms   20ms   25ms
       │      │      │      │      │      │
       ▼      ▼      ▼      ▼      ▼      ▼
    [Tool] [Before] [Exec] [After] [Result]
    Call   Callback Start  Callback Return
```

### **用例**
- **执行监控**：跟踪工具何时开始和完成
- **参数验证**：在执行前检查工具输入
- **结果日志**：记录工具输出和错误
- **调试**：理解工具执行模式
- **分析**：监控哪些工具最常被使用

## 🚀 教程概览

在本教程中，我们将创建一个带工具执行回调的 智能体，它会：
- 使用简单的 calculator 工具
- 监控工具执行开始和结束
- 跟踪工具参数和结果
- 提供详细的工具使用可见性

## 📁 项目结构

```
6_3_tool_execution_callbacks/
├── README.md              # This file
├── requirements.txt       # Dependencies
├── agent.py              # Agent with tool callbacks
└── app.py                # Streamlit interface
```

## 🎯 学习目标

完成本教程后，你将理解：

- ✅ **Before 工具 回调**：如何监控工具执行开始
- ✅ **After 工具 回调**：如何跟踪工具完成
- ✅ **工具 Context**：如何访问工具和 智能体 信息
- ✅ **FunctionTool**：如何正确注册带回调的工具
- ✅ **回调集成**：如何将回调与 智能体 集成

## 🚀 开始使用

### **设置**
1. **安装依赖**：`pip install -r requirements.txt`
2. **设置环境**：创建 `.env` 并写入 `GOOGLE_API_KEY=your_key`
3. **运行 app**：`streamlit run app.py`

### **测试 智能体**
```bash
# Run the Streamlit app
streamlit run app.py

# Try these test messages:
- "Calculate 15 + 27"
- "What is 100 divided by 4?"
- "Multiply 8 by 12"
```

## 🔧 关键概念

### **1. Before 工具 回调**
- **触发时机**：工具执行开始时
- **参数**：`tool`, `args`, `tool_context`
- **用例**：记录工具使用、验证参数、记录开始时间

### **2. After 工具 回调**
- **触发时机**：工具执行完成时
- **参数**：`tool`, `args`, `tool_context`, `tool_response`
- **用例**：记录结果、处理错误、提供反馈

### **3. 工具 Context**
- **智能体 信息**：访问 `tool_context.agent_name`
- **State 管理**：使用 `tool_context.state` 共享数据
- **工具详情**：通过 `tool.name` 访问工具信息

## 🔍 测试示例

### **基础工具使用**
```
User: "Calculate 15 + 27"

🔧 Tool calculator_tool started
📝 Parameters: {'operation': 'add', 'a': 15.0, 'b': 27.0}
📋 Agent: tool_execution_demo_agent

✅ Tool calculator_tool completed
⏱️ Duration: 0.0012s
📄 Result: 15 + 27 = 42
```

### **错误处理**
```
User: "What is 10 divided by 0?"

🔧 Tool calculator_tool started
📝 Parameters: {'operation': 'divide', 'a': 10.0, 'b': 0.0}
📋 Agent: tool_execution_demo_agent

✅ Tool calculator_tool completed
⏱️ Duration: 0.0008s
📄 Result: Error: Division by zero
```

## 🎯 每个指标说明什么

### **Before 工具 回调 输出**
- **🔧 工具名称**：正在执行哪个工具
- **📝 参数**：传递给工具的输入参数
- **📋 智能体**：哪个 智能体 正在使用该工具

### **After 工具 回调 输出**
- **✅ 完成状态**：工具执行已成功完成
- **⏱️ 时长**：工具执行耗时
- **📄 结果**：工具的输出或结果

## 🎯 关键实现说明

### **Function工具 要求**
工具必须用 `FunctionTool` 包装，回调才能工作：

```python
# ✅ Correct - Use FunctionTool
calculator_function_tool = FunctionTool(func=calculator_tool)
agent = LlmAgent(tools=[calculator_function_tool], ...)

# ❌ Incorrect - Raw function won't trigger callbacks
agent = LlmAgent(tools=[calculator_tool], ...)
```

### **回调签名**
工具回调要使用正确的参数顺序：

```python
# ✅ Correct signatures
def before_tool_callback(tool: BaseTool, args: dict, tool_context: ToolContext):
    pass

def after_tool_callback(tool: BaseTool, args: dict, tool_context: ToolContext, tool_response: any):
    pass
```

### **事件循环完成**
不要在 `is_final_response()` 后立即中断事件循环：

```python
# ✅ Do this - allows callbacks to complete
if event.is_final_response() and event.content:
    response_text = event.content.parts[0].text.strip()
    # Don't break - let the loop complete naturally
```

## 🎯 高级模式

### **多个工具**
使用同一组回调注册多个工具：

```python
def weather_tool(city: str) -> str:
    return f"Weather in {city}: Sunny, 25°C"

def calculator_tool(operation: str, a: float, b: float) -> str:
    # ... implementation

# Register multiple tools
weather_function_tool = FunctionTool(func=weather_tool)
calculator_function_tool = FunctionTool(func=calculator_tool)

agent = LlmAgent(
    name="multi_tool_agent",
    model="gemini-3-flash-preview",
    tools=[calculator_function_tool, weather_function_tool],
    before_tool_callback=before_tool_callback,
    after_tool_callback=after_tool_callback
)
```

### **参数验证**
在 before_tool_callback 中实现验证：

```python
def before_tool_callback(tool: BaseTool, args: dict, tool_context: ToolContext):
    tool_name = tool.name

    # Validate calculator tool parameters
    if tool_name == "calculator_tool":
        if "operation" not in args:
            print("⚠️ Warning: Missing operation parameter")
        if "a" not in args or "b" not in args:
            print("⚠️ Warning: Missing numeric parameters")

    print(f"🔧 Tool {tool_name} started")
    print(f"📝 Parameters: {args}")
    return None
```

### **结果修改**
在 after_tool_callback 中修改工具结果：

```python
def after_tool_callback(tool: BaseTool, args: dict, tool_context: ToolContext, tool_response: any):
    tool_name = tool.name

    # Add context to calculator results
    if tool_name == "calculator_tool" and "result" in tool_response:
        operation = args.get("operation", "unknown")
        tool_response["context"] = f"Performed {operation} operation"

    print(f"✅ Tool {tool_name} completed")
    print(f"📄 Result: {tool_response}")
    return tool_response  # Return modified response
```

## 🔗 下一步

完成本教程后，你将可以继续：

- **[Advanced 工具 Patterns](../../4_tool_using_agent/README.md)** - 复杂工具架构
- **[Custom 工具 Development](../../4_tool_using_agent/README.md)** - 构建自定义工具
- **[工具 Integration](../../4_tool_using_agent/README.md)** - 集成外部 API

## 📚 其他资源

- [Google ADK 工具 回调](https://google.github.io/adk-docs/回调/types-of-回调/#tool-execution-回调)
- [工具 Development Guide](https://google.github.io/adk-docs/tools/)
- [Function工具 Documentation](https://google.github.io/adk-docs/tools/function-tools/)
