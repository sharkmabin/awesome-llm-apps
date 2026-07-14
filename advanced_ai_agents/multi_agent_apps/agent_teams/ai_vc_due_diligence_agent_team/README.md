# 📊 AI VC 尽职调查智能体团队

这是一个用于创业公司投资分析的多智能体 AI 流水线，使用 [Google ADK](https://google.github.io/adk-docs/)、Gemini 3 Pro、Gemini 3 Flash 和 Nano Banana Pro 构建。

**适用于任何创业公司** - 从早期未知公司到融资充足的公司均可。只需提供公司名称、网站 URL，或两者都提供。

## 功能

- 🔍 **实时研究** - 实时 Web 搜索公司和市场数据
- 🌐 **URL 支持** - 通过网站 URL 分析任意创业公司
- 📈 **收入图表** - 使用 matplotlib 生成 Bear/Base/Bull 预测图
- 🧠 **深度风险分析** - 覆盖 5 个类别的综合风险评估
- 📄 **专业报告** - McKinsey 风格 HTML 投资报告
- 🎨 **可视化 TL;DR** - AI 生成的信息图摘要，便于快速审阅

## 它能做什么

给定创业公司名称或 URL 后，流水线会自动：

1. **研究公司** - 创始人、融资、产品、traction
2. **分析市场** - TAM/SAM、竞争对手、定位
3. **构建财务模型** - 收入预测、unit economics
4. **评估风险** - 市场、执行、财务、监管、退出
5. **生成投资人 memo** - 结构化投资 thesis
6. **创建 HTML 报告** - 专业尽职调查文档
7. **生成信息图** - 用于快速审阅的视觉摘要

## 快速开始

### 1. 克隆并进入目录
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/agent_teams/ai_vc_due_diligence_agent_team
```

### 2. 设置环境
```bash
export GOOGLE_API_KEY=your_api_key
# Or create .env file:
echo "GOOGLE_API_KEY=your_api_key" > .env
```

### 3. 安装并运行
```bash
pip install -r requirements.txt
adk web
```

### 4. 试一试
支持公司名称、URL 或两者同时使用：

打开 `http://localhost:8000` 并尝试：
- *"Analyze https://agno.com for Series A investment of $30-50M"*
- *"Research Genspark AI for its next funding round"*
- *"Analyze Lovable for Series C funding opportunities"*
- *"Research emergent.sh for Series B funding in the $40-60M range"*


## 流水线架构

```
User Query: "Analyze https://agno.com for Series A"
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│              DueDiligencePipeline (SequentialAgent)             │
│                                                                 │
│  ┌─────────────┐    ┌────────────────┐    ┌──────────────────┐  │
│  │  Stage 1    │    │    Stage 2     │    │     Stage 3      │  │
│  │  Company    │───▶│    Market      │───▶│    Financial     │  │
│  │  Research   │    │    Analysis    │    │    Modeling      │  │
│  └─────────────┘    └────────────────┘    └──────────────────┘  │
│         │                   │                      │            │
│         ▼                   ▼                      ▼            │
│  ┌─────────────┐    ┌────────────────┐    ┌──────────────────┐  │
│  │  Stage 4    │    │    Stage 5     │    │     Stage 6      │  │
│  │    Risk     │───▶│   Investor     │───▶│     Report       │  │
│  │ Assessment  │    │     Memo       │    │    Generator     │  │
│  └─────────────┘    └────────────────┘    └──────────────────┘  │
│                                                    │            │
│                                                    ▼            │
│                                          ┌──────────────────┐   │
│                                          │     Stage 7      │   │
│                                          │   Infographic    │   │
│                                          │    Generator     │   │
│                                          └──────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
Artifacts: revenue_chart.png, investment_report.html, infographic.png
```

---

## 智能体详情

### Stage 1: Company Research Agent

**用途：** 通过 Web 搜索收集全面公司信息。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `google_search` |
| Output Key | `company_info` |

**研究内容：**
- **公司基础信息** - 业务内容、成立日期、总部位置、团队规模
- **创始人和团队** - 关键人物、背景、LinkedIn profiles
- **产品/技术** - 核心产品、工作方式、目标客户
- **融资历史** - 融资轮次、投资人、金额
- **Traction** - 客户、合作伙伴、增长信号
- **近期新闻** - 媒体报道、产品发布、公告

**对于早期创业公司：** 检查网站、LinkedIn、Crunchbase、AngelList、创始人访谈，并在信息有限时注明。

---

### Stage 2: Market Analysis Agent

**用途：** 分析市场规模、竞争和定位。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `google_search` |
| Input | `{company_info}` |
| Output Key | `market_analysis` |

**分析内容：**
- **市场规模** - 来自行业报告的 TAM、SAM、增长率
- **竞争对手** - 该领域还有谁、他们的融资/traction
- **定位** - 公司如何差异化
- **趋势** - 市场驱动因素、新兴技术、监管变化

**对于早期阶段：** 聚焦更广泛的市场类别，识别融资充足的竞争对手，寻找市场验证信号。

---

### Stage 3: Financial Modeling Agent

**用途：** 构建收入预测并生成财务图表。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | `generate_financial_chart` |
| Input | `{company_info}`, `{market_analysis}` |
| Output Key | `financial_model` |

**计算内容：**
- **当前指标** - 估算 ARR、增长阶段
- **增长情景**（5 年预测）：
  - Bear Case：保守增长率
  - Base Case：预期轨迹
  - Bull Case：乐观情景
- **回报分析** - 退出估值、MOIC、IRR 估算

**阶段基准：**
- Seed：$0.1-0.5M ARR，3-5x growth
- Series A：$1-3M ARR，2-3x growth
- Series B：$5-15M ARR，1.5-2x growth

**Artifact：** 保存带 Bear/Base/Bull 预测的 `revenue_chart_TIMESTAMP.png`。

---

### Stage 4: Risk Assessment Agent

**用途：** 跨多个类别进行深度风险分析。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | None (extended reasoning) |
| Input | `{company_info}`, `{market_analysis}`, `{financial_model}` |
| Output Key | `risk_assessment` |

**分析的风险类别：**
1. **市场风险** - 竞争、时机、采用障碍
2. **执行风险** - 团队缺口、技术挑战、规模化
3. **财务风险** - burn rate、融资、unit economics
4. **监管风险** - 合规、法律、地缘政治
5. **退出风险** - 收购方格局、IPO 可行性

**每项风险提供：**
- 严重程度 (Low/Medium/High/Critical)
- 带证据的描述
- 缓解策略

**最终输出：**
- Overall Risk Score (1-10)
- 可能扼杀投资的 Top 3 风险
- 推荐保护性条款

---

### Stage 5: Investor Memo Agent

**用途：** 将所有发现综合成结构化投资 memo。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | None |
| Input | All previous stages |
| Output Key | `investor_memo` |

**Memo 结构：**
1. **执行摘要** - 公司一句话介绍、建议、关键亮点
2. **公司概览** - 业务内容、团队、产品/技术
3. **融资和估值** - 历史、估算估值范围
4. **市场机会** - 规模、增长、竞争对手、差异化
5. **财务分析** - 收入、unit economics、runway
6. **风险分析** - 最高风险及严重程度、整体评分
7. **投资 thesis** - 为什么投资、担忧、回报情景
8. **建议** - 最终判断、建议后续步骤

**建议：** Strong Buy / Buy / Hold / Pass

---

### Stage 6: Report Generator Agent

**用途：** 创建专业 HTML 投资报告。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `generate_html_report` |
| Input | `{investor_memo}` |
| Output Key | `html_report_result` |

**报告特性：**
- McKinsey/Goldman Sachs 风格
- 深蓝 (#1a365d) 和金色 (#d4af37) 配色
- 顶部执行摘要
- 清晰章节标题和专业字体排版
- 指标数据表
- 打印友好布局

**Artifact：** 保存可在任意浏览器查看的 `investment_report_TIMESTAMP.html`。

---

### Stage 7: Infographic Generator Agent

**用途：** 使用 AI 图像生成创建视觉摘要信息图。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `generate_infographic` (uses `gemini-3-pro-image-preview`) |
| Input | `{investor_memo}` |
| Output Key | `infographic_result` |

**信息图包含：**
- 突出显示公司名称
- 用大号粗体数字展示关键指标
- 市场规模可视化
- 风险评分指示器（1-10 scale）
- 投资建议徽章
- 专业投行业视觉风格

**Artifact：** 保存 `infographic_TIMESTAMP.png`，用于快速视觉审阅。

---

## 项目结构

```
ai_due_diligence_agent/
├── __init__.py        # Exports root_agent
├── agent.py           # All 7 agents + pipeline defined here
├── tools.py           # Custom tools (chart, report, infographic)
├── outputs/           # Generated artifacts saved here
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## 生成的 Artifacts

所有 artifacts 都会保存到 ADK web 的 **Artifacts tab** 和 **`outputs/`** 文件夹：

```
outputs/
├── revenue_chart_20260104_143030.png       # Financial projections
├── investment_report_20260104_143052.html  # Full HTML report
└── infographic_20260104_143105.png         # Visual TL;DR
```

| Artifact | Format | 描述 |
|----------|--------|-------------|
| Revenue Chart | PNG | Bear/Base/Bull 5 年预测 |
| Investment Report | HTML | 完整尽职调查文档 |
| Infographic | PNG/JPG | 单页视觉摘要 |

---

## 展示的 ADK 功能

| 功能 | 用法 |
|---------|-------|
| **SequentialAgent** | 7 阶段流水线编排 |
| **LlmAgent** | 所有专业智能体 |
| **google_search** | 实时公司/市场研究 |
| **Custom Tools** | 图表生成、HTML 报告、信息图 |
| **Artifacts** | 保存并版本化生成文件 |
| **State Management** | 通过 `output_key` 在流水线阶段之间传递数据 |
| **Multi-modal Output** | 文本分析 + 图像生成 |

## 使用的模型

| Agent | Model | 原因 |
|-------|-------|-----|
| CompanyResearch | `gemini-3-flash-preview` | 快速 Web 搜索 |
| MarketAnalysis | `gemini-3-flash-preview` | 快速 Web 搜索 |
| FinancialModeling | `gemini-3-pro-preview` | 复杂计算 |
| RiskAssessment | `gemini-3-pro-preview` | 深度推理 |
| InvestorMemo | `gemini-3-pro-preview` | 综合质量 |
| ReportGenerator | `gemini-3-flash-preview` | 快速 HTML 生成 |
| InfographicGenerator | `gemini-3-flash-preview` | 编排 |
| Infographic Tool | `gemini-3-pro-image-preview` | 图像生成 |

---

## 了解更多

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Multi Agent Patterns in ADK](https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/)
- [Gemini API](https://ai.google.dev/gemini-api/docs)
- [Gemini Image Generation](https://ai.google.dev/gemini-api/docs/image-generation)
