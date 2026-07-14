# AI Shadcn Component Generator

> 从上游 [CopilotKit/shadify](https://github.com/CopilotKit/shadify) 仓库移植而来。

用自然语言描述一个 UI。获得一个实时、可交互的 [shadcn/ui](https://ui.shadcn.com/) 组件，并将其导出为干净的 React 代码。

https://github.com/user-attachments/assets/b14bebd6-527a-48bd-94f5-d27fea8808aa

**Gen UI 概念 — schema 驱动的组件组合。** 完整的 shadcn 组件 schema 会作为智能体上下文传入，因此模型确切知道有哪些 primitives、它们接收哪些 props，以及如何嵌套。智能体的“输出”是这些 primitives 的结构化树，会流式传输到浏览器、挂载为真实 React，并可导出为代码。设计系统就是动作空间。

## 构建基础

- **[shadcn/ui](https://ui.shadcn.com/)** — AI 从真实 shadcn 组件（cards、charts、forms、menus、layouts）中组合。每个生成的组件都具备可访问性、打磨完善，并使用与你在自己项目中 `npx shadcn add` 相同的 primitives。
- **[CopilotKit](https://github.com/CopilotKit/CopilotKit)** — 将结构化 UI 从智能体实时流式传输到浏览器。将完整组件 schema 作为智能体上下文传入，让模型确切知道它能构建什么。
- **[AG-UI](https://github.com/ag-ui-protocol/ag-ui)** — 智能体 ↔ UI 协议，在 LangGraph 后端和 React 前端之间承载工具调用和组件指令。
- **[LangGraph](https://www.langchain.com/langgraph)** — 驱动智能体后端。处理推理、工具使用（网页搜索、通过 Tavily 提取站点）以及跨轮次对话记忆。
- **[Render](https://render.com/)** — 三个服务都从单个 `render.yaml` Blueprint 部署。Render 会通过 `fromService` 引用自动连接服务 URL；推送到 `main` 后即可上线。

## 架构

pnpm monorepo 中的三个服务：

```
UI (React + Vite)  →  Runtime (Hono + CopilotKit)  →  Agent (FastAPI + LangGraph)
```

| 服务 | 路径 | 作用 |
|---|---|---|
| `ui` | `apps/ui` | 聊天界面、组件渲染、代码导出 |
| `runtime` | `apps/runtime` | CopilotKit runtime，将消息路由到智能体 |
| `agent` | `apps/agent` | 带搜索工具的 LangGraph agent，返回结构化 UI |

## 快速开始

```bash
pnpm install
```

添加你的 keys：

```bash
# apps/runtime/.env
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://rehdasu.cn/v1

# apps/agent/.env
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
```

```bash
pnpm dev
```

UI 运行在 [localhost:5173](http://localhost:5173)。Runtime 在 4000，agent 在 8123。

## 部署

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

或者连接你的 repo，`render.yaml` 已定义所有内容。
