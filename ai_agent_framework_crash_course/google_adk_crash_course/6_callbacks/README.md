# 📋 Tutorial 6: 回调

## 🎯 你将学到什么
- **智能体 生命周期回调**：监控 智能体 创建、初始化和清理
- **LLM 交互回调**：跟踪模型请求、响应和 token 使用量
- **工具执行回调**：监控工具调用、参数和结果

## 💡 核心概念：回调

回调是在 智能体执行过程中特定时间点运行的函数，让你无需修改核心逻辑即可监控、记录和控制 智能体 的行为。

### **回调流程图**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Agent Start   │───▶│  LLM Request    │───▶│  Tool Execution │
│   Callback      │    │   Callback      │    │   Callback      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Agent End      │    │  LLM Response   │    │  Tool Result    │
│  Callback       │    │   Callback      │    │   Callback      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **为什么使用回调？**
- **监控**：跟踪 智能体 性能和行为
- **日志记录**：记录交互以便调试和分析
- **控制**：根据特定事件修改行为
- **集成**：将 智能体 连接到外部系统
- **调试**：理解 智能体 内部发生了什么

## 📖 教程概览

本教程涵盖 Google ADK 中三种关键回调模式：

1. **智能体 生命周期回调**：监控 智能体 创建、初始化和清理事件
2. **LLM 交互回调**：跟踪模型请求、响应和 token 使用量
3. **工具执行回调**：监控工具调用、参数和执行结果

每个子教程都提供简单、聚焦的示例，用于演示特定回调模式。

## 📁 项目结构

```
6_callbacks/
├── README.md                           # This file - concept explanation
├── 6_1_agent_lifecycle_callbacks/      # Agent lifecycle monitoring
│   ├── README.md                       # Lifecycle callback patterns
│   ├── agent.py                        # Agent with lifecycle callbacks
│   ├── app.py                          # Streamlit interface
│   └── requirements.txt                # Dependencies
├── 6_2_llm_interaction_callbacks/      # LLM request/response tracking
│   ├── README.md                       # LLM callback patterns
│   ├── agent.py                        # Agent with LLM callbacks
│   ├── app.py                          # Streamlit interface
│   └── requirements.txt                # Dependencies
└── 6_3_tool_execution_callbacks/       # Tool execution monitoring
    ├── README.md                       # Tool callback patterns
    ├── agent.py                        # Agent with tool callbacks
    ├── app.py                          # Streamlit interface
    └── requirements.txt                # Dependencies
```

## 🎯 学习目标

完成本教程后，你将理解：

- ✅ **回调基础**：回调在 Google ADK 中如何工作
- ✅ **生命周期监控**：跟踪 智能体 创建、初始化和清理
- ✅ **LLM 跟踪**：监控模型请求、响应和性能
- ✅ **工具监控**：跟踪工具执行和结果
- ✅ **实践应用**：回调的真实场景用例
- ✅ **调试技巧**：使用回调进行故障排查

## 🚀 开始使用

### **前置要求**
- Python 3.11+
- Google AI Studio API key
- 对 Google ADK 有基本了解（Tutorials 1-5）

### **设置**
1. **获取 API Key**：访问 [Google AI Studio](https://aistudio.google.com/)
2. **创建 .env 文件**：添加 `GOOGLE_API_KEY=your_key_here`
3. **安装依赖**：`pip install -r requirements.txt`

### **运行教程**
```bash
# Agent Lifecycle Callbacks
cd 6_1_agent_lifecycle_callbacks
streamlit run app.py

# LLM Interaction Callbacks
cd ../6_2_llm_interaction_callbacks
streamlit run app.py

# Tool Execution Callbacks
cd ../6_3_tool_execution_callbacks
streamlit run app.py
```

## ⚙️ 回调模式

### **1. 智能体 生命周期回调**
```python
def on_agent_start(agent_name: str):
    print(f"▶️ Agent {agent_name} started")

def on_agent_end(agent_name: str, result: str):
    print(f"✅ Agent {agent_name} completed: {result}")

# Register callbacks
agent = LlmAgent(
    name="my_agent",
    model="gemini-3-flash-preview",
    on_start=on_agent_start,
    on_end=on_agent_end
)
```

### **2. LLM 交互回调**
```python
def on_llm_request(model: str, prompt: str):
    print(f"📤 LLM Request to {model}: {prompt[:50]}...")

def on_llm_response(model: str, response: str, tokens: int):
    print(f"📥 LLM Response from {model}: {tokens} tokens")

# Register callbacks
agent = LlmAgent(
    name="my_agent",
    model="gemini-3-flash-preview",
    on_llm_request=on_llm_request,
    on_llm_response=on_llm_response
)
```

### **3. 工具执行回调**
```python
def on_tool_start(tool_name: str, params: dict):
    print(f"🔧 Tool {tool_name} started with params: {params}")

def on_tool_end(tool_name: str, result: str):
    print(f"✅ Tool {tool_name} completed: {result}")

# Register callbacks
agent = LlmAgent(
    name="my_agent",
    model="gemini-3-flash-preview",
    tools=[my_tool],
    on_tool_start=on_tool_start,
    on_tool_end=on_tool_end
)
```

## 📊 用例

### **监控与分析**
- 跟踪 智能体 性能指标
- 监控 token 使用量和成本
- 分析工具使用模式
- 调试 智能体 行为

### **日志记录与调试**
- 记录所有 智能体 交互
- 调试工具执行问题
- 监控 LLM 响应质量
- 跟踪错误模式

### **集成与控制**
- 连接外部监控系统
- 实现自定义错误处理
- 添加身份认证和验证
- 动态控制 智能体 行为

## 🔗 下一步

完成本教程后，你将可以继续：

- **[Advanced 智能体 Patterns](../6_回调/README.md)** - 复杂 智能体 架构
- **[Production Deployment](../7_plugins/README.md)** - 将 智能体 部署到生产环境
- **[Custom 工具](../4_tool_using_agent/README.md)** - 构建自定义工具和集成

## 📚 其他资源

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [回调 API Reference](https://google.github.io/adk-docs/api-reference/python/)
- [Best Practices Guide](https://google.github.io/adk-docs/best-practices/)
