# Built-in 工具 智能体

演示如何使用 OpenAI Agents SDK 的内置 工具，例如 WebSearch工具 和 CodeInterpreterTool。

## 🎯 本示例演示内容

- **WebSearchTool**：实时网络搜索能力
- **CodeInterpreterTool**：代码执行和数学计算
- **Built-in 工具 Integration**：使用预配置的 SDK 工具
- **工具 Combination**：在一个 智能体 中利用多个 工具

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

   result = Runner.run_sync(root_agent, "What's the latest news about AI and calculate 15% of 200?")
   print(result.final_output)
   ```

## 💡 关键概念

- **WebSearchTool()**：在网络上搜索最新信息
- **CodeInterpreterTool()**：执行 Python code 和计算
- **工具 Instantiation**：使用默认配置创建 工具 instances
- **Multi-工具 智能体**：组合不同 工具 types

## 🧪 可用 工具

### WebSearchTool
- 在互联网上搜索最新信息
- 适用于需要近期数据的事实性问题
- 自动格式化搜索结果，供 智能体 使用

### CodeInterpreterTool
- 在安全环境中执行 Python code
- 非常适合数学计算
- 可以处理数据分析和复杂计算

## 🔗 下一步

- [Function 工具](../3_1_function_tools/README.md) - 自定义 function 工具
- [智能体 as 工具](../3_3_agents_as_tools/README.md) - 高级 orchestration patterns
