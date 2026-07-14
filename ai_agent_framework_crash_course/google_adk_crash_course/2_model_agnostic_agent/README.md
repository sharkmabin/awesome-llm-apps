# 🎯 教程 2：模型无关 智能体

学习如何使用 OpenRouter 创建可与**不同 AI 模型**配合工作的 智能体。本示例展示 ADK 如何通过独立的 智能体 实现使用 OpenAI 和 Anthropic 模型。

## 🎯 你将学到什么

- **OpenRouter 集成**：用一个 API key 访问多个模型提供商
- **独立 智能体 实现**：并排比较不同模型
- **工具集成**：为你的 智能体 添加简单工具
- **Root 智能体 模式**：正确的 ADK 智能体 命名约定

## 🧠 核心概念：一个 API，多种模型

[OpenRouter](https://openrouter.ai/) 提供统一 API，用于访问多个 AI 模型：
- ✅ **单一 API Key**：用一个 key 访问 OpenAI 和 Anthropic
- ✅ **易于比较**：运行不同 智能体 来比较响应
- ✅ **成本可控**：按使用量付费
- ✅ **无供应商锁定**：可随时切换提供商

## 📁 项目结构

```
2_model_agnostic_agent/
├── README.md                       # This overview
├── requirements.txt                # Shared dependencies
├── 2_1_openai_adk_agent/           # OpenAI GPT-4 agent
│   └── agent.py                    # Agent implementation
└── 2_2_anthropic_adk_agent/        # Anthropic Claude agent
    └── agent.py                    # Agent implementation
```

## 🔧 可用 智能体

### **OpenAI 智能体** (`2_1_openai_adk_agent/`)
- **Model**：通过 OpenRouter 使用 GPT-4
- **智能体 Name**：`root_agent`（ADK 要求）
- **Features**：带 OpenAI 风格的趣闻工具

### **Anthropic 智能体** (`2_2_anthropic_adk_agent/`)
- **Model**：通过 OpenRouter 使用 Claude 4 Sonnet
- **智能体 Name**：`root_agent`（ADK 要求）
- **Features**：带 Claude 风格的趣闻工具

## 🛠️ 设置与使用

### 1. **获取 OpenRouter API Key**
- 访问：[https://openrouter.ai/keys](https://openrouter.ai/keys)
- 注册并获取你的 API key

### 2. **设置环境变量**
在每个 智能体 文件夹中创建 `.env` 文件：

**在 `2_1_openai_adk_agent/.env` 中：**
```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

**在 `2_2_anthropic_adk_agent/.env` 中：**
```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### 3. **安装依赖**
```bash
# From the 2_model_agnostic_agent directory
pip install -r requirements.txt
```

### 4. **测试 OpenAI 智能体**
```bash
adk web
```
然后在 ADK web UI 中选择 2_1_openai_adk_agent
- 尝试提问："Tell me a fun fact!"
- 观察 OpenAI GPT-4 的响应风格

### 5. **测试 Anthropic 智能体**
```bash
adk web
```
然后在 ADK web UI 中选择 2_2_anthropic_adk_agent
- 尝试提问："Tell me a fun fact!"
- 与 GPT-4 的响应风格进行比较

## 💡 关键代码模式

每个 智能体 都遵循相同模式：

```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
import os

# Create model via OpenRouter
model = LiteLlm(
    model="openrouter/openai/gpt-4",  # or claude model
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Create root_agent (required name for ADK)
root_agent = Agent(
    name="agent_name",
    model=model,
    instruction="Your instructions here...",
    tools=[your_tool_function],
)
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何在 ADK 中使用 OpenRouter
- ✅ 如何为不同模型创建独立 智能体
- ✅ 如何比较不同 AI 提供商的响应
- ✅ 如何使用 `root_agent` 正确组织 ADK 智能体

## 🔄 比较模型

1. **运行 OpenAI 智能体** 并提问
2. **用相同问题运行 Anthropic 智能体**
3. **观察差异**，包括响应风格和处理方式
4. **尝试**不同类型的 prompt

## 💰 成本信息

- OpenRouter 按 token 使用量收费
- GPT-4o：价格更高，但能力很强
- Claude 4 Sonnet：成本与性能较为均衡
- 你可以在 OpenRouter dashboard 中设置花费上限
- 可使用免费层进行测试

## 🚨 重要说明

- **Root 智能体**：每个 智能体 都必须命名为 `root_agent`，ADK 才能识别
- **环境变量**：每个文件夹都需要自己的 `.env` 文件
- **API Key**：同一个 OpenRouter key 可用于两个 智能体
- **比较**：分别运行 智能体，以比较模型行为
