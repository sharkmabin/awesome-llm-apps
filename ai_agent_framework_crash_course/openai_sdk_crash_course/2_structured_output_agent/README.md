# 🎯 Tutorial 2：Structured Output 智能体

学习如何使用 Pydantic models 创建返回**类型安全、结构化数据**的 智能体。本教程会教你如何确保 智能体 返回一致且经过验证的 JSON responses，让你的应用能够可靠处理。

## 🎯 你将学到什么

- **Structured Outputs**：使用 Pydantic models 定义 response schemas
- **Type Safety**：确保一致的数据类型和 validation
- **JSON Schema Generation**：从 Python classes 自动创建 schema
- **Output Validation**：内置 validation 和 error handling

## 🧠 核心概念：为什么需要 Structured Outputs？

传统 AI responses 是非结构化文本，很难通过程序处理。Structured outputs 通过以下方式解决这个问题：

- **Consistency**：始终返回相同的数据结构
- **Validation**：自动类型检查和数据 validation
- **Integration**：易于与数据库、APIs 和应用集成
- **Reliability**：减少解析错误，提高应用稳定性

```
┌─────────────────────────────────────────────────────────────┐
│                    UNSTRUCTURED vs STRUCTURED               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  UNSTRUCTURED OUTPUT:                                       │
│  "The customer John Doe submitted a high priority           │
│   billing issue about charges on January 15th..."           │
│                                                             │
│  STRUCTURED OUTPUT:                                         │
│  {                                                          │
│    "customer_name": "John Doe",                             │
│    "issue_type": "billing",                                 │
│    "priority": "high",                                      │
│    "date_submitted": "2024-01-15",                          │
│    "description": "Incorrect charges on account"            │
│  }                                                          │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程包含**三个聚焦的 structured output 示例**：

### **1. Support Ticket 智能体** (`2_1_support_ticket_agent/`)
- 使用 enums 的基础 structured output
- 必填和可选 fields
- Business validation patterns

### **2. Product Review 智能体** (`2_2_product_review_agent/`)
- 复杂 sentiment analysis schema
- List fields 和 nested validation
- Rating classification logic

### **3. Email Generator 智能体** (`2_3_email_generator_agent/`)
- 简单的双 field 结构
- 用于 tone 的 enum validation
- Content formatting patterns

## 📁 项目结构

```
2_structured_output_agent/
├── README.md                    # This file - concept explanation
├── requirements.txt             # Dependencies
├── 2_1_support_ticket_agent/    # Basic structured output
│   ├── __init__.py
│   └── agent.py                # Support ticket schema (35 lines)
├── 2_2_product_review_agent/    # Complex structured output
│   ├── __init__.py
│   └── agent.py                # Product review analysis (45 lines)
├── 2_3_email_generator_agent/   # Simple structured output
│   ├── __init__.py
│   └── agent.py                # Email content generation (30 lines)
├── app.py                      # Streamlit web interface (optional)
└── env.example                 # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何为 智能体 outputs 定义 Pydantic models
- ✅ 在 智能体 中使用 `output_type` 参数
- ✅ 使用 nested models 表达复杂数据结构
- ✅ 用于受控词表的 enum validation
- ✅ Optional fields 和 default values
- ✅ Custom validation methods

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

3. **测试 support ticket 智能体**：
   ```bash
   python support_ticket_agent.py
   ```

4. **测试 product review 智能体**：
   ```bash
   python product_review_agent.py
   ```

5. **运行交互式 web interface**：
   ```bash
   streamlit run app.py
   ```

## 🧪 示例用例

### Support Ticket 智能体
尝试这些客户投诉：
- "My billing statement shows duplicate charges for last month's subscription"
- "I can't log into my account and need immediate help"
- "The app keeps crashing when I try to upload files"

### Product Review 智能体
尝试这些产品评论：
- "This laptop is amazing! Great battery life and super fast. Would definitely recommend. 5 stars!"
- "The phone camera quality is poor and battery drains quickly. Not worth the price."
- "Decent product but shipping took forever. Customer service was helpful though."

## 🔧 关键 Pydantic Patterns

### 1. **带 Enums 的基础 Model**
```python
class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class SupportTicket(BaseModel):
    priority: Priority
    category: str
```

### 2. **带 Defaults 的 Optional Fields**
```python
class Review(BaseModel):
    rating: int = Field(ge=1, le=5)
    sentiment: str
    recommend: Optional[bool] = None
```

### 3. **复杂 Nested Structures**
```python
class ProductReview(BaseModel):
    product_info: ProductInfo
    review_data: ReviewData
    analysis: ReviewAnalysis
```

## 🔗 下一步

完成本教程后，你就可以继续：
- **[Tutorial 3: 工具 Using 智能体](../3_tool_using_agent/README.md)** - 添加自定义 工具 和 functions
- **[Tutorial 4: Runner Execution Methods](../4_running_agents/README.md)** - 掌握不同 execution patterns
- **[Tutorial 5: Context Management](../5_context_management/README.md)** - 管理交互之间的 state

## 💡 专业建议

- **先设计 Schemas**：实现前先规划数据结构
- **使用描述清晰的 Fields**：清晰的 field descriptions 会提升 智能体 准确性
- **验证 Constraints**：使用 Pydantic validators 处理业务规则
- **处理 Optionals**：为缺失或不确定数据做好规划
- **测试 Edge Cases**：尝试不完整或模糊的输入

## 🚨 故障排查

- **Validation Errors**：检查你的 Pydantic model 是否匹配预期输出
- **Missing Fields**：确保 schema 中包含所有 required fields
- **Type Mismatches**：确认 field types 与返回数据匹配
- **Enum Errors**：确保 enum values 完全匹配（区分大小写）
