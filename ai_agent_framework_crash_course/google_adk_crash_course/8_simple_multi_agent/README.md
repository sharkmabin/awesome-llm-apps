# 🎯 教程 8：简单多智能体研究员（可通过 ADK 运行）

## 🎯 你将学到什么
- 使用协调智能体和专业子智能体进行**多智能体编排**
- 智能体基于彼此输出逐步推进的**顺序工作流**
- 用于实时研究能力的 **Web search 集成**
- 使用 **ADK Web** 交互式测试多智能体系统

## 🧠 核心概念：多智能体研究流水线
协调器 `LlmAgent` 在顺序工作流中编排三个专业智能体：Research → Summarize → Critique。每个智能体都为构建全面的研究报告贡献一部分结果。

```
User Query → Coordinator Agent
                │
                ├──▶ Research Agent (web search + analysis)
                │           │
                │           └──▶ Research Findings
                │
                ├──▶ Summarizer Agent (synthesis)
                │           │
                │           └──▶ Key Insights
                │
                └──▶ Critic Agent (quality analysis)
                            │
                            └──▶ Final Report with Recommendations
```

## 📁 项目结构
```
8_simple_multi_agent/
├── README.md                    # This file
├── requirements.txt             # Dependencies
├── multi_agent_researcher/      # Main implementation
│   ├── agent.py                # Multi-agent system (exports root_agent)
└── .env                        # Environment variables (create this)
```

## 🚀 开始使用

### 1. 安装依赖
进入 `8_simple_multi_agent` 文件夹并安装所需库：
```bash
cd 8_simple_multi_agent
pip install -r requirements.txt
```

### 2. 设置环境
在 `8_simple_multi_agent` 文件夹中创建 `.env` 文件：
```bash
# Create .env file
echo "GOOGLE_API_KEY=your_ai_studio_key_here" > .env
```

**重要说明**：将 `your_ai_studio_key_here` 替换为你从 [https://aistudio.google.com/](https://aistudio.google.com/) 获取的实际 Google AI Studio API key。

### 3. 使用 ADK Web 运行（推荐）
在 `8_simple_multi_agent` 文件夹中执行：
```bash
adk web
```

**ADK Web 设置：**
- 打开终端中打印的本地 URL
- 在导入区域中使用此路径：
  ```
  ai_agent_framework_crash_course.google_adk_crash_course.8_simple_multi_agent.multi_agent_researcher
  ```
- 选择 `root_agent` 对象
- 开始与你的多智能体研究员聊天！

## 🧪 可尝试的示例提示词

### **综合研究查询：**
```
Research the future of renewable energy integration in smart cities, including current technologies, implementation challenges, economic feasibility, and policy requirements. Provide a critique and suggestions.
```

### **其他测试查询：**
```
"Research the current state of AI regulation in the European Union and its impact on business innovation"
```

```
"Investigate the latest developments in CRISPR gene editing technology and its potential applications in medicine"
```

```
"Research the effectiveness of personalized learning platforms in K-12 education, including current implementations and learning outcomes"
```

## 🔍 工作方式

### **Research 智能体：**
- 使用 Google Search 进行全面的 Web research
- 收集当前信息、趋势和发展动态
- 提供带有来源和提纲的结构化发现

### **Summarizer 智能体：**
- 将研究内容综合为清晰、可执行的洞察
- 创建执行摘要和关键要点列表
- 识别关键模式和结论

### **Critic 智能体：**
- 执行质量分析并识别缺口
- 提供风险评估和机会分析
- 给出可执行建议和后续步骤

### **Coordinator：**
- 编排整个研究工作流
- 确保正确顺序：Research → Summarize → Critique
- 将所有输出整合为连贯的最终报告

## 📝 获得最佳结果的提示
- 在研究查询中**保持具体**，以便更好地协调智能体
- **等待完整工作流完成**，以获得全面结果
- 系统会自动遵循研究流水线进行深入分析
- 每个智能体都会基于前一个智能体的工作继续推进，以获得更好的洞察

## 🔗 下一步
掌握本教程后，可以继续探索：
- **教程 9**：工作流智能体（顺序、并行、分支）
- **高级模式**：自定义工具和智能体通信
- **集成**：连接外部数据源和 API

## 🚨 故障排查
- **API Key 问题**：确保 `.env` 文件位于正确位置，并包含有效的 `GOOGLE_API_KEY`
- **导入错误**：确保使用上方显示的精确导入路径
- **找不到智能体**：验证模块中已正确导出 `root_agent`
