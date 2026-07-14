# 高级移交

演示高级移交配置，包括回调、结构化输入和自定义工具命名。

## 🎯 本示例演示内容

- **自定义移交配置**：使用 `移交()` 函数
- **回调函数**：移交触发时执行代码
- **结构化输入数据**：随移交传递特定数据
- **工具自定义**：自定义工具名称和描述

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp ../env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行智能体**：
   ```python
   import asyncio
   from agent import main

   # 测试 advanced 移交
   asyncio.run(main())
   ```

## 💡 关键概念

- **移交() 函数**：自定义移交配置
- **回调执行**：用于跟踪的 on_handoff 函数
- **结构化输入**：用于移交数据的 Pydantic 模型
- **工具覆盖**：自定义工具名称和描述

## 🧪 高级特性

### 使用结构化数据升级
```python
class EscalationData(BaseModel):
    reason: str
    priority: str
    customer_id: str

escalation_handoff = handoff(
    agent=escalation_agent,
    tool_name_override="escalate_to_manager",
    input_type=EscalationData
)
```

### 回调函数
```python
async def on_escalation_handoff(ctx, input_data):
    print(f"🚨 ESCALATION: {input_data.reason}")
    # Log to monitoring system
    # Send notifications
    # Update tickets
```

### 自定义工具配置
- **tool_name_override**：自定义工具名称
- **tool_description_override**：自定义工具描述
- **input_filter**：控制转移哪些上下文
- **is_enabled**：动态启用/禁用移交

## 💻 高级模式

### 升级移交
- 愤怒客户场景
- 高价值退款请求
- 复杂技术问题

### 回调集成
- 日志记录和监控
- 通知系统
- 指标跟踪

### 输入过滤
- 上下文清理
- 移除敏感数据
- 对话净化

## 🔗 后续步骤

- [基础移交](../8_1_basic_handoffs/README.md) - 移交基础
- [教程 9：Multi-智能体 Orchestration](../../9_multi_agent_orchestration/README.md) - 复杂工作流
