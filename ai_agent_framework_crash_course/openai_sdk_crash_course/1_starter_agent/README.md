# 🎯 Tutorial 1：你的第一个 OpenAI 智能体

欢迎迈出 OpenAI Agents SDK 学习之旅的第一步！本教程会介绍使用 OpenAI Agents SDK 创建简单 AI 智能体 的基础概念。

## 🎯 你将学到什么

- **Basic 智能体 Creation**：如何创建你的第一个 OpenAI 智能体
- **OpenAI SDK Workflow**：理解 智能体 lifecycle
- **Simple Text Processing**：基础输入/输出处理
- **智能体 Configuration**：关键参数与设置

## 🧠 核心概念：什么是 OpenAI 智能体？

OpenAI 智能体 是一个**可编程 AI assistant**，它可以：
- 处理用户输入（文本、语音等）
- 使用 AI models（如 GPT-4o）进行理解并响应
- 根据你的 instructions 执行特定任务
- 返回结构化或非结构化响应

可以把它理解为创建一个使用 AI 处理复杂任务的**智能函数**。

## 🔧 关键组件

### 1. **智能体 Class**
在 OpenAI SDK 中创建 AI 智能体 的主要构建块：
```python
from agents import Agent
```

### 2. **关键参数**
- `name`：你的 智能体 的唯一标识符
- `instructions`：你的 智能体 应该如何表现
- `model`：要使用的 AI model（默认是 "gpt-4o"）

### 3. **基础工作流**
1. **Input**：用户发送消息
2. **Processing**：智能体 使用 AI model 理解并响应
3. **Output**：智能体 返回响应

## 🚀 教程概览

本教程包含**两个聚焦的 智能体 示例**：

### **1. Personal Assistant 智能体** (`personal_assistant_agent/`)
- 基础 智能体 创建与配置
- 简单 instructions 和角色定义
- 核心 智能体 class 用法

### **2. Execution Demo 智能体** (`execution_demo_agent/`)
- 演示不同的 execution methods
- 同步、异步和流式 patterns
- Runner class 使用示例

## 📁 项目结构

```
1_starter_agent/
├── README.md                    # This file - concept explanation
├── requirements.txt             # Dependencies
├── personal_assistant_agent/    # Basic agent creation
│   ├── __init__.py
│   └── agent.py                # Simple agent definition (20 lines)
├── execution_demo_agent/        # Execution methods demonstration
│   ├── __init__.py
│   └── agent.py                # Sync, async, streaming examples
├── app.py                      # Streamlit web interface (optional)
└── env.example                 # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何创建基础 OpenAI 智能体
- ✅ 关键 智能体 参数及其用途
- ✅ 如何同步和异步运行 智能体
- ✅ 基础 OpenAI SDK 工作流 和 lifecycle
- ✅ 如何使用 streaming responses

## 🚀 开始使用

1. **设置你的环境**：
   ```bash
   # Make sure you have your OpenAI API key
   # Get your API key from: https://platform.openai.com/api-keys
   ```

2. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

3. **安装依赖项**：
   ```bash
   # Install required packages
   pip install -r requirements.txt
   ```

4. **设置环境变量**：
   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=sk-your_openai_key_here
   # OPENAI_BASE_URL=https://rehdasu.cn/v1
   ```

4. **测试 智能体**：
   ```bash
   # Run the agent directly
   python agent.py

   # Or run the Streamlit web interface
   streamlit run app.py
   ```

6. **尝试不同的 execution methods**：
   - 测试同步执行："What's the weather like today?"
   - 测试异步执行："Tell me a story about AI"
   - 测试 streaming responses："Explain machine learning in detail"

## 🧪 可尝试的示例 Prompts

- **General Questions**："What's the capital of France?"
- **Creative Tasks**："Write a short poem about technology"
- **Problem Solving**："How can I improve my productivity?"
- **Explanations**："Explain quantum computing in simple terms"

## 🔗 下一步

完成本教程后，你就可以继续：
- **[Tutorial 2: Structured Output 智能体](../2_structured_output_agent/README.md)** - 学习创建类型安全的结构化响应
- **[Tutorial 3: 工具 Using 智能体](../3_tool_using_agent/README.md)** - 为你的 智能体 添加自定义 工具 和 functions
- **[Tutorial 4: Runner Execution Methods](../4_running_agents/README.md)** - 掌握不同的 execution patterns

## 💡 专业建议

- **从简单开始**：先实现基础功能，再逐步增加复杂度
- **经常测试**：尝试不同 prompts 以理解 智能体 behavior
- **阅读 Instructions**：清晰的 instructions 会带来更好的 智能体 behavior
- **动手实验**：尝试不同 execution methods，观察差异

## 🚨 故障排查

- **API Key Issues**：确保你的 `.env` 文件包含有效的 `OPENAI_API_KEY`
- **Import Errors**：确保已使用 `pip install -r requirements.txt` 安装所有依赖项
- **Rate Limits**：如果触发 rate limits，请稍等片刻再重试
