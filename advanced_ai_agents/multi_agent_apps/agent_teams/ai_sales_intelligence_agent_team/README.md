# 👨🏻‍💼 AI 销售情报智能体团队

这是一个多智能体 AI 流水线，可实时生成竞争销售 battle cards，使用 [Google ADK](https://google.github.io/adk-docs/) 和 Gemini 3 构建。

**给它一个竞争对手 + 你的产品** → 获得一份完整 battle card，包括定位策略、异议处理话术和视觉对比。

## 功能

- 🔍 **实时研究** - 实时 Web 搜索竞品情报
- 📊 **功能分析** - 深入分析竞争对手产品能力
- 🎯 **定位情报** - 揭示竞争对手如何相对你进行定位
- ⚖️ **SWOT 分析** - 坦诚对比优势/弱点
- 💬 **异议话术** - 可直接用于销售电话的回应
- 📄 **Battle Card** - 面向销售代表的专业 HTML battle card
- 📈 **对比信息图** - AI 生成的视觉对比（Gemini image）

## 它能做什么

给定竞争对手和你的产品后，流水线会自动：

1. **研究竞争对手** - 公司、融资、客户、评价
2. **分析其功能** - 能力、集成、定价
3. **揭示定位** - 其消息传达、用户画像、分析师覆盖
4. **创建 SWOT 分析** - 你胜在哪里、他们胜在哪里
5. **生成异议话术** - Top 10 异议及回应
6. **构建 battle card** - 面向销售代表的专业 HTML
7. **创建对比图表** - 逐功能视觉对比

## 快速开始

### 1. 进入项目
```bash
cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/agent_team/ai_sales_intelligence_team
```

### 2. 设置环境
```bash
export GOOGLE_API_KEY=your_api_key
```

### 3. 安装并运行
```bash
pip install -r requirements.txt
adk web
```

### 4. 试一试
打开 `http://localhost:8000` 并尝试：
- *"Create a battle card for Salesforce. We sell HubSpot."*
- *"Battle card against Slack - we're selling Microsoft Teams"*
- *"Help me compete against Zendesk, I sell Freshdesk"*

## 示例提示词

| 你的产品 | 竞争对手 | Prompt |
|--------------|------------|--------|
| HubSpot | Salesforce | "Create a battle card for Salesforce. We sell HubSpot." |
| Asana | Monday.com | "Battle card against Monday.com, I sell Asana" |
| Zoom | Microsoft Teams | "Competitive analysis: Zoom vs our product Teams" |
| Notion | Confluence | "Help me compete against Confluence, we're Notion" |

---

## 流水线架构

```
User Query: "Battle card for Salesforce. We sell HubSpot."
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│               BattleCardPipeline (SequentialAgent)              │
│                                                                 │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │    Stage 1      │    │    Stage 2      │    │   Stage 3   │  │
│  │   Competitor    │───▶│    Product      │───▶│ Positioning │  │
│  │   Research      │    │    Features     │    │  Analyzer   │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│           │                     │                     │         │
│           ▼                     ▼                     ▼         │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │    Stage 4      │    │    Stage 5      │    │   Stage 6   │  │
│  │      SWOT       │───▶│   Objection     │───▶│ Battle Card │  │
│  │    Analysis     │    │    Handler      │    │  Generator  │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│                                                       │         │
│                                                       ▼         │
│                                              ┌─────────────┐    │
│                                              │   Stage 7   │    │
│                                              │ Comparison  │    │
│                                              │    Chart    │    │
│                                              └─────────────┘    │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
Artifacts: battle_card.html, comparison_chart.png
```

---

## 智能体详情

### Stage 1: Competitor Research Agent

**用途：** 通过 Web 搜索收集全面竞品情报。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `google_search` |
| Output Key | `competitor_profile` |

**研究内容：**
- 公司概览（成立时间、总部、规模、融资）
- 目标市场和理想客户
- 产品和定价层级
- 近期新闻、发布、收购
- 客户评价（G2、Capterra、TrustRadius）

---

### Stage 2: Product Feature Agent

**用途：** 深入分析竞争对手产品能力。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `google_search` |
| Output Key | `feature_analysis` |

**分析内容：**
- 核心功能和能力
- 集成和生态系统
- 技术架构（cloud、API、mobile）
- 定价细节和隐藏成本
- 评论中提到的已知限制

---

### Stage 3: Positioning Analyzer Agent

**用途：** 揭示竞争对手定位和消息传达策略。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | `google_search` |
| Output Key | `positioning_intel` |

**发现内容：**
- 营销话术和标语
- 他们关注的目标画像
- 他们如何相对你的产品进行定位
- 分析师覆盖（Gartner、Forrester、G2）
- 社会证明和案例研究

---

### Stage 4: SWOT Analysis Agent

**用途：** 创建坦诚的优势/弱点分析。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | None (synthesis) |
| Output Key | `swot_analysis` |

**产出：**
- 竞争对手 Top 5 优势（带证据）
- 竞争对手 Top 5 弱点
- 你相对他们胜出的地方
- 在交易中可设置的竞争 landmines

---

### Stage 5: Objection Handler Agent

**用途：** 创建处理竞争异议的话术。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-pro-preview` |
| Tools | None (synthesis) |
| Output Key | `objection_scripts` |

**创建内容：**
- Top 10 异议及脚本化回应
- 每个回应的 proof points
- 可询问潜在客户的 killer questions
- 交易早期可使用的 trap-setting phrases

---

### Stage 6: Battle Card Generator Agent

**用途：** 生成专业 HTML battle card。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `generate_battle_card_html` |
| Output Key | `battle_card_result` |

**Battle Card 包含：**
- 快速统计 header
- 一览式对比（We Win / They Win / Toss-up）
- 功能对比表
- 异议处理 cheat sheet
- Killer questions
- 可设置的 landmines

**Artifact：** `battle_card_TIMESTAMP.html`

---

### Stage 7: Comparison Chart Agent

**用途：** 使用 Gemini 图像生成创建视觉对比信息图。

| 属性 | 值 |
|----------|-------|
| Model | `gemini-3-flash-preview` |
| Tools | `generate_comparison_chart` (uses `gemini-2.0-flash-exp`) |
| Output Key | `chart_result` |

**信息图特性：**
- AI 生成的专业对比图形
- 并排功能对比可视化
- 颜色编码分数（绿色 = 你，红色 = 竞争对手）
- 突出关键差异化因素
- 整体结论徽章

**Artifact：** `comparison_infographic_TIMESTAMP.png`

---

## 项目结构

```
ai_battle_card_agent/
├── __init__.py        # Exports root_agent
├── agent.py           # All 7 agents + pipeline
├── tools.py           # Battle card HTML + comparison chart tools
├── outputs/           # Generated artifacts saved here
├── requirements.txt   # Dependencies
└── README.md          # This file
```

## 生成的 Artifacts

所有 artifacts 都会保存到 ADK web 的 **Artifacts tab** 和 **`outputs/`** 文件夹：

```
outputs/
├── battle_card_20260104_143052.html         # Full battle card document
└── comparison_infographic_20260104_143105.png # AI-generated comparison visual
```

| Artifact | Format | 描述 |
|----------|--------|-------------|
| Battle Card | HTML | 可直接用于销售的竞争 battle card |
| Comparison Infographic | PNG/JPG | AI 生成的视觉对比（Gemini image） |

---

## Battle Card 章节

生成的 HTML battle card 包含：

1. **Header** - 竞争对手名称、最后更新日期
2. **Quick Stats** - 5-6 条一句话事实
3. **At a Glance** - 三列：We Win | They Win | Toss-up
4. **Feature Comparison** - 带勾选标记的表格
5. **Their Strengths** - 红色指示（保持诚实！）
6. **Their Weaknesses** - 绿色指示（机会）
7. **Objection Handling** - Top 5 及快速回应
8. **Killer Questions** - 可询问潜在客户的问题
9. **Landmines** - 在竞争交易中设置的 traps

---

## 展示的 ADK 功能

| 功能 | 用法 |
|---------|-------|
| **SequentialAgent** | 7 阶段流水线编排 |
| **google_search** | 实时竞品研究 |
| **Custom Tools** | HTML battle card、AI 生成的信息图 |
| **Image Generation** | Gemini 图像模型用于对比视觉图 |
| **Artifacts** | 按 session 保存 battle cards |
| **State Management** | 通过 `output_key` 在阶段之间传递研究结果 |
| **Coordinator Pattern** | Root agent 路由到流水线 |

## 使用的模型

| Agent | Model | 原因 |
|-------|-------|-----|
| CompetitorResearch | `gemini-3-flash-preview` | 快速 Web 搜索 |
| ProductFeature | `gemini-3-flash-preview` | 快速 Web 搜索 |
| PositioningAnalyzer | `gemini-3-pro-preview` | 战略分析 |
| SWOT | `gemini-3-pro-preview` | 深度综合 |
| ObjectionHandler | `gemini-3-pro-preview` | 话术质量 |
| BattleCardGenerator | `gemini-3-flash-preview` | HTML 生成 |
| ComparisonChart Agent | `gemini-3-flash-preview` | 编排 |
| Comparison Tool | `gemini-3-pro-image-preview` | 图像生成 |

---

## 了解更多

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Multi-Agent Patterns in ADK](https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/)
- [Gemini API](https://ai.google.dev/gemini-api/docs)
