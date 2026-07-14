# 🎯 Tutorial 3：工具 Using 智能体

欢迎来到 工具 的世界！本教程会教你如何创建能够使用**自定义 functions 和内置 工具** 执行特定任务的 智能体。到这里，你的 智能体 会真正变得强大，并具备执行真实世界操作的能力。

## 🎯 你将学到什么

- **Function 工具**：将自定义 Python functions 创建为 智能体 工具
- **Built-in 工具**：使用 OpenAI 预构建的能力
- **工具 Integration**：有效地为 智能体 添加 工具
- **工具 Execution**：理解 智能体 如何决定何时使用 工具

## 🧠 核心概念：OpenAI Agents SDK 中的 工具

工具 是你的 智能体 可以调用来执行特定任务的 **functions**。可以把它们看作 智能体 的“手” - 它们让 智能体 能够：
- 执行计算和数据处理
- 搜索网络并访问实时信息
- 执行代码并分析数据
- 调用外部 APIs 和服务
- 访问数据库和文件系统

```
┌─────────────────────────────────────────────────────────────┐
│                    AGENT WITH TOOLS                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   INPUT     │───▶│    AGENT    │───▶│   OUTPUT    │     │
│  │ "Calculate  │    │  Reasoning  │    │ "Using the  │     │
│  │  compound   │    │ + Tool Use  │    │ calculator  │     │
│  │  interest"  │    │             │    │ tool: $..."│     │
│  └─────────────┘    └─────────────┘    └─────────────┘     │
│                             │                               │
│                             ▼                               │
│                      ┌─────────────┐                       │
│                      │    TOOLS    │                       │
│                      │ ┌─────────┐ │                       │
│                      │ │Calculator│ │                       │
│                      │ ├─────────┤ │                       │
│                      │ │Web Search│ │                       │
│                      │ ├─────────┤ │                       │
│                      │ │File I/O │ │                       │
│                      │ └─────────┘ │                       │
│                      └─────────────┘                       │
└─────────────────────────────────────────────────────────────┘
```

## 🔧 工具 类型

### 1. **Function 工具**
你创建的自定义 Python functions：
```python
@function_tool
def calculate_compound_interest(principal: float, rate: float, time: int) -> float:
    """Calculate compound interest"""
    return principal * (1 + rate) ** time
```

### 2. **Built-in 工具**
OpenAI 提供强大的预构建 工具：
- **WebSearchTool**：在网络上搜索最新信息
- **CodeInterpreterTool**：安全执行 Python code
- **FileSearchTool**：搜索已上传文件

## 🚀 教程概览

本教程包含**三个聚焦的 工具 integration 示例**：

### **1. Function 工具** (`3_1_function_tools/`)
- 将自定义 Python functions 作为 工具
- `@function_tool` decorator 用法
- 基础数学和 utility functions

### **2. Built-in 工具** (`3_2_builtin_tools/`)
- OpenAI 的 WebSearch工具 integration
- 用于计算的 CodeInterpreterTool
- 预构建 工具 capabilities

### **3. 智能体 as 工具** (`3_3_agents_as_tools/`)
- 将 智能体 作为 工具 用于 orchestration
- 专用 智能体 coordination
- 高级 智能体 composition patterns

## 📁 项目结构

```
3_tool_using_agent/
├── README.md                    # This file - concept explanation
├── requirements.txt             # Dependencies
├── 3_1_function_tools/          # Custom function tools
│   ├── __init__.py
│   ├── tools.py                # Custom tool definitions
│   └── agent.py                # Agent with function tools (25 lines)
├── 3_2_builtin_tools/           # Built-in tools integration
│   ├── __init__.py
│   └── agent.py                # Agent with built-in tools (30 lines)
├── 3_3_agents_as_tools/         # Agents as tools pattern
│   ├── __init__.py
│   ├── agent.py                # Basic agent orchestration (40 lines)
│   └── advanced_agent.py       # Custom agent tools with Runner config
├── app.py                      # Streamlit web interface (optional)
└── env.example                 # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何使用 `@function_tool` 创建自定义 function 工具
- ✅ 如何集成 WebSearch 和 CodeInterpreter 等内置 工具
- ✅ 智能体 如何决定何时以及如何使用 工具
- ✅ 工具 design 和 integration 的最佳实践
- ✅ Error handling 和 工具 validation

## 🚀 开始使用

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **安装依赖项**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置环境变量**：
   ```bash
   cp env.example .env
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **测试 calculator 智能体**：
   ```bash
   python calculator_agent.py
   ```

4. **测试 research 智能体**：
   ```bash
   python research_agent.py
   ```

5. **测试 data analysis 智能体**：
   ```bash
   python data_analysis_agent.py
   ```

6. **运行交互式 web interface**：
   ```bash
   streamlit run app.py
   ```

## 🧪 示例用例

### 智能体 as 工具
尝试这些 orchestration 请求：
- "Translate 'Hello, how are you?' to Spanish and French"
- "Say 'Good morning' in all available languages"
- "Research artificial intelligence and write a professional summary"

### Research 智能体
尝试这些信息请求：
- "What's the latest news about artificial intelligence?"
- "Find information about renewable energy trends in 2024"
- "Search for Python programming best practices"

### Data Analysis 智能体
尝试这些数据请求：
- "Analyze this CSV data: [paste some data]"
- "Create a simple bar chart of sales data"
- "Calculate statistical measures for this dataset"

## 🔧 关键 工具 Patterns

### 1. **简单 Function 工具**
```python
@function_tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together"""
    return a + b
```

### 2. **带 Validation 的复杂 Function 工具**
```python
@function_tool
def get_weather(city: str, units: str = "metric") -> str:
    """Get current weather for a city"""
    if not city.strip():
        return "Error: City name cannot be empty"

    # API call logic here
    return f"Weather data for {city}"
```

### 3. **智能体 as 工具 Integration**
```python
from agents import Agent

# Define specialized agents
translator = Agent(name="Translator", instructions="Translate text")

# Use agent as a tool
orchestrator = Agent(
    name="Orchestrator",
    instructions="Coordinate translation tasks",
    tools=[
        translator.as_tool(
            tool_name="translate_text",
            tool_description="Translate user's message"
        )
    ]
)
```

## 💡 工具 Design 最佳实践

1. **清晰的 Docstrings**：工具 需要描述性 docstrings，帮助 智能体 理解其用途
2. **Type Hints**：始终为参数和返回值使用合适的 type hints
3. **Error Handling**：优雅处理错误并返回有意义的消息
4. **简单参数**：保持 工具 parameters 简单且定义清晰
5. **单一职责**：每个 工具 都应该把一件事做好

## 🔗 下一步

完成本教程后，你就可以继续：
- **[Tutorial 4: Runner Execution Methods](../4_running_agents/README.md)** - 掌握不同 execution patterns
- **[Tutorial 5: Context Management](../5_context_management/README.md)** - 管理交互之间的 state
- **[Tutorial 6: 护栏 & Validation](../6_护栏_validation/README.md)** - 添加 safety 和 validation

## 🚨 故障排查

- **工具 Not Called**：检查你的 工具 docstring 是否清楚描述其用途
- **Type Errors**：确认 parameter types 与 function signature 匹配
- **Import Issues**：确保已经导入 `function_tool` decorator
- **API Errors**：对于内置 工具，请检查你的 OpenAI API key 和权限
