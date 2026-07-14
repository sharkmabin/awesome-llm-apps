# 📧 使用结构化输出的邮件生成 智能体

本教程演示如何使用 Google 的 ADK (Agent Development Kit) 框架实现结构化输出。该示例使用邮件生成 智能体 展示如何通过 Pydantic schemas 和 Gemini 3 Flash 模型创建类型安全的结构化响应。

## 教程特色

- 📝 **结构化输出实现**：
  - 学习如何使用 Pydantic schemas 生成类型安全输出
  - 理解如何定义结构化响应格式
  - 了解 Google ADK 如何处理结构化响应

- 🎯 **邮件生成器示例**：
  - 使用邮件生成作为实际用例
  - 展示如何创建结构合理的专业邮件内容
  - 演示结构化输出的真实应用

- 🔧 **Google ADK 最佳实践**：
  - 使用清晰指令进行简单 智能体 定义
  - 正确使用输出 schema 以获得可靠结果
  - 用最小代码库演示核心概念

## 🚀 开始使用

1. **设置环境**：
   ```bash
   cd 3_2_email_agent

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
   2. 选择 "email_generator_agent"
   3. 输入你的邮件请求（例如 "Write a professional email to schedule a meeting with a client"）
   4. 响应将是包含 subject 和 body 字段的结构化 JSON

## 教程概览

本教程演示 Google ADK 中的结构化输出实现：

1. **智能体 定义**：学习如何使用 Gemini 3 Flash 创建 `LlmAgent`
2. **输出 Schema**：理解如何使用 Pydantic models 生成结构化响应
3. **指令**：了解如何为结构化输出编写清晰的 prompt
4. **结构化响应**：学习如何处理符合定义 schema 的 JSON 响应

## 代码结构

- `agent.py`：包含主要 智能体 定义和 Pydantic schema
- `__init__.py`：用于便捷导入的模块初始化

## 依赖

- `google-adk`：Google's Agent Development Kit
- `pydantic`：数据校验和设置管理

## 结构化输出如何工作

本教程展示 Google ADK 如何处理结构化输出：

1. **输入处理**：接收自然语言请求并通过 智能体 处理
2. **内容生成**：使用 Gemini 3 Flash 根据指令生成内容
3. **输出结构化**：根据 Pydantic schema 自动格式化响应
4. **响应校验**：确保输出符合定义的结构和类型

这种方法展示了如何在 Google ADK 应用中创建可靠、类型安全的响应。
