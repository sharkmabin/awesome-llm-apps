# 🎼 教程 9：多智能体编排

掌握复杂的多智能体工作流。本教程会教你如何使用并行执行、将智能体作为工具的模式，以及高级编排技术来协调多个智能体，从而构建复杂的 AI 系统。

## 🎯 你将学到什么

- **并行执行**：使用 `asyncio.gather()` 同时运行多个智能体
- **将智能体作为工具**：把智能体作为函数工具用于复杂编排
- **工作流协调**：顺序和并行的智能体处理模式
- **结果综合**：智能地合并多个智能体的输出

## 🧠 核心概念：什么是多智能体编排？

多智能体编排支持**协同 AI 工作流**，让多个专门智能体共同解决复杂问题。可以把编排理解为**指挥家指挥乐团**：

- 不同智能体拥有专门角色和专业能力
- 智能体可根据工作流需求并行或顺序工作
- 多个智能体的结果会被智能综合
- 复杂任务被拆解到多种 AI 能力中完成

```
┌─────────────────────────────────────────────────────────────-┐
│                MULTI-AGENT ORCHESTRATION                     │
├─────────────────────────────────────────────────────────────-┤
│                                                              │
│  COMPLEX TASK                                                │
│       │                                                      │
│       ▼                                                      │
│  ┌─────────────┐    1. TASK DECOMPOSITION                    │
│  │ORCHESTRATOR │                                             │
│  │   AGENT     │    2. AGENT COORDINATION                    │
│  └─────────────┘                                             │
│       │                                                      │
│       ▼                                                      │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │              PARALLEL EXECUTION                         │ │
│  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐   │ │ |
│  │  │RESEARCH │  │WRITING  │  │ANALYSIS │  │REVIEW   │   │ │ |
│  │  │ AGENT   │  │ AGENT   │  │ AGENT   │  │ AGENT   │   │ │ |
│  │  └─────────┘  └─────────┘  └─────────┘  └─────────┘   │ │ |
│  └─────────────────────────────────────────────────────────┘ │
│       │              │              │              │         │
│       ▼              ▼              ▼              ▼         │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │              RESULT SYNTHESIS                           │ │
│  │        • Combine outputs intelligently                  │ │
│  │        • Quality assessment and selection               │ │
│  │        • Final coordinated response                     │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────-┘
```

## 🚀 教程概览

本教程演示**三种关键编排模式**：

### **1. 并行智能体执行** (`parallel_execution.py`)
- 使用 `asyncio.gather()` 同时运行多个智能体
- 质量评估和最佳结果选择
- 使用多次尝试的翻译示例

### **2. 将智能体作为工具编排** (`agents_as_tools.py`)
- 将专门智能体作为函数工具使用
- 使用研究和写作智能体的内容创作工作流
- 自定义智能体工具配置和协调

### **3. 复杂工作流编排** (`complex_orchestration.py`)
- 结合并行与顺序执行的多阶段工作流
- 包含研究、写作、审查和优化的内容流水线
- 高级结果综合和质量控制

## 📁 项目结构

```
9_multi_agent_orchestration/
├── README.md                    # This file - concept explanation
├── requirements.txt             # Dependencies
├── parallel_execution.py        # Parallel agent patterns (45 lines)
├── agents_as_tools.py           # Agents as tools orchestration (55 lines)
├── complex_orchestration.py     # Advanced workflow patterns (70 lines)
├── app.py                      # Streamlit orchestration demo (optional)
└── env.example                 # Environment variables template
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何并行运行多个智能体以提升性能
- ✅ 如何将智能体作为函数工具进行复杂编排
- ✅ 如何结合顺序和并行执行模式
- ✅ 如何智能综合多个智能体的结果
- ✅ 针对不同用例何时使用不同编排模式

## 🚀 开始使用

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置环境变量**：
   ```bash
   cp env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **测试并行执行**：
   ```bash
   python parallel_execution.py
   ```

4. **尝试将智能体作为工具**：
   ```bash
   python agents_as_tools.py
   ```

5. **探索复杂工作流**：
   ```bash
   python complex_orchestration.py
   ```

## 🧪 示例用例

### 并行执行
- 多次翻译尝试并选择质量最佳结果
- 生成内容并提供多样性和选择
- 同时从多个视角开展研究

### 将智能体作为工具
- 内容创作：研究 → 写作 → 编辑流水线
- 分析工作流：数据处理 → 洞察 → 建议
- 客户服务：分诊 → 专家 → 质量保障

### 复杂编排
- 带反馈循环的多阶段内容生产
- 带验证的研发工作流
- 带多轮审查阶段的教育内容创作

## 🔧 关键编排模式

### 1. **带质量选择的并行执行**
```python
import asyncio
from agents import Agent, Runner, trace

# Run multiple agents in parallel
with trace("Parallel translation"):
    results = await asyncio.gather(
        Runner.run(translator_agent, message),
        Runner.run(translator_agent, message),
        Runner.run(translator_agent, message)
    )

    # Select best result
    best = await Runner.run(selector_agent, combined_results)
```

### 2. **将智能体作为函数工具**
```python
from agents import Agent, function_tool

@function_tool
async def research_tool(topic: str) -> str:
    result = await Runner.run(research_agent, f"Research: {topic}")
    return str(result.final_output)

orchestrator = Agent(
    name="Content Orchestrator",
    tools=[research_tool, writing_tool]
)
```

### 3. **顺序 + 并行混合**
```python
# Sequential stages with parallel execution within stages
with trace("Content Creation Pipeline"):
    # Stage 1: Parallel research
    research_results = await asyncio.gather(
        research_agent_1.run(topic),
        research_agent_2.run(topic)
    )

    # Stage 2: Sequential writing
    content = await writing_agent.run(combined_research)

    # Stage 3: Parallel review
    reviews = await asyncio.gather(
        quality_agent.run(content),
        style_agent.run(content)
    )
```

## 💡 编排设计最佳实践

1. **任务拆解**：将复杂任务拆成适合智能体处理的小块
2. **并行优化**：当智能体相互独立时使用并行执行
3. **质量控制**：加入审查和选择机制
4. **错误处理**：规划智能体失败场景并提供回退
5. **结果综合**：设计多个输出的智能合并方式

## 🚨 重要说明

- **追踪集成**：使用 `trace()` 对多智能体工作流分组
- **资源管理**：并行执行时考虑 API 速率限制
- **质量 vs 速度**：在并行化和结果质量之间取得平衡
- **错误传播**：在复杂工作流中优雅处理失败

## 🔗 后续步骤

完成本教程后，你可以继续学习：
- **[教程 10：Tracing & Observability](../10_tracing_observability/README.md)** - 监控复杂工作流
- **[教程 11：Production Patterns](../11_voice/README.md)** - 真实部署策略

## 🚨 故障排查

- **性能问题**：检查是否存在不必要的顺序执行
- **质量问题**：改进结果综合和选择逻辑
- **速率限制**：为并行调用实现退避和重试
- **内存使用**：监控大量并行智能体的资源消耗

## 💡 实用技巧

- **从简单开始**：先使用基础并行执行，再逐步增加复杂度
- **衡量性能**：比较并行与顺序执行时间
- **质量指标**：制定从多个智能体结果中选择最佳结果的标准
- **工作流可视化**：使用 tracing 理解复杂执行流程
- **智能体专门化**：设计职责清晰、聚焦的智能体
