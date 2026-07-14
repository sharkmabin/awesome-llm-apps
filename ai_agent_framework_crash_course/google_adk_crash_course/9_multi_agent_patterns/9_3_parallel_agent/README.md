# ⚡ 教程 9.3：并行智能体 - 市场快照团队

## 🎯 你将学到什么

- **并行智能体组合**：如何并发编排多个专业智能体
- **共享状态**：并行子智能体如何安全地写入同一个 `会话.state`
- **分支上下文**：使用调用分支获得清晰、隔离的工具/记忆上下文
- **Streamlit 界面**：用于运行并可视化并行结果的简单 UI

## 🧠 核心概念：使用共享状态的 ParallelAgent

根据 ADK 文档，**ParallelAgent** 会并发执行它的子智能体。每个子智能体都在自己的调用分支上运行，但共享同一个 `会话.state`。

```
Topic → ParallelAgent → 3 Sub-agents (Concurrent Execution)
             ↓
   [Market Trends] + [Competitors] + [Funding News]
             ↓
            Snapshot in state
```

每个子智能体都会把结果写入共享状态中的不同键，以避免覆盖：`market_trends`、`competitors`、`funding_news`。

## 📁 项目结构

```
9_3_parallel agent/
├── agent.py              # Parallel workflow (3 research agents + ParallelAgent)
├── app.py                # Streamlit UI to run and view snapshot
├── requirements.txt      # Python dependencies
├── README.md             # This documentation
└── .env.example          # Example environment variables
```

## 🚀 开始使用

### 1. 安装依赖
```bash
cd "9_3_parallel agent"
pip install -r requirements.txt
```

### 2. 设置环境
创建包含你的 Google API key 的 `.env` 文件：
```bash
echo "GOOGLE_API_KEY=your_ai_studio_key_here" > .env
```

> 从 Google AI Studio 获取你的 key。

### 3. 运行 Streamlit 应用
```bash
streamlit run app.py
```

## 🧪 工作方式

- `ParallelAgent` 会并发执行 `market_trends_agent`、`competitor_intel_agent` 和 `funding_news_agent`。
- 每个子智能体使用 Web search，并写入 `会话.state` 中唯一的 `output_key`。
- UI 读取 `会话.state`，并显示三列快照。

## 🔧 演示的 ADK 概念

- Parallel智能体 模式和事件交错
- 使用每个子智能体不同键的共享 `会话.state`
- 用于上下文隔离的调用分支
- 用于执行的 Runner + 会话 services

## 📚 关键要点

- 并行扇出非常适合独立的数据收集
- 保持输出键不同，避免在共享状态中互相覆盖
- 如果需要单份报告，可以结合下游 synthesizer 智能体
