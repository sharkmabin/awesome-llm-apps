# 将智能体作为工具

演示高级编排模式：由编排智能体把专门智能体作为函数工具来使用。

## 🎯 本示例演示内容

- **@function_tool 与智能体**：将智能体转换为可复用工具
- **内容创作流水线**：研究 → 写作 → 编辑工作流
- **自定义配置**：每个智能体的设置和参数
- **智能编排**：由 LLM 驱动的工作流协调

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp ../env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行智能体**：
   ```python
   import asyncio
   from agent import main

   # 测试 agent orchestration 模式
   asyncio.run(main())
   ```

## 💡 关键概念

- **智能体工具创建**：将 `@function_tool` 与 `Runner.run()` 配合使用
- **工作流编排**：协调多个专门智能体
- **自定义配置**：每个工具的设置（max_turns、temperature）
- **智能协调**：LLM 决定何时以及如何使用工具

## 🧪 可用工具

### 研究工具
```python
@function_tool
async def research_tool(topic: str) -> str:
    result = await Runner.run(
        research_agent,
        input=f"Research this topic thoroughly: {topic}",
        max_turns=3
    )
    return str(result.final_output)
```

### 写作工具
```python
@function_tool
async def writing_tool(content: str, style: str = "professional") -> str:
    prompt = f"Write engaging {style} content based on this research: {content}"
    result = await Runner.run(writing_agent, input=prompt, max_turns=2)
    return str(result.final_output)
```

### 编辑工具
```python
@function_tool
async def editing_tool(content: str) -> str:
    result = await Runner.run(
        editing_agent,
        input=f"Edit and improve this content: {content}"
    )
    return str(result.final_output)
```

## 💻 编排模式

### 基础内容工作流
1. **研究**：收集全面信息
2. **写作**：创建结构良好的内容
3. **编辑**：润色并改进最终输出

### 高级编排
- **条件逻辑**：根据需求调整工作流
- **风格选择**：选择合适的写作方法
- **质量控制**：多阶段审查和改进

### 手动与自动对比
- **直接智能体调用**：手动编排
- **基于工具**：由 LLM 自动协调
- **性能**：比较执行模式

## 🔗 后续步骤

- [Parallel Execution](../9_1_parallel_execution/README.md) - 并发智能体模式
- [教程 10：Tracing & Observability](../../10_tracing_observability/README.md) - 监控工作流
