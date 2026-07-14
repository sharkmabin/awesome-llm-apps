# 🔍 教程 10：追踪与可观测性

掌握内置追踪带来的监控与调试能力！本教程将教你如何使用 OpenAI Agents SDK 完整的追踪系统，在开发和生产环境中可视化、调试并监控你的智能体工作流。

## 🎯 你将学到什么

- **内置追踪**：自动捕获 LLM 生成、工具调用和移交
- **Trace 与 Span**：理解工作流结构和执行流程
- **自定义追踪**：为复杂工作流创建自定义 trace 和 span
- **生产监控**：调试与性能优化

## 🧠 核心概念：什么是追踪？

追踪提供**完整的工作流监控**，会自动捕获智能体执行期间的每个事件：

- **LLM 生成**：模型调用、输入、输出和性能
- **工具调用**：函数执行、参数和结果
- **移交**：智能体之间的委派与上下文传递
- **护栏**：输入/输出验证事件
- **自定义事件**：你自己的监控点

```
┌─────────────────────────────────────────────────────────────┐
│                    TRACING ARCHITECTURE                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  AGENT WORKFLOW                                             │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    AUTOMATIC CAPTURE                       │
│  │    TRACE    │◀─────────────────────────────────────────┐ │
│  │ (Workflow)  │                                          │ │
│  └─────────────┘                                          │ │
│       │                                                   │ │
│       ▼                                                   │ │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    │ │
│  │    SPAN     │    │    SPAN     │    │    SPAN     │    │ │
│  │ (LLM Call)  │    │ (Tool Call) │    │ (Handoff)   │    │ │
│  └─────────────┘    └─────────────┘    └─────────────┘    │ │
│       │                    │                    │         │ │
│       ▼                    ▼                    ▼         │ │
│  ┌─────────────────────────────────────────────────────┐  │ │
│  │         OPENAI TRACES DASHBOARD                     │  │ │
│  │    • Execution Visualization                        │  │ │
│  │    • Performance Metrics                            │__| │
│  │    • Debug Information                              │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程演示**三种关键追踪模式**：

### **1. 默认追踪** (`default_tracing.py`)
- 内置自动追踪（默认启用）
- 理解 trace 和 span 的结构
- 基础工作流监控

### **2. 自定义追踪** (`custom_tracing.py`)
- 为多步骤工作流创建自定义 trace
- 添加用于监控点的自定义 span
- 将多次智能体运行归入同一个 trace

### **3. 高级可观测性** (`advanced_observability.py`)
- 敏感数据处理与配置
- 面向外部系统的自定义 trace processor
- 生产监控模式

## 📁 项目结构

```
8_tracing_observability/
├── README.md                    # This file - concept explanation
├── requirements.txt             # Dependencies
├── default_tracing.py           # Built-in tracing basics (35 lines)
├── custom_tracing.py            # Custom traces and spans (45 lines)
├── advanced_observability.py    # Production tracing patterns (40 lines)
├── app.py                      # Streamlit tracing dashboard (optional)
└── env.example                 # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 内置追踪如何捕获智能体工作流事件
- ✅ trace（工作流）与 span（操作）的区别
- ✅ 如何为复杂的多步骤工作流创建自定义 trace
- ✅ 如何在生产环境中监控和调试智能体性能
- ✅ 如何与外部可观测性系统集成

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
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **测试默认追踪**：
   ```bash
   python default_tracing.py
   ```

4. **尝试自定义追踪**：
   ```bash
   python custom_tracing.py
   ```

5. **探索高级模式**：
   ```bash
   python advanced_observability.py
   ```

## 🧪 示例用例

### 默认追踪
- 自动监控基础智能体工作流
- 调试工具调用失败和 LLM 生成问题
- 跟踪用于优化的性能指标

### 自定义追踪
- 在复杂工作流中分组相关的智能体运行
- 在业务逻辑中添加自定义监控点
- 创建用于调试的分层 span 结构

### 高级可观测性
- 为合规要求配置敏感数据处理
- 将 trace 导出到外部监控系统
- 设置生产环境告警和仪表盘

## 🔧 关键追踪模式

### 1. **默认追踪（自动）**
```python
from agents import Agent, Runner

agent = Agent(name="Assistant")
# Tracing happens automatically - no setup required!
result = await Runner.run(agent, "Hello")
# View traces at: https://platform.openai.com/traces
```

### 2. **创建自定义 Trace**
```python
from agents import Agent, Runner, trace

with trace("Multi-step Workflow") as my_trace:
    result1 = await Runner.run(agent, "Step 1")
    result2 = await Runner.run(agent, "Step 2")
    # Both runs are part of the same trace
```

### 3. **自定义 Span**
```python
from agents import custom_span

with custom_span("Data Processing") as span:
    # Your custom logic here
    data = process_data()
    span.add_event("Processing complete", {"records": len(data)})
```

## 💡 追踪设计最佳实践

1. **有意义的名称**：使用描述清楚的 trace 和 span 名称
2. **逻辑分组**：将相关操作归入同一个 trace
3. **自定义事件**：把关键业务事件作为自定义 span 添加
4. **敏感数据**：按合规要求配置数据处理方式
5. **性能监控**：跟踪执行时间和资源使用情况

## 🚨 重要说明

- **默认启用**：追踪会自动启用
- **零数据保留**：ZDR 策略组织无法使用追踪
- **免费仪表盘**：可在 OpenAI Traces dashboard 查看 trace
- **按需禁用**：设置 `OPENAI_AGENTS_DISABLE_TRACING=1` 即可禁用

## 🔗 下一步

完成本教程后，你将可以继续学习：
- **[教程 9：移交 & Delegation](../8_handoffs_delegation/README.md)** - 智能体移交与任务委派
- **[教程 10：Multi-智能体 Orchestration](../9_multi_agent_orchestration/README.md)** - 复杂多智能体工作流
- **[教程 11：Production Patterns](../11_voice/README.md)** - 真实世界部署策略

## 🚨 故障排除

- **看不到 Trace**：检查 OpenAI API key 和网络连接
- **缺少 Span**：确保操作位于 trace 上下文内
- **性能问题**：配置敏感数据过滤
- **ZDR 策略**：追踪不可用 - 请禁用追踪或使用自定义 processor

## 💡 专业提示

- **从简单开始**：先使用默认追踪，再按需添加自定义 trace
- **策略化命名**：为 trace/span 使用一致的命名约定
- **监控性能**：持续跟踪执行时间趋势
- **外部集成**：为你的监控栈考虑自定义 processor
- **开发与生产**：为不同环境采用不同的追踪策略
