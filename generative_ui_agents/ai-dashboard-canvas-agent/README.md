# AI Dashboard Canvas Agent

https://github.com/user-attachments/assets/9201d528-573f-43cc-9d31-571c362318a7

---

这是一个将**实时图表、指标和实时数据**填充到 Canvas dashboard 中的智能体，而不是只流式输出文本。基于 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui) 和 Google 的 [ADK](https://google.github.io/adk-docs/) 构建。

**Gen UI 概念 — 智能体式 canvas。** 聊天只是一个轻量侧边栏；真正的表面是智能体会写入的持久 Canvas。图表、KPIs 和 panels 都是可寻址 artifacts，智能体可以跨轮次放置、更新和重新排列它们，更像一个使用白板协作的伙伴，而不是只返回回复的聊天机器人。

---

## 🔧 快速开始

```bash
# from the awesome-llm-apps repo root
cd generative_ui_agents/ai-dashboard-canvas-agent

# install JS deps + agent
pnpm install        # or npm/yarn/bun

# install Python deps separately for the ADK agent
pnpm install:agent

# set your Google API key
cp .env.example .env
# edit .env and set GOOGLE_API_KEY=...

# start UI + agent together
pnpm run dev
```

### 📦 前置条件

- Node.js 18+
- Python 3.8+
- Google Makersuite API Key → 在[这里](https://makersuite.google.com/)获取
- 任意包管理器（推荐 pnpm）

💡 Lockfiles（`package-lock.json`、`yarn.lock` 等）已被 gitignored，每位开发者自行管理。

---

### 🛠 可用脚本

- `dev` → 启动 UI + 智能体（默认）
- `dev:debug` → 启动并开启 debug logging
- `dev:ui` → 仅运行 Next.js app
- `dev:agent` → 仅运行 ADK agent
- `build / start` → 生产构建 + server
- `lint` → 运行 ESLint
- `install:agent` → 在 `agent/.venv` 中安装 Python deps

---

### 🎨 自定义

- **Main UI** → `src/app/page.tsx`
- 修改 theme/colors 和 sidebar 外观
- 添加新的可视化组件
- 在 `/agent` 中扩展智能体逻辑

---

### 📚 文档

- [ADK](https://google.github.io/adk-docs/)
- [CopilotKit](https://github.com/CopilotKit/CopilotKit)
- [AG-UI](https://docs.ag-ui.com/introduction)
