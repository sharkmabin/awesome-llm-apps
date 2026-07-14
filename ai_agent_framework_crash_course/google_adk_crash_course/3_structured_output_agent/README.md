# 🎯 教程 3：结构化输出 智能体

欢迎来到结构化输出！本教程将教你创建返回**类型安全、结构化数据**而不是纯文本的 智能体。对于需要可预测数据格式的可靠应用来说，这一点非常关键。

## 🎯 你将学到什么

- **Pydantic Schemas**：使用校验定义数据结构
- **类型安全**：确保你的 智能体 返回预期的数据格式
- **业务逻辑**：可靠地处理结构化数据
- **错误处理**：优雅处理校验错误
- **真实应用**：客户支持和邮件生成

## 🧠 核心概念：结构化输出

结构化输出意味着你的 智能体 返回的是**经过校验的数据对象**，而不是原始文本：
- ✅ **类型安全**：明确知道将收到什么数据格式
- ✅ **校验**：自动检查必填字段和数据类型
- ✅ **可靠性**：不再需要手动解析文本响应
- ✅ **集成**：易于在应用和数据库中使用

### 为什么使用结构化输出？
- **可预测**：始终获得相同的数据结构
- **已校验**：Pydantic 确保数据正确性
- **有类型**：完整 IDE 支持和类型检查
- **可扩展**：易于修改和扩展 schema

## 🚀 教程结构

本教程包含**两个完整示例**：

### 📍 **示例 1：Customer Support Ticket 智能体**
**位置**：`./3_1_customer_support_ticket_agent/`
- 从客户投诉中提取结构化工单信息
- 优先级分类和紧急程度评估
- 联系信息提取
- 部门路由逻辑

### 📍 **示例 2：Email Generation 智能体**
**位置**：`./3_2_email_agent/`
- 生成带元数据的结构化邮件内容
- 主题行优化
- 收件人分类
- 邮件模板格式化

## 📁 项目结构

```
3_structured_output_agent/
├── README.md                           # This tutorial overview
├── 3_1_customer_support_ticket_agent/  # Customer support example
└── 3_2_email_agent/                   # Email generation example
```

每个示例目录都遵循标准结构：
- **Python file**：包含 智能体 实现和 Streamlit app
- **README.md**：设置和使用文档
- **requirements.txt**：依赖列表

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何为结构化输出定义 Pydantic schemas
- ✅ 如何配置 智能体 返回结构化数据
- ✅ 如何优雅处理校验错误
- ✅ 何时使用结构化输出，何时使用纯文本
- ✅ schema 设计最佳实践

## 💡 关键模式

### 基础结构化输出模式
```python
from pydantic import BaseModel
from google.adk.agents import Agent

class TicketInfo(BaseModel):
    title: str
    priority: str
    category: str
    urgency_level: int

agent = Agent(
    name="support_agent",
    model="gemini-3-flash-preview",
    instruction="Extract ticket information...",
    response_format=TicketInfo,  # This ensures structured output!
)
```

### 带校验的高级 Schema
```python
from pydantic import BaseModel, Field, validator
from typing import List, Optional

class EmailData(BaseModel):
    subject: str = Field(..., min_length=5, max_length=100)
    recipients: List[str] = Field(..., min_items=1)
    priority: str = Field(..., regex="^(low|medium|high)$")

    @validator('recipients')
    def validate_emails(cls, v):
        # Custom email validation logic
        return v
```

## 🎯 真实场景应用

结构化输出 智能体 非常适合：
- **客户支持**：从投诉中提取工单信息
- **数据处理**：将非结构化文本转换为数据库记录
- **内容生成**：创建带元数据的结构化内容
- **表单处理**：从文档中提取信息
- **API 集成**：为其他系统提供一致的数据格式

## 💡 专业提示

- **清晰的 Schemas**：使用描述性字段名并添加 docstrings
- **校验**：为你的用例添加合适的 validators
- **可选字段**：对可能缺失的字段使用 `Optional`
- **示例**：在 schema 文档中提供示例数据
- **错误处理**：始终优雅处理校验错误

## 🚨 重要说明

- **需要 Pydantic**：你需要 Pydantic 来定义 schema
- **模型支持**：并非所有模型对结构化输出的支持都同样好
- **校验开销**：复杂 schema 可能会减慢响应速度
- **Schema 演进**：在生产系统中要规划 schema 变更
