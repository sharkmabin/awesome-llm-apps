# Insurance Claim Live Agent Team

这是一个语音优先的保险理赔受理应用，让索赔人可以自然对话，同时智能体实时构建结构化理赔资料包。UI 会显示实时对话、提取的理赔事实、操作员指引、缺失项，以及可交给理赔员的交接材料。

它被设计为真实的 first notice of loss (FNOL) 工作流：索赔人不需要填写僵硬的表单，操作员也不需要手动把杂乱的对话转换为理赔字段。

![Insurance Claim Live Agent Team architecture](assets/insurance-claim-live-agent-team-architecture.png)

## 功能

### 语音 + 文本理赔受理

- 与理赔受理智能体进行原生语音对话
- 为索赔人和智能体轮次提供实时转录
- 提供文本输入作为录入理赔细节的备用方式
- 智能体提供实时音频响应

### 实时理赔资料包

- 自动提取索赔人姓名、联系方式、保单号、损失类型、日期、地点、描述、安全细节、证据和报告编号
- 随着对话推进更新理赔状态
- 高亮缺失或不确定的信息
- 在通话进行中构建理赔员交接资料包

### 操作员指引

- 显示当前理赔处理结论
- 建议下一个最佳问题或确认项
- 列出交接前的阻塞项
- 将面向操作员的摘要与更底层的审计轨迹分离

### 保险专用路由

- 处理房屋水损、汽车碰撞、盗窃/财产损失、旅行索赔、医疗报销示例，以及不明确的索赔
- 应用确定性的证据和文件检查
- 标记伤害、安全、适居性、时间、SIU 和升级信号
- 避免承诺保障范围、赔付或责任

## App Engine

该应用结合实时语音、ADK graph、结构化提取和确定性保险规则：

| 层 | Model / Engine | 用途 |
| --- | --- | --- |
| Live voice | `gemini-3.1-flash-live-preview` | 语音到语音对话、音频响应和转录 |
| ADK graph | `root_agent` in `agent.py` | 理赔规范化、分类、验证、路由和资料包生成的事实来源 |
| Structured extraction | `gemini-3-flash-preview` | 在 ADK graph 内将杂乱的理赔语言转换为结构化理赔事实 |
| Business rules | Python FunctionNodes + Pydantic | 确定性的缺失字段检查、证据门控、安全路由、SIU 信号和交接资料包输出 |
| App backend | FastAPI | 服务前端、管理 WebSocket 音频，并在每个索赔人轮次后调用 `agent.py` 中的 `run_claim_workflow()` |
| Frontend | HTML, CSS, JavaScript | 用于语音、转录、理赔状态和交接的深色专业实时 cockpit |

## 工作原理

`agent.py` 负责生产理赔工作流。它暴露 ADK `root_agent` 和一个 `run_claim_workflow()` helper，用于为实时应用以编程方式运行 graph。

`server.py` 负责实时 web 传输。它管理浏览器会话、Gemini Live 音频流、转录和 FastAPI 路由。它不会重复实现提取、分类、证据、路由或资料包逻辑。

实时应用流程如下：

```text
Claimant speaks or types
        |
        v
server.py captures the turn
        |
        v
run_claim_workflow() executes root_agent
        |
        v
ADK graph runs LLM nodes + deterministic FunctionNodes
        |
        v
server.py renders the returned claim state in the UI
```

## 项目结构

```text
insurance_claim_live_agent_team/
|-- agent.py
|-- schemas.py
|-- policies.py
|-- examples.py
|-- requirements.txt
|-- .env.example
|-- assets/
|   `-- insurance-claim-live-agent-team-architecture.png
|-- live_demo/
|   |-- index.html
|   |-- styles.css
|   |-- app.js
|   `-- server.py
`-- README.md
```

## 如何开始

从应用目录开始：

```bash
cd voice_ai_agents/insurance_claim_live_agent_team
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

编辑 `.env` 并设置你的 Google API key：

```bash
GOOGLE_GENAI_USE_VERTEXAI=False
GOOGLE_API_KEY=your-google-api-key
```

## 运行应用

启动后端和前端服务器：

```bash
python -m uvicorn live_demo.server:app --reload --host 127.0.0.1 --port 4177
```

打开应用：

```text
http://127.0.0.1:4177/index.html
```

使用麦克风按钮开始实时理赔对话；如果无法访问麦克风，也可以在文本框中输入。
