# 并行执行

演示如何使用 `asyncio.gather()` 同时运行多个智能体，通过多样性提升性能和质量。

## 🎯 本示例演示内容

- **并行智能体执行**：同时运行多个智能体
- **质量选择**：从多次尝试中选择最佳结果
- **翻译编排**：多种语言处理方式
- **内容生成多样性**：并行使用不同写作风格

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

   # 测试 parallel execution 模式
   asyncio.run(main())
   ```

## 💡 关键概念

- **asyncio.gather()**：并发运行多个智能体
- **ItemHelpers**：从结果中提取文本输出
- **质量评估**：使用选择器智能体挑选最佳结果
- **Trace 分组**：在单个 trace 中组织并行工作流

## 🧪 可用示例

### 带质量选择的并行翻译
```python
with trace("Parallel translation"):
    res_1, res_2, res_3 = await asyncio.gather(
        Runner.run(spanish_agent, msg),
        Runner.run(spanish_agent, msg),
        Runner.run(spanish_agent, msg),
    )

    best_translation = await Runner.run(
        translation_picker,
        f"Input: {msg}\n\nTranslations:\n{translations}"
    )
```

### 多风格翻译
- **正式西班牙语**：使用 'usted' 形式
- **随意西班牙语**：使用 'tú' 形式
- **地区西班牙语**：墨西哥表达方式

### 内容生成多样性
- **创意写作**：生动画面和叙事
- **信息型写作**：清晰、事实性的内容
- **说服型写作**：有吸引力、行动导向的表达

## 💻 并行模式

### 通过重复提升质量
- 多次运行同一个智能体
- 比较结果一致性
- 选择最高质量输出

### 通过专门化提升质量
- 不同智能体采用不同方法
- 专门的专业领域
- 综合多样化视角

### 性能优化
- 并发执行 vs 顺序执行
- 减少总响应时间
- 更好的资源利用率

## 🔗 后续步骤

- [智能体 as 工具](../9_2_agents_as_tools/README.md) - 智能体编排模式
- [教程 10：Tracing & Observability](../../10_tracing_observability/README.md) - 监控工作流
