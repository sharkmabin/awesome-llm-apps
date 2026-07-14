# 智能体 as 工具

演示高级 orchestration patterns：一个 智能体 将其他 智能体 作为 工具 使用。

## 🎯 本示例演示内容

- **Agent.as_tool()**：将 智能体 转换为 工具 以进行 orchestration
- **Custom 智能体 工具**：将 `@function_tool` 与 `Runner.run()` 搭配使用
- **Multi-智能体 Workflows**：协调多个专用 智能体
- **Custom Configuration**：每个 智能体 的设置，例如 max_turns 和 run_config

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

3. **运行基础 orchestration**：
   ```python
   from agents import Runner
   from agent import root_agent

   result = Runner.run_sync(root_agent, "Say 'Hello, how are you?' in Spanish.")
   print(result.final_output)
   ```

4. **尝试高级 orchestration**：
   ```python
   from advanced_agent import advanced_orchestrator

   result = Runner.run_sync(advanced_orchestrator, "Research the benefits of AI in healthcare.")
   print(result.final_output)
   ```

## 💡 关键概念

### Basic 智能体 工具 (`agent.py`)
- **Agent.as_tool()**：简单的 智能体-to-工具 转换
- **Translation Orchestration**：协调多个语言 智能体
- **工具 Naming**：自定义 工具 names 和 descriptions

### Advanced 智能体 工具 (`advanced_agent.py`)
- **@function_tool with Runner.run()**：自定义 智能体 工具 implementations
- **Custom Configuration**：每次运行的设置（max_turns、temperature）
- **Research-Writing Pipeline**：复杂 multi-stage 工作流s

## 🧪 可用 Patterns

### Basic Orchestration
- Spanish translation 智能体
- French translation 智能体
- Orchestrator 协调语言任务

### Advanced Orchestration
- 用于信息收集的 Research 智能体
- 用于内容创作的 Writing 智能体
- 带 Runner configuration 的 custom 工具 functions

## 🔗 下一步

- [Function 工具](../3_1_function_tools/README.md) - 自定义 function 工具
- [Built-in 工具](../3_2_builtin_tools/README.md) - SDK 提供的 工具
- [Tutorial 4: Running 智能体](../../4_running_agents/README.md) - 高级 execution patterns
