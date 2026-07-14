# Personal Assistant 智能体

一个基础 personal assistant 智能体，用于演示使用 OpenAI Agents SDK 创建 智能体 的基本概念。

## 🎯 本示例演示内容

- **Basic 智能体 Definition**：使用 name 和 instructions 创建简单 智能体
- **Model Configuration**：使用默认 GPT-4o model
- **Simple Instructions**：基础对话能力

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

2. **运行 智能体**：
   ```python
   from agents import Runner
   from agent import root_agent

   result = Runner.run_sync(root_agent, "Hello, introduce yourself!")
   print(result.final_output)
   ```

## 💡 关键概念

- **智能体 Definition**：带基础参数的 `Agent()` class
- **Instructions**：用于引导 智能体 behavior 的自然语言 instructions
- **Model Selection**：默认 model 用法（gpt-4o）

## 🔗 下一步

这个 智能体 演示最基础的内容。更多高级特性请参阅：
- [Execution Demo 智能体](../README.md) - 不同 execution methods
- [Tutorial 2: Structured Output](../../2_structured_output_agent/README.md) - Pydantic schema outputs
- [Tutorial 3: 工具 Using 智能体](../../3_tool_using_agent/README.md) - 添加 工具 和 functions
