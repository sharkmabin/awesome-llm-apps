# 🤝 教程 8：移交与委派

掌握智能体到智能体的任务委派。本教程会教你如何使用 OpenAI Agents SDK 的移交系统，创建能够智能地相互委派任务的专门智能体，从而构建强大的多智能体工作流。

## 🎯 你将学到什么

- **智能体移交**：在专门智能体之间委派任务
- **移交配置**：自定义工具名称、描述和回调
- **输入过滤**：控制在智能体之间传递哪些上下文
- **分诊模式**：构建智能路由和委派系统

## 🧠 核心概念：什么是移交？

移交支持**智能体专门化与委派**，让智能体可以将任务转给具备特定专业能力的其他智能体。可以把移交理解为一个**智能路由系统**，它会：

- 为不同领域创建专门智能体（支持、账单、技术）
- 根据用户需求进行智能任务委派
- 在智能体转移过程中保持对话上下文
- 提供自定义路由逻辑和输入过滤

```
┌─────────────────────────────────────────────────────────────┐
│                    HANDOFF WORKFLOW                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  USER REQUEST                                               │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. ANALYZE REQUEST                      │
│  │   TRIAGE    │                                            │
│  │   AGENT     │    2. DECIDE DELEGATION                    │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. CALL HANDOFF TOOL                    │
│  │   HANDOFF   │    "transfer_to_billing_agent"             │
│  │    TOOL     │                                            │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    4. TRANSFER CONTEXT                     │
│  │  BILLING    │    (with optional filtering)               │
│  │   AGENT     │                                            │
│  └─────────────┘    5. PROCESS REQUEST                      │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    6. RETURN RESPONSE                      │
│  │  RESPONSE   │                                            │
│  │   TO USER   │                                            │
│  └─────────────┘                                            │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程演示**关键移交模式**：

### **1. 基础移交** (`basic_handoffs.py`)
- 简单的智能体到智能体委派
- 客户支持分诊示例
- 根据移交定义自动创建工具

### **2. 高级移交** (`advanced_handoffs.py`)
- 带回调的自定义移交配置
- 输入过滤和上下文管理
- 带结构化输入数据的移交

## 📁 项目结构

```
8_handoffs_delegation/
├── README.md                # This file - concept explanation
├── requirements.txt         # Dependencies
├── basic_handoffs.py        # Simple agent handoffs (40 lines)
├── advanced_handoffs.py     # Advanced handoff patterns (50 lines)
├── app.py                  # Streamlit handoff demo (optional)
└── env.example             # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何为任务委派创建智能体移交
- ✅ 如何使用自定义名称和描述配置移交工具
- ✅ 如何使用输入过滤器控制上下文转移
- ✅ 如何构建包含多个智能体的智能分诊系统
- ✅ 何时以及如何使用移交，而不是直接智能体编排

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

3. **测试基础移交**：
   ```bash
   python basic_handoffs.py
   ```

4. **尝试高级模式**：
   ```bash
   python advanced_handoffs.py
   ```

## 🔧 关键移交模式

### 1. **基础移交设置**
```python
from agents import Agent, handoff

billing_agent = Agent(name="Billing Agent")
support_agent = Agent(name="Support Agent")

triage_agent = Agent(
    name="Triage Agent",
    handoffs=[billing_agent, support_agent]  # Creates tools automatically
)
```

### 2. **自定义移交配置**
```python
from agents import Agent, handoff

def on_handoff_callback(ctx):
    print(f"Handoff to {ctx.agent.name} initiated")

custom_handoff = handoff(
    agent=billing_agent,
    tool_name_override="escalate_to_billing",
    tool_description_override="Transfer complex billing issues",
    on_handoff=on_handoff_callback
)
```

### 3. **输入过滤**
```python
from agents.extensions import handoff_filters

filtered_handoff = handoff(
    agent=support_agent,
    input_filter=handoff_filters.remove_all_tools  # Clean context
)
```

## 💡 移交设计最佳实践

1. **清晰专门化**：每个智能体都应有明确的专业领域
2. **智能路由**：为 LLM 使用描述性工具名称和指令
3. **上下文管理**：考虑哪些上下文应在智能体之间转移
4. **回调集成**：使用回调处理日志、指标和工作流
5. **输入验证**：传递特定数据时使用结构化输入

## 🔗 后续步骤

完成本教程后，你可以继续学习：
- **[教程 9：Multi-智能体 Orchestration](../9_multi_agent_orchestration/README.md)** - 使用并行执行构建复杂多智能体工作流
- **[教程 10：Tracing & Observability](../10_tracing_observability/README.md)** - 监控和调试
- **[教程 11：Production Patterns](../11_voice/README.md)** - 真实部署策略

## 💡 实用技巧

- **从简单开始**：先使用基础移交，再逐步增加复杂度
- **清晰指令**：让智能体角色和移交触发条件明确
- **测试路由**：验证 LLM 会为不同场景选择正确智能体
- **监控移交**：使用回调和 tracing 跟踪委派模式
- **上下文策略**：规划智能体之间应转移哪些信息
