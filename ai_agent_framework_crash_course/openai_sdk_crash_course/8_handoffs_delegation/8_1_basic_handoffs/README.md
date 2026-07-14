# 基础移交

演示使用 OpenAI Agents SDK 移交系统进行基础的智能体到智能体任务委派。

## 🎯 本示例演示内容

- **智能体移交**：在专门智能体之间进行简单任务委派
- **自动工具创建**：移交会自动创建转移工具
- **分诊模式**：根据请求类型进行智能路由
- **专门智能体**：分别处理账单和技术支持的不同智能体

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

   # 测试 basic 移交
   asyncio.run(main())
   ```

## 💡 关键概念

- **移交定义**：将智能体添加到 `移交` 参数
- **工具生成**：自动创建 `transfer_to_*` 工具
- **智能体专门化**：不同智能体负责不同专业领域
- **智能路由**：LLM 决定转移给哪个智能体

## 🧪 可用示例

### 账单智能体移交
- "I was charged twice for my subscription"
- "Can you help me get a refund?"
- "What are my payment options?"

### 技术支持移交
- "My app keeps crashing"
- "I can't upload photos"
- "The app won't load"

### 无需移交
- "What are your customer service hours?"
- "How do I contact support?"
- "What services do you offer?"

## 💻 智能体架构

```python
# Specialized agents
billing_agent = Agent(name="Billing Agent", instructions="Handle billing issues")
technical_agent = Agent(name="Technical Support Agent", instructions="Handle technical issues")

# Triage agent with handoffs
triage_agent = Agent(
    name="Customer Service Triage Agent",
    handoffs=[billing_agent, technical_agent]  # Creates tools automatically
)
```

## 🔗 后续步骤

- [高级移交](../8_2_advanced_handoffs/README.md) - 自定义配置和回调
- [教程 9：Multi-智能体 Orchestration](../../9_multi_agent_orchestration/README.md) - 复杂工作流
