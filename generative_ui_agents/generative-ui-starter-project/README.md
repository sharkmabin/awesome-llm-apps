# Generative UI Starter Project

这是一个聊天驱动的 kanban board，你和智能体可以共同处理同一份任务列表。基于 Next.js，并使用 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui) 和 [LangGraph](https://www.langchain.com/langgraph) 构建。它也可作为通过 [A2UI](https://a2ui.org/specification/) 构建声明式 gen UI 的 starter（包含 flight-search 示例）。

**Gen UI 概念 — 共享智能体状态。** board（To Do / Done 列）存在于智能体中，并通过 `useAgent()` 与 React 双向同步。智能体通过工具调用移动 cards；你则在 UI 中点击、编辑和重新排序。双方观察并响应同一份状态，没有独立 frontend store，也不需要手动同步。

https://github.com/user-attachments/assets/47761912-d46a-4fb3-b9bd-cb41ddd02e34

## 前置条件

- Node.js 18+
- Python 3.8+
- [uv](https://docs.astral.sh/uv/)（Python package manager）
- 以下任一包管理器：
  - npm（默认）
  - [pnpm](https://pnpm.io/installation)
  - [yarn](https://classic.yarnpkg.com/lang/en/docs/install/)
  - [bun](https://bun.sh/)
- OpenAI API Key（用于 LangGraph agent）

## 开始使用

1. 安装依赖（npm，或 pnpm/yarn/bun）：

```bash
npm install
```

这也会通过 `uv sync` 安装 Python 智能体依赖。

2. 设置环境变量：

```bash
cp .env.example .env
```

然后编辑 `.env` 文件并添加你的 OpenAI API key：

```bash
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_BASE_URL=https://rehdasu.cn/v1
```

3. 启动开发服务器：

```bash
npm run dev
```

这会同时启动 UI 和智能体 servers。

## 可用脚本

以下脚本也可以使用你偏好的包管理器运行：

- `dev` - 以开发模式启动 UI 和智能体 servers
- `dev:debug` - 启动开发 servers 并启用 debug logging
- `dev:ui` - 仅启动 Next.js UI server
- `dev:agent` - 仅启动 LangGraph agent server
- `build` - 为生产环境构建 Next.js 应用
- `start` - 启动生产 server
- `install:agent` - 为智能体安装 Python 依赖

## 项目结构

```
├── src/                         # Next.js frontend source
│   ├── app/
│   │   ├── page.tsx             # Main page
│   │   └── api/copilotkit/      # CopilotKit API route
│   ├── components/
│   │   ├── example-canvas/      # Todo list UI
│   │   ├── example-layout/      # Layout: chat + canvas side-by-side
│   │   └── generative-ui/       # Example generative UI components
│   └── hooks/
├── agent/                       # LangGraph Python agent
│   ├── main.py                  # Agent entry point
│   └── src/
│       ├── todos.py             # Todo tools and state schema
│       └── query.py             # Example data query tool
├── scripts/                     # Agent setup and run scripts
│   ├── setup-agent.sh / .bat
│   └── run-agent.sh / .bat
├── public/                      # Static assets
├── next.config.ts
├── tsconfig.json
└── package.json
```

## A2UI — Agent-to-User Interface

这个 starter 包含 [A2UI](https://a2ui.org/specification/) 支持，允许智能体以声明式方式生成丰富、可交互的 UI surfaces。智能体不是返回纯文本，而是发送它想渲染的 UI 的 JSON 描述，前端再将其转换为真实组件。

### 工作原理

A2UI 使用三个概念：

1. **Catalog** — 一组组件定义（schema），与 React renderers 配对。通过 `layout.tsx` 中的 `<CopilotKitProvider a2ui={{ catalog: demonstrationCatalog }}>` 注册一次。
2. **Surface** — 一个已渲染的 UI 实例。智能体创建 surface、设置其组件，并将数据绑定到它。
3. **Operations** — 智能体从工具返回 `a2ui.render(operations=[...])`，middleware 会将其流式传输到前端。

### 两种模式

| 模式            | 描述                                                                   | 智能体工具       | 前端                                    |
| ------------------ | ----------------------------------------------------------------------------- | ---------------- | ------------------------------------------- |
| **Fixed schema**   | 预定义组件布局。每次调用只改变数据。           | `search_flights` | Schema in `a2ui/schemas/flight_schema.json` |
| **Dynamic schema** | 第二个 LLM 根据对话同时生成组件和数据。 | `generate_a2ui`  | Components decided at runtime               |

两种模式在前端使用相同 catalog，区别在于组件树来自哪里。

### 关键文件

| 用途                              | 路径                                               |
| ------------------------------------ | -------------------------------------------------- |
| Catalog definitions（Zod schemas）    | `src/app/declarative-generative-ui/definitions.ts` |
| Catalog renderers（React components） | `src/app/declarative-generative-ui/renderers.tsx`  |
| Catalog registration                 | `src/app/layout.tsx`                               |
| Fixed-schema agent tool              | `agent/src/a2ui_fixed_schema.py`                   |
| Dynamic-schema agent tool            | `agent/src/a2ui_dynamic_schema.py`                 |
| Flight schema JSON                   | `agent/src/a2ui/schemas/flight_schema.json`        |
| Showcase config                      | `showcase.json`                                    |

### 添加自定义组件

1. 在 `definitions.ts` 中**定义**组件 schema：

   ```typescript
   MyWidget: {
     description: "A brief description for the agent.",
     props: z.object({ title: z.string(), value: z.number() }),
   },
   ```

2. 在 `renderers.tsx` 中**渲染**它：

   ```typescript
   MyWidget: ({ props }) => (
     <div>{props.title}: {props.value}</div>
   ),
   ```

   Renderers 会根据 definitions 进行类型检查；如果 props 不匹配，TypeScript 会报错。

3. 从智能体中**使用它**。该组件会自动对 fixed-schema templates 和 dynamic-schema LLM 可用。

### 添加新的 fixed-schema 工具

1. 在 `agent/src/a2ui/schemas/` 中创建描述组件树的 JSON schema 文件。
2. 创建一个 Python 工具，使用 `a2ui.load_schema()` 加载 schema，并用你的数据返回 `a2ui.render(operations=[...])`。模式请参考 `a2ui_fixed_schema.py`。

### Showcase 模式

`showcase.json` 控制哪些 suggestion pills 会被视觉高亮。设置 `"showcase": "a2ui"` 可高亮 A2UI demos，或设置 `"showcase": "default"` 表示不高亮。通过 `npx copilotkit create --framework a2ui` 脚手架创建时会自动配置。

### 延伸阅读

- [A2UI Specification](https://a2ui.org/specification/)
- [CopilotKit A2UI Documentation](https://docs.copilotkit.ai)

## 文档

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/) - 了解更多 LangGraph 及其功能
- [CopilotKit Documentation](https://docs.copilotkit.ai) - 探索 CopilotKit 的能力
