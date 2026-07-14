# 🎮 AI 谈判对战模拟器

### 使用 AG-UI 打造的实时智能体对智能体对决！

观看两个 AI 智能体在一场二手车谈判中激烈交锋！后端智能体使用 **Google ADK** 构建，前端使用 **AG-UI + CopilotKit** 打造令人惊艳的响应式体验。

## ✨ 功能

- **🤖 双 AI 智能体**：Buyer vs Seller，拥有不同个性和谈判策略
- **🔄 AG-UI Protocol**：实时流式传输智能体动作、工具调用和状态变化
- **💅 惊艳 UI**：带实时谈判时间线的动画对战场
- **🎭 8 种独特个性**：4 个买家 + 4 个卖家，谈判风格各不相同
- **📊 生成式 UI**：自定义 React 组件实时渲染工具调用
- **🔗 共享状态**：智能体状态与前端双向同步

## 🏗️ 架构

```
┌─────────────────────────────────────────────────────────────────┐
│                    Next.js + CopilotKit Frontend                │
│   ┌─────────────┐    ┌──────────────┐    ┌─────────────┐        │
│   │ Battle Arena│    │  VS Display  │    │Chat Sidebar │        │
│   │   Timeline  │    │ Buyer/Seller │    │ (AG-UI)     │        │
│   └──────┬──────┘    └──────────────┘    └──────┬──────┘        │
└──────────┼────────────────────────────────────────┼─────────────┘
           │              AG-UI Events              │
           └────────────────────┬───────────────────┘
                                │
                    ┌───────────▼───────────┐
                    │   CopilotKit Runtime  │
                    │   (/api/copilotkit)   │
                    └───────────┬───────────┘
                                │ HTTP/SSE
                    ┌───────────▼───────────┐
                    │    FastAPI + AG-UI    │
                    │    ADK Middleware     │
                    └───────────┬───────────┘
                                │
                    ┌───────────▼─────────────┐
                    │  ADK Negotiation Agent  │
                    │  (Battle Master)        │
                    │                         │
                    │  Tools:                 │
                    │  • configure_negotiation│
                    │  • start_negotiation    │
                    │  • buyer_make_offer     │
                    │  • seller_respond       │
                    └─────────────────────────┘
```

## 🚀 快速开始

### 前置条件

- Python 3.11+
- Node.js 18+
- Google AI API Key（[在这里获取](https://aistudio.google.com/)）

### 1. 克隆并进入目录

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/ai_negotiation_battle_simulator
```

### 2. 设置后端

```bash
cd backend
pip install -r requirements.txt

# Create .env file
echo "GOOGLE_API_KEY=your_api_key_here" > .env

# Start the backend
python agent.py
```

后端将在 `http://localhost:8000` 启动

### 3. 设置前端

```bash
cd frontend
npm install

# Start the frontend
npm run dev
```

前端将在 `http://localhost:3000` 启动

### 4. 开始谈判！🎮

打开 `http://localhost:3000` 并告诉 Battle Master：
- "Start a negotiation for a used car"
- "Show me available scenarios"
- "Use Desperate Dan as buyer and Shark Steve as seller"

## 🎭 个性

### Buyers
| Personality | Emoji | Style |
|-------------|-------|-------|
| Desperate Dan | 😰 | 今天就需要车，扑克脸很弱 |
| Analytical Alex | 🧮 | 引用每个数据点，非常理性 |
| Cool-Hand Casey | 😎 | 擅长随时离场的虚张声势 |
| Fair-Deal Fran | 🤝 | 只想达成双赢 |

### Sellers
| Personality | Emoji | Style |
|-------------|-------|-------|
| Shark Steve | 🦈 | 降价绝不超过 5% |
| By-The-Book Beth | 📊 | 严格按 KBB 行事 |
| Motivated Mike | 😅 | 真的很想卖掉 |
| Drama Queen Diana | 🎭 | 什么都是 "final offer" |

## 📁 项目结构

```
ai_negotiation_battle_simulator/
├── README.md
├── .env.example
│
├── backend/                    # Python ADK + AG-UI
│   ├── agent.py               # Main agent with tools
│   ├── requirements.txt
│   ├── config/
│   │   ├── personalities.py   # 8 unique personalities
│   │   └── scenarios.py       # 3 negotiation scenarios
│   └── agents/
│       ├── buyer_agent.py
│       ├── seller_agent.py
│       └── orchestrator.py
│
└── frontend/                   # Next.js + CopilotKit
    ├── package.json
    ├── src/
    │   └── app/
    │       ├── layout.tsx     # CopilotKit provider
    │       ├── page.tsx       # Battle Arena UI
    │       ├── globals.css    # Battle animations
    │       └── api/
    │           └── copilotkit/
    │               └── route.ts  # CopilotKit runtime
    └── tailwind.config.js
```

## 🎬 示例对战

```
🔔 NEGOTIATION BEGINS: 2019 Honda Civic EX

📋 ASKING PRICE: $15,500

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

😎 COOL-HAND CASEY (Round 1):
"I've seen similar Civics go for less. $11,500 seems fair
given the market. Cash in hand today."

🦈 SHARK STEVE (Round 1):
"$15,000. This car is pristine. I've got two other
interested buyers coming this weekend."

😎 COOL-HAND CASEY (Round 2):
"$12,500 is my limit. Take it or I walk."

🦈 SHARK STEVE (Round 2):
*considers* "$14,000. Final offer."

😎 COOL-HAND CASEY (Round 3):
"$13,000. Meet me in the middle."

🦈 SHARK STEVE (Round 3):
"...$13,500 and you've got a deal."

😎 COOL-HAND CASEY (Round 4):
"$13,250. Final answer."

🦈 SHARK STEVE (Round 4):
"Deal. 🤝"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ DEAL CLOSED AT $13,250 🎉
   Buyer saved: $2,250 (14.5% off asking)
```

## 🧠 工作原理

1. **用户请求**：你告诉 Battle Master 要运行哪种谈判
2. **配置**：智能体设置场景和个性
3. **工具调用**：智能体在 `buyer_make_offer` 和 `seller_respond` 工具之间交替调用
4. **AG-UI 流式传输**：每个工具调用都通过 AG-UI protocol 流式传输到前端
5. **生成式 UI**：自定义 React 组件精美渲染每个报价/回应
6. **共享状态**：谈判时间线实时更新
7. **结果**：无论成交或未成交，都会用动画展示！

## 📚 了解更多

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [AG-UI Protocol Docs](https://docs.ag-ui.com/)
- [CopilotKit Documentation](https://docs.copilotkit.ai/)

## 🤝 贡献

欢迎添加：
- 新谈判场景（薪资、公寓、合同）
- 更多个性类型
- 更具戏剧性的 UI 效果
- 跨框架智能体（LangChain、CrewAI via A2A）

---

*愿最强谈判者获胜！* 🏆
