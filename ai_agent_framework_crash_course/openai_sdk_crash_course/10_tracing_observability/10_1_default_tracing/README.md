# 默认追踪

演示内置的自动追踪系统，它无需任何设置即可捕获所有智能体工作流事件。

## 🎯 本示例演示内容

- **自动追踪**：内置工作流监控（默认启用）
- **Trace ID**：每次智能体运行的唯一标识符
- **OpenAI Dashboard**：免费的 trace 可视化平台
- **追踪配置**：启用和禁用 trace 捕获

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

   # 测试默认追踪（自动）
   asyncio.run(main())
   ```

## 💡 关键概念

- **无需设置**：追踪开箱即用，会自动工作
- **唯一运行 ID**：每次 `Runner.run()` 都会获得唯一的 trace 标识符
- **自动捕获**：LLM 调用、工具执行和性能指标
- **免费仪表盘**：在 platform.openai.com/traces 查看 trace

## 🧪 自动捕获

### 会自动追踪哪些内容
- **LLM 生成**：输入 prompt、模型响应、token 使用量
- **工具调用**：函数执行、参数、结果
- **移交**：智能体之间的委派
- **性能**：执行时间、延迟指标
- **错误**：异常和失败模式

### Trace 信息
```python
result = await Runner.run(agent, "Hello")
print(f"Trace ID: {result.run_id}")
# Each run gets a unique identifier for dashboard lookup
```

### 独立 Trace
- 每次 `Runner.run()` 调用 = 一个 trace
- 多次运行 = 多个独立 trace
- 独立的工作流跟踪

## 💻 追踪示例

### 基础自动追踪
```python
# Tracing happens automatically - no setup required!
result = await Runner.run(agent, "Explain machine learning")
print(f"View trace: https://platform.openai.com/traces/{result.run_id}")
```

### 追踪配置
```python
# Disable tracing for specific runs
result = await Runner.run(
    agent,
    "Private conversation",
    run_config=RunConfig(tracing_disabled=True)
)
```

### 多个 Trace
```python
# Each run creates a separate trace
result1 = await Runner.run(agent, "Question 1")  # Trace 1
result2 = await Runner.run(agent, "Question 2")  # Trace 2
```

## 🔍 仪表盘功能

### OpenAI Traces Dashboard
- **工作流时间线**：可视化执行流程
- **性能指标**：响应时间、token 使用量
- **错误跟踪**：异常详情和 stack trace
- **内容检查**：查看输入/输出内容

### 免费访问
- 无需额外设置
- 使用 OpenAI API key 即可访问
- trace 实时可用
- 历史 trace 保留

## 🔗 下一步

- [自定义追踪](../10_2_custom_tracing/README.md) - 高级追踪模式
- [教程 11：Production Patterns](../../11_voice/README.md) - 真实世界部署
