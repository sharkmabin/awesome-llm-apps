# Product Review 智能体

一个复杂的 structured output 智能体，用于演示面向产品评论分析的高级 Pydantic schemas。

## 🎯 本示例演示内容

- **Complex Schemas**：包含多种数据类型的多 field Pydantic models
- **List Fields**：用于优缺点分析的字符串数组
- **Boolean Logic**：基于评论内容的推荐决策
- **Sentiment Analysis**：自动情感分类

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

   review_text = "This laptop is amazing! Great performance, long battery life, but a bit heavy."
   result = Runner.run_sync(root_agent, f"Analyze this review: {review_text}")
   print(result.final_output)  # Returns ProductReview object
   ```

## 💡 关键概念

- **Rating Validation**：整数约束（1-5 stars）
- **Sentiment Enum**：自动 positive/negative/neutral 分类
- **List Processing**：提取多个优点和缺点
- **Optional Fields**：处理缺失的 reviewer 信息

## 🧪 示例输出

```python
{
    "product_name": "Gaming Laptop XYZ",
    "rating": 4,
    "summary": "Great performance but heavy design",
    "sentiment": "positive",
    "pros": ["Great performance", "Long battery life", "Good display"],
    "cons": ["Heavy weight", "Expensive price"],
    "recommend": true,
    "reviewer_name": "TechEnthusiast123"
}
```

## 🔗 下一步

- [Support Ticket 智能体](../2_1_support_ticket_agent/README.md) - 基础 structured output
- [Tutorial 3: 工具 Using 智能体](../../3_tool_using_agent/README.md) - 为 智能体 添加 工具
