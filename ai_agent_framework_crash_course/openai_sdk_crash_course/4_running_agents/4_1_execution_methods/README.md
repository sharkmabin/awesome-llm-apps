# 执行方法

演示 OpenAI Agents SDK 中可用的三种执行方法：同步、异步和流式。

## 🎯 本示例演示内容

- **Runner.run()**：用于非阻塞操作的异步执行
- **Runner.run_sync()**：用于简单阻塞调用的同步执行
- **Runner.run_streamed()**：用于实时响应的流式执行
- **性能对比**：何时使用每种方法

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

3. **运行智能体**：
   ```python
   from agents import Runner
   from agent import root_agent

   # Test sync execution
   result = root_agent.sync_execution_example()
   print(result)
   ```

## 💡 关键概念

- **同步执行**：阻塞直到完成，使用简单
- **异步执行**：非阻塞，支持并发
- **流式执行**：实时处理响应
- **用例选择**：根据应用需求选择

## 🔗 后续步骤

- [Conversation Management](../4_2_conversation_management/README.md) - 对话线程与会话
- [Run Configuration](../4_3_run_configuration/) - 高级设置
