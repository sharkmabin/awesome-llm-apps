# 自定义追踪

演示高级追踪模式，包括用于复杂多智能体系统的自定义 trace、span 和工作流组织方式。

## 🎯 本示例演示内容

- **自定义 Trace**：将多次智能体运行分组到单个工作流中
- **自定义 Span**：添加业务逻辑监控点
- **分层跟踪**：为复杂操作使用嵌套 span
- **Trace 元数据**：使用分组和元数据组织 trace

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

   # 测试自定义追踪模式
   asyncio.run(main())
   ```

## 💡 关键概念

- **trace() 上下文管理器**：创建自定义工作流分组
- **custom_span()**：添加业务逻辑监控
- **Trace 元数据**：工作流命名与组织
- **分层结构**：用于复杂操作的嵌套 span

## 🧪 自定义追踪模式

### 多步骤工作流 Trace
```python
with trace("Research and Analysis Workflow") as workflow_trace:
    # Step 1: Research
    research_result = await Runner.run(research_agent, "Research AI in healthcare")

    # Step 2: Analysis
    analysis_result = await Runner.run(analysis_agent, f"Analyze: {research_result.final_output}")

    # Step 3: Summary
    summary_result = await Runner.run(analysis_agent, f"Summarize: {analysis_result.final_output}")
```

### 自定义业务逻辑 Span
```python
with trace("Document Processing Workflow") as doc_trace:

    with custom_span("Data Preparation") as prep_span:
        # Your business logic here
        data = prepare_data()
        prep_span.add_event("Data loaded", {"records": 100})
        prep_span.add_event("Data validated", {"errors": 0})

    with custom_span("AI Processing") as ai_span:
        result = await Runner.run(agent, "Process the data")
        ai_span.add_event("Processing complete", {
            "output_length": len(result.final_output)
        })
```

### 分层 Span
```python
with trace("E-commerce Order Processing") as order_trace:

    with custom_span("Order Validation") as validation_span:

        # Nested span for inventory check
        with custom_span("Inventory Check") as inventory_span:
            inventory_span.add_event("Stock verified", {"available": True})

        # Nested span for payment validation
        with custom_span("Payment Validation") as payment_span:
            payment_span.add_event("Payment authorized", {"amount": 99.99})
```

## 💻 高级功能

### Trace 元数据与分组
```python
conversation_id = "conv_12345"

# First interaction in conversation
with trace(
    "Customer Support - Initial Inquiry",
    group_id=conversation_id,
    metadata={"customer_id": "cust_789", "priority": "high"}
) as trace1:
    result1 = await Runner.run(support_agent, "How do I reset my password?")

# Follow-up interaction in same conversation
with trace(
    "Customer Support - Follow-up",
    group_id=conversation_id,
    metadata={"customer_id": "cust_789", "interaction": 2}
) as trace2:
    result2 = await Runner.run(support_agent, f"Based on this context: {result1.final_output}")
```

### 事件跟踪
```python
with custom_span("Business Process") as span:
    span.add_event("Process started", {"timestamp": datetime.now()})
    # Business logic here
    span.add_event("Milestone reached", {"progress": "50%"})
    # More business logic
    span.add_event("Process completed", {"status": "success"})
```

## 🔍 自定义追踪的好处

### 工作流组织
- **分组相关操作**：将多次智能体运行放入单个 trace
- **业务逻辑可见性**：在 AI 之外监控自定义流程
- **性能分析**：跟踪端到端工作流性能

### 生产监控
- **错误关联**：关联多个组件中的失败
- **性能优化**：识别复杂工作流中的瓶颈
- **用户旅程跟踪**：跨多次交互追踪对话

### 调试与分析
- **理解复杂工作流**：可视化多步骤流程
- **上下文保留**：维护相关操作之间的关系
- **元数据组织**：按业务条件筛选和搜索 trace

## 🔗 下一步

- [默认追踪](../10_1_default_tracing/README.md) - 基础追踪入门
- [教程 11：Production Patterns](../../11_voice/README.md) - 真实世界部署
