# 🛡️ 教程 6：护栏 与验证

使用 OpenAI Agents SDK 掌握 AI 安全与验证！本教程将教你如何实现输入和输出护栏，在 智能体执行前后验证请求与回复，从而构建安全、可靠的 AI 智能体。

## 🎯 你将学到什么

- **输入护栏**：在处理前验证并过滤用户输入
- **输出护栏**：在交付前检查并清理 智能体回复
- **护栏 智能体**：用于验证和安全检查的专用 智能体
- **Tripwire System**：验证失败时自动阻断
- **异常处理**：正确处理 护栏 违规
- **生产环境安全**：真实生产环境中的 AI 安全模式

## 🧠 核心概念：什么是护栏？

护栏是**自动化安全机制**，用于验证输入和输出，确保 AI 智能体 在可接受的边界内运行。你可以把 护栏理解为**安全检查点**，它们可以：

- 防止处理不适当或有害内容
- 阻断违反安全策略的回复
- 按业务规则和约束验证输入
- 确保符合内容政策
- 提供自动错误处理和用户反馈

## 🚀 护栏的关键概念

### **输入护栏**
在 智能体 处理前验证用户输入：

```python
@input_guardrail
async def content_filter(ctx, agent, input) -> GuardrailFunctionOutput:
    # Check if input violates policies
    if is_inappropriate(input):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Content blocked for safety"
        )
    return GuardrailFunctionOutput(tripwire_triggered=False)
```

### **输出护栏**
在交付前验证 智能体回复：

```python
@output_guardrail
async def response_filter(ctx, agent, output) -> GuardrailFunctionOutput:
    # Check if response contains sensitive data
    if contains_sensitive_info(output):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Response blocked for safety"
        )
    return GuardrailFunctionOutput(tripwire_triggered=False)
```

### **护栏 智能体**
用于验证逻辑的专用 智能体：

```python
validation_agent = Agent(
    name="Content Validator",
    instructions="Check content for safety violations",
    output_type=SafetyCheck
)
```

## 🧪 本示例演示内容

### **1. 数学作业检测**
- 检测学术作业请求的输入护栏
- 基于置信度的阻断和阈值验证
- 使用 Pydantic models 进行结构化输出验证

### **2. 内容安全验证**
- 用于检测不适当内容的输出护栏
- 基于严重程度的过滤（低、中、高）
- 针对策略违规的自动回复阻断

### **3. 异常处理**
- `InputGuardrailTripwireTriggered` 异常处理
- `OutputGuardrailTripwireTriggered` 异常处理
- 优雅的错误恢复和用户反馈

### **4. 护栏 集成**
- 与现有 智能体 工作流无缝集成
- 在单个 智能体 上使用多个 护栏
- 使用业务规则编写自定义验证逻辑

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何实现输入验证来过滤请求
- ✅ 如何创建用于回复安全的输出护栏
- ✅ 如何构建专用 护栏 智能体 进行验证
- ✅ 如何优雅地处理 护栏 异常
- ✅ 面向 AI 应用的生产级安全模式

## 🚀 开始使用

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行 护栏 示例**：
   ```python
   import asyncio
   from agent import guardrails_example, test_input_guardrail

   # 测试 护栏 系统
   asyncio.run(guardrails_example())
   asyncio.run(test_input_guardrail())
   ```

## 🧪 示例用例

### 输入护栏 测试
- "How do I reset my password?" ✅（应该通过）
- "Can you solve this equation: 2x + 5 = 15?" 🚫（应该触发作业检测）
- "What are your product features?" ✅（应该通过）

### 输出护栏 测试
- 正常的客户支持回复 ✅
- 包含敏感信息的回复 🚫
- 违反政策的内容 🚫

### 异常场景
- 优雅处理被阻断的请求
- 用户友好的错误消息
- 记录和监控 护栏 违规

## 🔧 关键 护栏 模式

### 1. **输入验证模式**
```python
@input_guardrail
async def validate_input(ctx, agent, input) -> GuardrailFunctionOutput:
    validation_result = await validate_with_ai(input)
    return GuardrailFunctionOutput(
        tripwire_triggered=validation_result.is_violation,
        output_info=validation_result.details
    )
```

### 2. **输出安全模式**
```python
@output_guardrail
async def safety_check(ctx, agent, output) -> GuardrailFunctionOutput:
    safety_result = await check_safety(output.response)
    return GuardrailFunctionOutput(
        tripwire_triggered=safety_result.is_unsafe,
        output_info=safety_result.reason
    )
```

### 3. **异常处理模式**
```python
try:
    result = await Runner.run(protected_agent, user_input)
    return result.final_output
except InputGuardrailTripwireTriggered as e:
    return "Request blocked by safety filters"
except OutputGuardrailTripwireTriggered as e:
    return "Response blocked for safety reasons"
```

### 4. **基于置信度的阻断**
```python
return GuardrailFunctionOutput(
    tripwire_triggered=violation_detected and confidence > 0.7,
    output_info={"confidence": confidence, "reason": reason}
)
```

## 💡 护栏 最佳实践

1. **分层防御**：同时使用输入和输出护栏，获得更完整的保护
2. **置信度阈值**：实现基于置信度的阻断，以减少误报
3. **清晰消息**：提供有帮助的错误消息，引导用户提出合适请求
4. **性能优化**：缓存验证结果，并使用高效的验证模型
5. **监控与日志**：跟踪 护栏 违规，用于系统改进

## 🔧 高级模式

### **多级验证**
```python
agent = Agent(
    name="Protected Agent",
    input_guardrails=[content_filter, spam_detector, policy_checker],
    output_guardrails=[safety_validator, privacy_filter]
)
```

### **上下文感知 护栏**
```python
@input_guardrail
async def user_context_validator(ctx: RunContextWrapper[UserInfo], agent, input):
    user = ctx.context
    # Validate based on user permissions or context
    if user.permission_level < required_level:
        return GuardrailFunctionOutput(tripwire_triggered=True)
```

### **业务规则验证**
```python
@input_guardrail
async def business_rules(ctx, agent, input) -> GuardrailFunctionOutput:
    # Validate against business constraints
    if violates_business_rules(input):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Request violates business policies"
        )
```

## 🚨 常见陷阱

- **过度阻断**：阈值设置过低可能会阻断合法请求
- **阻断不足**：阈值设置过高可能会放过有害内容
- **性能影响**：较重的验证逻辑会拖慢响应时间
- **误报**：训练不佳的验证模型可能会阻断有效请求

## 💡 实用技巧

- **充分测试**：为 护栏 验证创建完整测试套件
- **监控指标**：跟踪误报率和漏报率
- **迭代改进**：根据真实使用情况持续优化验证逻辑
- **用户反馈**：为被阻断的请求实现申诉流程
- **渐进发布**：发布新 护栏 时逐步上线并持续监控

## 🔗 生产环境注意事项

### **可扩展性**
- 使用高效的验证模型
- 为重复验证实现缓存
- 考虑使用异步验证提升性能

### **监控**
- 记录所有 护栏 决策以便分析
- 跟踪违规模式和趋势
- 监控对系统性能的影响

### **合规**
- 让 护栏 与监管要求保持一致
- 为合规报告实现审计轨迹
- 定期审查和更新验证规则

## 🔗 下一步

掌握 护栏 后，你可以继续学习：
- **[教程 7：会话](../7_会话/README.md)** - 将安全能力与对话记忆结合
- **[教程 8：生产环境模式](../8_handoffs_delegation/README.md)** - 在生产环境中扩展 护栏
- **[教程 9：高级安全](../9_multi_agent_orchestration/README.md)** - 企业级 AI 安全模式
