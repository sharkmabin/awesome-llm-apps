# 🎯 教程 9.1：顺序智能体 - 业务实施计划生成器

## 🎯 你将学到什么

- **顺序智能体组合**：如何按顺序编排多个专业智能体
- **Agent工具 集成**：将智能体包装为工具以增强能力
- **Web Search 集成**：通过搜索智能体获取实时市场情报
- **业务分析流水线**：从市场研究到实施规划
- **Streamlit Web 界面**：用于业务规划的友好应用

## 🧠 核心概念：具备搜索能力的顺序智能体

根据 [ADK 工作流 智能体 documentation](https://google.github.io/adk-docs/agents/workflow-agents/)，**Sequential 智能体** 会按顺序逐个执行子智能体。本教程演示一个**业务实施计划生成器**，它将 Web search 能力与顺序分析结合起来：

```
Business Topic → SequentialAgent → 4 Sub-agents (Sequential Execution)
                ↓
        [Market Research + Web Search] → [SWOT Analysis] → [Strategy] → [Implementation]
                ↓
        Complete Business Implementation Plan
```

**关键创新**：Market Research 智能体 使用一个专门的 Search 智能体（包装为 智能体Tool），以访问实时 Web search 能力并获取当前市场情报。

## 📁 项目结构

```
9_1_sequential_agent/
├── agent.py              # Business implementation plan generator with search capabilities
├── app.py                # Streamlit web interface for business planning
├── requirements.txt      # Python dependencies
└── README.md            # This documentation
```

## 🚀 开始使用

### 1. 安装依赖
```bash
cd 9_1_sequential_agent
pip install -r requirements.txt
```

### 2. 设置环境
创建包含你的 Google API key 的 `.env` 文件：
```bash
echo "GOOGLE_API_KEY=your_ai_studio_key_here" > .env
```

**重要说明**：从 [Google AI Studio](https://aistudio.google.com/) 获取你的 API key。

### 3. 运行 Streamlit 应用
```bash
streamlit run app.py
```

这会启动 **Business Implementation Plan Generator 智能体** Web 界面！

## 🧪 工作方式

### **业务实施计划生成流水线**

该智能体通过一个复杂的 4 步顺序工作流处理业务机会：

1. **🔍 市场分析** - 使用 Web search 获取当前市场信息并进行竞争研究
2. **📊 SWOT 分析** - 对优势、劣势、机会和威胁进行战略评估
3. **🎯 战略制定** - 制定战略目标和行动计划
4. **📋 实施规划** - 生成详细的执行路线图和资源需求

**关键创新**：Market Analysis 智能体 可以访问一个专门的 Search 智能体（包装为 智能体Tool），并使用 `google_search` 工具执行实时 Web search。这会提供当前市场情报，并将其输入顺序分析流水线。

`SequentialAgent` 确保每一步都基于前一步的输出，生成一份可执行的完整业务实施计划。

**结果**：一份包含市场研究、战略分析和执行路线图的完整业务实施计划。

## 🔧 演示的 ADK 概念

### **1. Sequential智能体 模式**
核心工作流编排器，按顺序执行子智能体，确保每一步都建立在前一步输出之上。

### **2. 智能体工具 集成**
一种高级模式：将一个智能体（Search 智能体）包装为工具，并由另一个智能体（Market Researcher）使用，以增强能力。

### **3. Web Search 能力**
通过集成搜索功能获取实时市场情报，提供当前数据，而不是只依赖训练数据。

### **4. 子智能体专业化**
每个子智能体专注于一个特定的业务分析阶段，从而形成模块化、可维护的系统。

### **5. 会话管理**
在整个分析流水线中保持对话状态，确保上下文能在智能体之间流动。

### **6. Runner 执行**
通过适当的错误处理和响应管理，处理完整的业务实施工作流。

## 🧪 可尝试的示例主题

- 城市地区的**电动汽车充电站**
- **AI 驱动的医疗诊断**与患者护理
- **可持续食品配送**服务和包装
- **远程工作协作**工具和平台
- **可再生能源存储**解决方案

## 📊 预期输出

顺序智能体将提供：
1. **市场研究**：竞争分析和市场趋势
2. **SWOT 分析**：带有可执行洞察的战略评估
3. **战略计划**：清晰目标和实施步骤
4. **实施路线图**：实用的执行指导

## 🎯 学习目标

- ✅ 理解 `SequentialAgent` 如何编排子智能体
- ✅ 学会使用 Runner 和 会话 management 执行顺序智能体
- ✅ 了解子智能体如何基于彼此的输出继续推进
- ✅ 体验可运行、可执行的顺序工作流
- ✅ 理解 智能体工具 集成如何增强能力

## 🚀 下一步

- 尝试不同业务主题，观察顺序工作流的运行效果
- 尝试重新排列子智能体的顺序
- 向流水线添加更多专业智能体
- 探索其他 ADK 工作流 patterns（Parallel、Branching）

## 🔧 故障排查

**常见问题：**
- **API Key 错误**：确保已在 `.env` 中设置 `GOOGLE_API_KEY`
- **导入错误**：确保你位于正确目录
- **Search 工具 错误**：验证你的 API key 具备访问搜索能力的权限

**专业提示：**
- 从简单主题开始，以理解流程
- 使用 Streamlit 应用进行便捷测试和可视化
- 顺序模式非常适合可预测的分步流程
- Web search 集成可以提供实时市场情报

## 📚 关键要点

- **SequentialAgent** 非常适合必须按顺序发生的工作流
- **Agent工具 集成**允许智能体增强彼此的能力
- **Web search 能力**提供当前市场情报
- **子智能体**可以是简单的 `LlmAgent` 实例，也可以是复杂的工具增强型智能体
- **清晰、可读的代码**便于理解和修改
- **Streamlit 界面**为复杂智能体工作流提供友好的访问方式
