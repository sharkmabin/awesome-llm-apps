# Self-Improving Agent Skills

使用基于 **Google ADK (Agent Development Kit)** 和 **Gemini** 构建的多智能体系统，自动优化你的 agent skills。上传一个技能，让智能体生成测试场景和评估标准，然后观看三个专门的 ADK agents 通过迭代优化协作改进你的技能。

<img width="960" height="718" alt="Screenshot 2026-04-12 at 7 26 04 PM" src="https://github.com/user-attachments/assets/35a31f1a-398d-4797-a5d8-de538b4391e5" />


## 工作原理

该应用实现了一个自动化技能改进循环，灵感来自 Karpathy 的 autoresearch 方法论，并由一组 ADK agents 驱动：

1. **Upload**：放入你的技能文件夹（遵循 [agentskills.io](https://agentskills.io) spec）
2. **Configure**：Executor agent 生成测试场景和评估标准。可按需编辑、添加或重新生成
3. **Optimize**：三个 ADK agents 协作，一个执行并评分，一个诊断失败，一个应用修复
4. **Results**：下载改进后的技能，并附带详细 changelog

### The ADK Agent Team

| Agent | 角色 | 作用 |
|-------|------|-------------|
| **Executor** | Skill Runner & Scorer | 针对测试场景执行技能，根据评估标准为输出评分，并在分析期间生成初始测试场景 |
| **Analyst** | Failure Diagnostician | 检查失败的评估，识别根因，并推荐 mutation strategy。使用 Pydantic `output_schema` 保证结构化 JSON |
| **Mutator** | Prompt Editor | 基于 analyst 的诊断，对技能 prompt 做且只做一次有针对性的改动。使用 Pydantic `output_schema` 保证结构化 JSON |

### 优化循环

- **Executor** agent 针对所有测试场景运行技能
- **Executor** 随后根据二元 yes/no 评估标准为每个输出评分
- **Analyst** agent 诊断失败模式，并选择策略（`add_example`、`add_constraint`、`restructure` 或 `add_edge_case`）
- **Mutator** agent 对技能 prompt 应用一次精确修复
- **Executor** 重新运行并重新评分修改后的技能
- 如果分数提升，则保留改动；否则回滚
- 重复直到达到目标通过率或达到最大轮数

## 架构

```
self-improving-agent-skills/
├── backend/                 # FastAPI server + ADK optimization engine
│   ├── app.py              # REST API endpoints + SSE streaming
│   ├── adk_optimizer.py    # Multi-agent optimizer (Executor, Analyst, Mutator)
│   └── requirements.txt
├── frontend/               # Next.js + React + Tailwind
│   ├── src/
│   │   ├── app/            # Main page + layout
│   │   └── components/     # Upload, Config, Running, Results steps
│   ├── package.json
│   └── *.config.ts
│   ├── code-reviewer/
│   └── content-writer/
└── README.md
```

## 技术栈

- **Backend**: Python 3.10+, FastAPI, Google ADK, Pydantic
- **Frontend**: Next.js 15, React 19, Tailwind CSS v4, Recharts
- **AI**：使用 Gemini (`gemini-3-flash-preview`) 的 Google ADK 多智能体系统；Analyst 和 Mutator agents 通过 `output_schema` 输出结构化结果
- **Real-time**：使用 Server-Sent Events (SSE) 展示实时优化进度

## 快速开始

### 后端设置

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment (optional — the app will prompt for your API key in the UI)
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY

# Run server
python app.py
# Server runs on http://localhost:8891
```

### 前端设置

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
# App runs on http://localhost:3000
```

### 使用

1. 从 [Google AI Studio](https://aistudio.google.com/apikey) 获取 Gemini API key
2. 打开 http://localhost:3000
3. 将技能文件夹作为 .zip 文件上传（或尝试示例）
4. 输入你的 Gemini API key
5. 审查并编辑生成的测试场景和评估标准
6. 点击 "Start Optimization"，观看智能体协作改进你的技能
7. 完成后下载改进后的技能

## 技能格式

技能遵循 [agentskills.io](https://agentskills.io) specification：

```
my-skill/
├── SKILL.md           # Required: YAML frontmatter + instructions
├── scripts/           # Optional: executable code
├── references/        # Optional: additional docs
└── assets/            # Optional: templates, resources
```

Example SKILL.md:

```markdown
---
name: my-skill
description: What this skill does and when to use it
license: MIT
metadata:
  author: your-name
  version: "1.0"
---

# My Skill

Your skill instructions here...
```

## 尝试它

压缩任意技能文件夹并上传，例如这个 repo 自己的 [project-graveyard](../project-graveyard/)：

```bash
cd awesome_agent_skills
zip -r project-graveyard.zip project-graveyard/
```

应用的 "examples" picker 也会自动列出这个 repo 中的 sibling skills，它们是真实技能，不是玩具。

## 多智能体优化如何工作

### 1. 分析阶段
**Executor** agent 会分析你的技能并生成：
- 3-4 个多样化测试场景
- 4-6 个二元评估标准（yes/no questions）

你可以在优化开始前编辑、添加或删除场景和标准。

### 2. Baseline 运行
**Executor** agent 会针对所有场景运行技能，并根据所有评估标准为每个输出评分。这会建立初始分数。

### 3. 优化循环
每一轮中，三个智能体协作：
1. **Executor** 针对所有测试场景运行技能并为输出评分
2. **Analyst** 检查失败、识别根因并选择 mutation strategy（通过 `output_schema` 返回结构化 JSON）
3. **Mutator** 应用一次具体改动来改进技能（通过 `output_schema` 返回结构化 JSON）
4. **Executor** 重新运行并重新评分修改后的技能
5. 比较分数：如果提升则保留改动，否则回滚
6. 重复直到达到目标通过率或最大轮数

### 4. 输出
- 应用了所有成功改动的改进版 SKILL.md
- 详细 changelog，说明改了什么以及为什么
- 性能对比（baseline vs final）

## API Endpoints

| Method | Endpoint | 描述 |
|--------|----------|-------------|
| `POST` | `/api/upload` | 上传技能 zip 文件（最大 10MB，仅文本文件） |
| `POST` | `/api/upload-files` | 上传多个文件（文件夹上传） |
| `POST` | `/api/analyze` | 生成 scenarios 和 evals（需要 Gemini API key） |
| `POST` | `/api/regenerate` | 重新生成 scenarios 和 evals |
| `POST` | `/api/update-config` | 保存用户选择/编辑后的 config |
| `POST` | `/api/start/{session_id}` | 开始优化 |
| `GET` | `/api/stream/{session_id}` | 优化进度的 SSE stream |
| `POST` | `/api/stop/{session_id}` | 停止优化 |
| `GET` | `/api/download/{session_id}` | 下载改进后的技能 |
| `GET` | `/api/examples` | 列出可用示例技能 |
| `POST` | `/api/examples/{name}/load` | 加载示例技能 |
| `GET` | `/api/status/{session_id}` | 基于轮询的 status endpoint |
| `GET` | `/health` | Health check |

## 配置

### Backend

Gemini API key 会由前端随每个请求传入。本地开发时也可以在 `.env` 中设置 `GOOGLE_API_KEY`。Server 运行在端口 **8891**。

上传限制：
- 总上传大小最大 **10MB**
- 单文件最大 **1MB**
- 每次上传最多 **50** 个文件
- 仅限文本文件（`.md`、`.txt`、`.json`、`.yaml`、`.py`、`.js`、`.ts` 等）

Sessions 会在 **1 小时**后自动过期。

### Frontend

API key 在 UI 中输入，存储在组件 state 中（不持久化），并随每个请求发送。该 key 会传给后端，后端设置 `GOOGLE_API_KEY` 以进行 ADK agent 身份验证。

### 优化参数

在 `RunningStep.tsx` 中调整 `max_rounds`（上限 50）：

```typescript
body: JSON.stringify({
  max_rounds: 20,  // Default: 20, max: 50
}),
```

在 `adk_optimizer.py` 中调整模型：

```python
def __init__(self, api_key: str, model: str = "gemini-3-flash-preview"):
```

## 开发

### 后端测试

```bash
cd backend
python -c "from adk_optimizer import SkillOptimizer; print('OK')"
```

### 前端构建

```bash
cd frontend
npm run build
```

### 实时开发

两个 servers 都支持 hot reload。编辑代码后可立即看到变化。

## 基于 Karpathy 的 Autoresearch

该工具将 Andrej Karpathy 的 autoresearch 方法论（使用 LLM 迭代改进自身 prompts）应用到 agent skills。关键洞察是：与其手动调整 prompts，不如定义成功标准并让 AI 自我优化，现在由一组专门的 ADK agents 驱动。

原始概念：[https://github.com/karpathy/autoresearch](https://github.com/karpathy/autoresearch)
