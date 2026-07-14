# 🔁 教程 9.2：循环智能体 - 迭代式计划优化器

## 🎯 你将学到什么

- **循环智能体组合**：在循环中按顺序执行子智能体
- **有状态迭代**：在多次迭代之间持久化计数器和标志
- **终止条件**：在达到最大次数或某个子智能体升级时停止
- **Streamlit Web 界面**：用于运行迭代式优化的交互式 UI

## 🧠 核心概念：使用条件的 LoopAgent

根据 ADK 工作流智能体文档，**LoopAgent** 会重复执行一组子智能体，并在迭代之间共享同一个上下文和状态。本教程演示一个 **Iterative Plan Refiner**，它会在多次迭代中改进计划，并在满足条件时停止。

```
Topic → LoopAgent → [Refine Plan] → [Increment Iteration] → [Check Completion]
        ↑                                                        │
        └──────────────────────────── Repeat until stop ─────────┘
```

**终止**：如果达到可选的 `max_iterations`，或任何子智能体在其 `EventActions` 中返回带有 `escalate=True` 的 `Event`，循环就会停止。

**上下文与状态**：每次迭代都会使用同一个 `InvocationContext` 和 `会话.state`，因此 `iteration`、`target_iterations` 和 `accepted` 等值可以持久化，并用于控制循环。

## 📁 项目结构

```
9_2_loop agent/
├── agent.py              # LoopAgent with 3 sub-agents and session-state control
├── app.py                # Streamlit UI to run the loop refinement
└── README.md             # This documentation
```

## 🚀 开始使用

### 1. 安装依赖
```bash
cd "9_2_loop agent"
pip install -r ../9_1_sequential_agent/requirements.txt
```

### 2. 设置环境
创建包含你的 Google API key 的 `.env` 文件（或复用顺序示例中的文件）：
```bash
echo "GOOGLE_API_KEY=your_ai_studio_key_here" > .env
```

### 3. 运行 Streamlit 应用
```bash
streamlit run app.py
```

## 🧪 工作方式

- **plan_refiner (LlmAgent)**：每次迭代生成一份简洁、改进后的计划。
- **increment_iteration (BaseAgent)**：递增 `会话.state['iteration']`。
- **check_completion (BaseAgent)**：如果 `accepted=True` 或 `iteration >= target_iterations`，则升级以停止循环。

`LoopAgent` 会在每次迭代中按顺序执行这些子智能体，持续持久化并更新状态，直到满足停止条件。

### 会话状态键
- **topic**：正在优化的主题。
- **iteration**：当前迭代计数器。
- **target_iterations**：停止前的循环预算。
- **accepted**：设置为 `True` 时，循环会立即停止。

## 🧪 试试看
- 输入一个主题（例如："AI-powered customer support platform launch plan"）。
- 将 `Target iterations` 设置为 3-5。
- 运行并观察最终优化后的计划以及运行元数据。

## 🔧 演示的 ADK 概念
- 使用顺序子智能体的 **Loop智能体 模式**。
- 跨迭代的**会话状态持久化**。
- 使用 `EventActions(escalate=True)` 的**基于升级的终止**。
- **Runner + 会话Service** 执行模式。

## 🔎 故障排查
- 确保已在 `.env` 中设置 `GOOGLE_API_KEY`。
- 从包含 `app.py` 的目录运行。
- 如果你之前运行过应用，同一个会话 id 会被复用；更改主题或目标次数会相应更新状态。

## 📚 关键要点
- **LoopAgent** 支持迭代式优化工作流。
- **共享状态**允许复杂控制信号在迭代之间累积。
- **清晰、模块化的子智能体**可以让循环逻辑保持清楚且易于维护。
