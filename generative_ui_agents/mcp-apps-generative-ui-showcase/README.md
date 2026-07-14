# MCP Apps Generative UI Showcase

https://github.com/user-attachments/assets/48eeab8d-7845-4d06-83ef-d518a807da03

在聊天中预订机票、预订酒店、管理投资组合并运行 kanban board。基于 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui) 和 [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) 构建，展示用于在聊天中直接渲染交互式 UI 的 MCP Apps Extension (SEP-1865)。

**Gen UI 概念 — 基于工具协议的沙盒化聊天内应用。** MCP server 注册工具（`workout-generator`、`create-portfolio`、`create-board` 等），并通过 `_meta["ui/resourceUri"]` 将每个工具链接到一个 HTML/JS resource。当智能体调用工具时，CopilotKit 会把链接的 app 作为沙盒化 iframe 挂载到聊天中；iframe 通过 JSON-RPC `postMessage` 回调 MCP 工具。结果是完整、交互式的产品表面（多步骤向导、拖拽 boards、实时图表）以内联方式运行，其中逻辑归 server 所有，呈现归聊天界面所有。

## 在线演示

**https://web-app-production-9af6.up.railway.app**

## 特色应用

| 应用                         | 描述                                                          | 示例提示词                                                   |
| --------------------------- | -------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **✈️ Airline Booking**      | 5 步向导：搜索航班、选择座位、输入乘客详情 | "Book a flight from JFK to LAX on January 20th for 2 passengers" |
| **🏨 Hotel Booking**        | 4 步向导：搜索酒店、比较房间、预订住宿      | "Find a hotel in Paris from January 15 to 18 for 2 guests"       |
| **📈 Investment Simulator** | 带实时图表和买卖交易的投资组合管理               | "Create a $10,000 tech-focused portfolio"                        |
| **📋 Kanban Board**         | 带 columns 和 cards 的拖拽任务管理                     | "Create a kanban board for my software project"                  |

## 快速开始

### 1. 安装依赖

```bash
# From the mcp-apps directory
npm install

cd mcp-server
npm install
cd ..
```

### 2. 设置环境变量

在 `mcp-apps` 目录中创建 `.env.local`：

```bash
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://rehdasu.cn/v1
```

### 3. 构建并运行

```bash
# Terminal 1: Build and run MCP Server
cd mcp-server
npm run build
npm run dev
# Server runs at http://localhost:3001/mcp

# Terminal 2: Run Next.js Frontend (from mcp-apps directory)
npm run dev
# Frontend at http://localhost:3000
```

打开 http://localhost:3000 并尝试其中一个示例提示词！

## 工作原理

MCP Apps 是交互式 HTML/JS 应用，会在聊天侧边栏内的沙盒化 iframes 中渲染。它们通过基于 postMessage 的 JSON-RPC 与 MCP server 通信。

```
User: "Book a flight from JFK to LAX"
        ↓
AI calls search-flights tool
        ↓
MCPAppsMiddleware intercepts, fetches HTML resource
        ↓
CopilotKit renders flights-app.html in iframe
        ↓
User interacts with wizard UI
        ↓
UI calls MCP tools via postMessage → server
```

### 工具注册模式

```typescript
// Tool declares its UI resource via _meta
server.registerTool(
  "search-flights",
  {
    inputSchema: { origin, destination, departureDate, passengers },
    _meta: { "ui/resourceUri": "ui://flights/flights-app.html" },
  },
  handler,
);

// Resource serves the HTML
server.registerResource(
  "flights-app",
  "ui://flights/flights-app.html",
  {
    mimeType: "text/html+mcp", // Marks as MCP App
  },
  () => ({ contents: [{ text: htmlContent }] }),
);
```

## 项目结构

```
mcp-apps/
├── src/app/
│   ├── page.tsx                    # Main demo page
│   └── api/copilotkit/route.ts     # CopilotKit + MCPAppsMiddleware
├── mcp-server/
│   ├── server.ts                   # MCP server with all tools
│   ├── src/
│   │   ├── flights.ts              # 15 airports, 6 airlines
│   │   ├── hotels.ts               # 10 cities, 30 hotels
│   │   ├── stocks.ts               # 18 stocks, portfolios
│   │   └── kanban.ts               # Board templates
│   └── apps/
│       ├── flights-app.html        # Airline booking wizard
│       ├── hotels-app.html         # Hotel booking wizard
│       ├── trading-app.html        # Investment simulator
│       └── kanban-app.html         # Kanban board
└── README.md
```

## 关键技术

- **CopilotKit** (`@copilotkit/*`) - 支持 MCP Apps 的 AI chat interface
- **AG-UI MCP Apps Middleware** - 连接 MCP servers 与 CopilotKit
- **MCP SDK** (`@modelcontextprotocol/sdk`) - Model Context Protocol server
- **Vite** - 将每个 app 打包为单个自包含 HTML 文件

## 部署

该 demo 在 Railway 上部署了两个服务：

| Service    | URL                                               |
| ---------- | ------------------------------------------------- |
| Web App    | https://web-app-production-9af6.up.railway.app    |
| MCP Server | https://mcp-server-production-bbb4.up.railway.app |

生产环境中，将 `MCP_SERVER_URL` 环境变量设置为指向你已部署的 MCP server。
