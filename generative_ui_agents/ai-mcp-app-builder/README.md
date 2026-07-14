# AI MCP App Builder

在聊天中描述一个 MCP app，并获得一个实时、沙盒化的实例。基于 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui)、[Mastra](https://mastra.ai/) 和 [E2B](https://e2b.dev/) sandboxes 构建。

**Gen UI 概念 — 智能体生成的应用。** 大多数 generative UI 会从固定组件目录中选择。这里更进一步：智能体在运行时编写一个全新的 MCP app，builder 分配 E2B sandbox 来托管它，并以内联方式渲染该 app，同时具备完整的双向工具访问。智能体输出的“组件”*就是一个完整应用*。

这个 monorepo 将 **MCP App builder** web UI（`apps/web`）连接到一个 **Mastra** 智能体（`/api/mastra-agent`），后者会分配运行 **`mcp-use-server`** 模板（`apps/mcp-use-server`）的 **E2B** sandboxes。可选的本地示例是 **`apps/threejs-server`** 中的 [Three.js MCP example](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/threejs-server)（本地运行全部内容时用作侧边栏默认值）。

https://github.com/user-attachments/assets/4bb35806-5e42-43c0-a8fe-01c0d1e5b8b3

## 前置条件

- Node.js 20+
- [pnpm](https://pnpm.io/installation)（workspace 必需）
- OpenAI API key（`OPENAI_API_KEY`）；`/api/mastra-agent` 可选设置 **`OPENAI_MODEL`**（默认 **`gpt-5.5`**）
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

## 开始使用

从项目根目录（`generative_ui_agents/ai-mcp-app-builder`）开始：

```powershell
pnpm i
Copy-Item .env.example .env
# Edit .env: set OPENAI_API_KEY=sk-proj-... at minimum; add E2B_* for sandbox provisioning (see below)
pnpm dev
```

**`pnpm dev`** 会运行 **Turbo** 并启动 workspace 的 **`dev`** tasks（Next.js app 和其他已配置应用，见根目录 `package.json` / `turbo.json`）。

**单独运行各部分**

| 目标                                            | 命令                                                               |
| ----------------------------------------------- | --------------------------------------------------------------------- |
| 仅 Web app                                    | `pnpm --filter web dev`（从 repo root）或 `cd apps/web && pnpm dev` |
| Three.js MCP sample（本地侧边栏默认值）     | `cd apps/threejs-server && pnpm dev`                                  |
| `mcp-use-server`（本地 MCP，不是 E2B image） | `cd apps/mcp-use-server && pnpm dev`                                  |

打开 Next 显示的 URL（通常是 `http://localhost:3000`）。

## Dynamic MCP UI (sidebar)

- **MCP servers:** 通过 URL 添加/移除（+ 可选 `serverId`）；列表会作为 **`x-mcp-servers`** 发送。内置默认值：**Excalidraw**（`https://mcp.excalidraw.com`）。可通过 **`NEXT_PUBLIC_DEFAULT_MCP_SERVERS`** / **`DEFAULT_MCP_SERVERS`** 覆盖。
- **Tools:** 紧凑列表；在 **modal** 中打开工具的 **detail + preview**（不是第三个移动端 tab）。
- **Chat:** 带建议的 CopilotKit v2 chat。

### 移动端布局

- **Tabs:** **Chat** 和 **Tools**（servers + 工具列表）。工具 **preview / detail** 会在 **modal** 中打开。
- **Desktop:** sidebar + chat column（**`md+`**）。
- **Chat UX:** 使用间距和底部 padding，避免 composer 遮住最新消息。

## 环境变量 (E2B)

| 变量       | 描述                                                                                                                                     |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `E2B_API_KEY`  | 来自 [e2b.dev/dashboard](https://e2b.dev/dashboard)                                                                                             |
| `E2B_TEMPLATE` | **`build.dev.ts`** / **`build.prod.ts`** 之后 `Template.build` 输出中的 **`templateId`**                                                    |
| `E2B_REPO_URL` | 当 **`E2B_TEMPLATE`** 为空时使用，会将 repo 克隆到 sandbox（冷启动较慢）。代码默认值：**`mcp-use-server-template`** GitHub URL |

## 文档

**UI entry:** `apps/web/app/page.tsx`（theme、layout、CopilotKit wiring）。

**外部**

- [CopilotKit](https://docs.copilotkit.ai)
- [Next.js](https://nextjs.org/docs)
- [MCP Apps / UI](https://mcpui.dev/guide/introduction)
