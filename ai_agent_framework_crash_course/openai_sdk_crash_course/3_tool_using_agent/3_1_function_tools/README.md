# Function 工具 智能体

演示如何使用 `@function_tool` decorator 创建自定义 function 工具。

## 🎯 本示例演示内容

- **Custom Function 工具**：使用 `@function_tool` decorator 创建 工具
- **工具 Descriptions**：提供清晰 docstrings，便于 LLM 理解
- **Parameter Handling**：Type hints 和 default parameters
- **Error Handling**：优雅管理 工具 failures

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

   result = Runner.run_sync(root_agent, "What time is it in New York?")
   print(result.final_output)
   ```

## 💡 关键概念

- **@function_tool Decorator**：将 Python functions 转换为 智能体 工具
- **工具 Docstrings**：LLM 如何理解何时使用 工具
- **Type Hints**：参数 validation 和 documentation
- **工具 Registration**：将 工具 添加到 智能体 configuration

## 🧪 可用 工具

### `get_current_time(timezone: str = "UTC")`
- 返回指定 timezone 中的当前时间
- 处理 timezone validation 和 error cases

### `greet_user(name: str)`
- 简单问候 工具，用于演示基础 工具 usage
- 展示从 LLM 到 工具 的参数传递

## 🔗 下一步

- [Built-in 工具](../3_2_builtin_tools/README.md) - 使用 WebSearch、CodeInterpreter
- [智能体 as 工具](../3_3_agents_as_tools/README.md) - 高级 智能体 orchestration
