# 🎯 教程 1：你的第一个 ADK 智能体

欢迎踏出 Google ADK 之旅的第一步！本教程将介绍如何使用 Google 的 Agent Development Kit 创建一个简单 AI 智能体 的基础概念。

## 🎯 你将学到什么

- **基础 智能体 创建**：如何创建你的第一个 ADK 智能体
- **ADK 工作流**：理解 智能体 生命周期
- **简单文本处理**：基础输入/输出处理
- **智能体 配置**：关键参数和设置

## 🧠 核心概念：什么是 ADK 智能体？

ADK 智能体 是一个**可编程的 AI assistant**，它可以：
- 处理用户输入（文本、图像等）
- 使用 AI 模型（如 Gemini）理解并响应
- 根据你的指令执行特定任务
- 返回结构化或非结构化响应

你可以把它理解为创建一个使用 AI 处理复杂任务的**智能函数**。

## 🔧 关键组件

### 1. **Llm智能体 Class**
在 ADK 中创建 AI 智能体 的主要构建块：
```python
from google.adk.agents import LlmAgent
```

### 2. **必要参数**
- `name`：智能体 的唯一标识符
- `model`：要使用的 AI 模型（例如 "gemini-3-flash-preview"）
- `description`：智能体 的用途
- `instruction`：智能体 应该如何行动

### 3. **基础工作流**
1. **输入**：用户发送一条消息
2. **处理**：智能体 使用 AI 模型理解并响应
3. **输出**：智能体 返回响应

## 🚀 教程概览

在本教程中，我们将创建一个 **Creative Writing 智能体**，它可以：
- 帮助用户发展故事创意和角色
- 提供写作提示和灵感
- 协助设计情节结构和节奏
- 演示基础 ADK 功能

## 📁 项目结构

```
1_starter_agent/
├── README.md              # This file - concept explanation
├── requirements.txt       # Dependencies
└── creative_writing_agent/ # Agent implementation
    ├── __init__.py       # Makes it a Python package
    └── agent.py          # Main agent code
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何创建基础 ADK 智能体
- ✅ 关键 智能体 参数及其用途
- ✅ 如何运行并测试你的 智能体
- ✅ 基础 ADK 工作流和生命周期

## 🚀 开始使用

1. **设置环境**：
   ```bash
   # Make sure you have your Google AI API key
   # Get your API key from: https://aistudio.google.com/
   ```

2. **安装依赖**：
   ```bash
   # Install required packages
   pip install -r requirements.txt
   ```

3. **运行 creative writing 智能体**：
   ```bash
   # Start the ADK web interface
   adk web

   # In the web interface, select: creative_writing_agent
   ```

4. **测试你的 智能体**：
   - 尝试请求故事创意："I want to write a story about a magical forest"
   - 获取角色帮助："Help me create a protagonist for my sci-fi story"
   - 请求写作提示："Give me a creative writing prompt"
   - 询问情节建议："How can I structure my story's climax?"

## 🔗 下一步

完成本教程后，你将可以继续学习：
- **[Tutorial 2: Model agnostic 智能体](../2_model_agnostic_agent/README.md)** - 创建可与不同 AI 模型配合使用的 智能体
- **[Tutorial 3: Structured Output 智能体](../3_structured_output_agent/README.md)** - 学习创建类型安全的结构化响应
- **[Tutorial 4: 工具 Using 智能体](../4_tool_using_agent/README.md)** - 为你的 智能体 添加自定义工具和函数

## 💡 专业提示

- **从简单开始**：先实现基础功能，再逐步增加复杂度
- **经常测试**：使用 ADK web interface 测试你的 智能体
- **重视指令**：清晰的指令会带来更好的 智能体 行为
- **多做实验**：尝试不同模型和参数，观察差异
