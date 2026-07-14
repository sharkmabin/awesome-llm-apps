# 🎫 使用结构化输出的客户支持工单 智能体

本教程演示如何使用 Google 的 ADK (Agent Development Kit) 框架实现一个结构化客户支持工单系统。该示例展示如何使用 Pydantic schemas 和 Gemini 3 Flash 模型创建带有优先级、分类和解决时间估算的类型安全结构化支持工单。

## 教程特色

- 🎫 **结构化支持工单**：
  - 学习如何创建完整的支持工单 schema
  - 理解优先级级别和分类方式
  - 了解如何估算解决时间

- 🔧 **高级 Schema 设计**：
  - 使用 enums 和可选字段的复杂 Pydantic models
  - 合理的字段校验和描述
  - 类型安全的结构化响应

- 🎯 **真实场景应用**：
  - 实用的客户支持用例
  - 展示如何处理不同类型的支持请求
  - 演示业务流程中的结构化输出

- 📊 **优先级管理**：
  - 四级优先级系统（Low、Medium、High、Critical）
  - 根据问题描述自动分配优先级
  - 面向不同部门的分类路由

## 🚀 开始使用

1. **设置环境**：
   ```bash
   cd 3_1_customer_support_ticket_agent

   # Copy the environment template
   cp env.example .env

   # Edit .env and add your Google AI API key
   # Get your API key from: https://aistudio.google.com/
   ```

2. **安装依赖**：
   ```bash
   # Navigate back to the directory
   cd ..

   # Install required packages
   pip install -r requirements.txt
   ```

3. **运行 智能体**
   ```bash
   # Start the ADK web interface
   adk web
   ```
   然后：
   1. 在浏览器中打开 web interface
   2. 选择 "support_ticket_creator" 智能体
   3. 输入你的支持请求（例如 "I can't log into my account and I have an important meeting in 2 hours"）
   4. 响应将是包含所有工单详情的结构化 JSON

## 教程概览

本教程演示 Google ADK 中的高级结构化输出实现：

1. **复杂 Schema 设计**：学习如何创建更复杂的 Pydantic models
2. **Enum 用法**：理解如何使用 enums 约束取值
3. **可选字段**：了解如何使用合适的默认值处理可选数据
4. **业务逻辑**：学习如何实现真实业务流程

## 代码结构

- `customer_support_agent/agent.py`：包含主要 智能体 定义和 SupportTicket schema
- `customer_support_agent/__init__.py`：用于便捷导入的模块初始化

## 支持工单 Schema

智能体 会创建包含以下字段的结构化工单：

- **title**：问题的简明摘要
- **description**：详细的问题描述
- **priority**：优先级（low、medium、high、critical）
- **category**：部门（Technical、Billing、Account、Product）
- **steps_to_reproduce**：技术问题的可选复现步骤列表
- **estimated_resolution_time**：预计解决时间

## 示例用法

**输入**："My payment failed and I'm getting charged twice for the same service"

**输出**：
```json
{
  "title": "Duplicate payment charge issue",
  "description": "Customer reports payment failure followed by duplicate charges for the same service",
  "priority": "high",
  "category": "Billing",
  "steps_to_reproduce": null,
  "estimated_resolution_time": "4-6 hours"
}
```

## 依赖

- `google-adk`：Google's Agent Development Kit
- `pydantic`：数据校验和设置管理

## 结构化输出如何工作

本教程展示 Google ADK 如何处理复杂结构化输出：

1. **输入处理**：接收自然语言支持请求
2. **上下文分析**：分析问题严重程度和类型
3. **结构化生成**：创建包含所有必填字段的完整工单
4. **校验**：确保输出符合定义的 schema 和业务规则

这种方法展示了如何在 Google ADK 应用中创建可靠、可用于业务的结构化响应。
