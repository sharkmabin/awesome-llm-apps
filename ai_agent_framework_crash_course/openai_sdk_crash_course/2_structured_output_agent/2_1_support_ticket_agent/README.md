# Support Ticket 智能体

一个 structured output 智能体，用于演示基于 Pydantic schema 的响应，以创建客户支持工单。

## 🎯 本示例演示内容

- **Structured Output**：使用 Pydantic models 定义 response schemas
- **Enum Types**：带受控取值的优先级级别
- **Optional Fields**：包含必填和可选属性的灵活 schema
- **Field Validation**：输入 validation 和 description metadata

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp ../env.example .env
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行 智能体**：
   ```python
   from agents import Runner
   from agent import root_agent

   result = Runner.run_sync(root_agent, "I can't log into my account and it's urgent!")
   print(result.final_output)  # Returns SupportTicket object
   ```

## 💡 关键概念

- **Pydantic Models**：定义结构化 response schemas
- **Enum Validation**：优先级级别（low、medium、high、critical）
- **Field Descriptions**：帮助 LLM 理解 field requirements
- **Optional Fields**：处理 optional 和 required data

## 🧪 示例用法

```python
# The agent will return a SupportTicket object like:
{
    "title": "Account Login Issue",
    "description": "User unable to access account",
    "priority": "high",
    "category": "account_access",
    "steps_to_reproduce": ["Go to login page", "Enter credentials", "Error occurs"],
    "estimated_resolution_time": "2-4 hours"
}
```

## 🔗 下一步

- [Product Review 智能体](../2_2_product_review_agent/README.md) - 复杂 structured output
- [Email Generator 智能体](../README.md) - 简单 structured output
- [Tutorial 3: 工具 Using 智能体](../../3_tool_using_agent/README.md) - 为 智能体 添加 工具
