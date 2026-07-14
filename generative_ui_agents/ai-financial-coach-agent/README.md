# AI Financial Coach Agent

这是一个多智能体财务教练，可分析你的预算、规划储蓄，并制定债务偿还策略，结果会在单独的报告标签页中渲染为交互式 UI cards。基于 Next.js，并使用 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui) 和 Google 的 [ADK](https://google.github.io/adk-docs/) 构建。

https://github.com/user-attachments/assets/edd4fa8d-ecc5-4b5d-90ff-27b21af5af94

**Gen UI 概念 — 工具渲染组件。** 顶层 coach 会将每一轮聊天路由到正确工具：根据自然语言更新你的财务档案（"my income is $8k"）、运行单个阶段（budget / savings / debt），或运行完整的 Budget→Savings→Debt 序列。每次工具调用都会向聊天中流式输出一个状态 pill，同时对应 card 会在报告标签页中生成。

## 前置条件

- Node.js 18+
- Python 3.12+
- Google Makersuite API Key（用于 ADK agent）（见 https://makersuite.google.com/app/apikey）
- 以下任一包管理器：
  - npm（默认）
  - [pnpm](https://pnpm.io/installation)
  - [yarn](https://classic.yarnpkg.com/lang/en/docs/install/)
  - [bun](https://bun.sh/)

## 开始使用

1. 安装依赖（npm，或 pnpm/yarn/bun）：

```bash
npm install
```

2. 为 ADK agent 安装 Python 依赖：

```bash
npm run install:agent
```

> **注意：** 这会在 `agent` 目录内自动设置 `.venv`（虚拟环境）。
>
> 如需手动激活虚拟环境，可以运行：
>
> ```bash
> source agent/.venv/bin/activate
> ```

3. 设置你的 Google API key：

```bash
export GOOGLE_API_KEY="your-google-api-key-here"
```

4. 启动开发服务器：

```bash
npm run dev
```

这会同时启动 UI 和智能体 servers。

## 可用脚本

以下脚本也可以使用你偏好的包管理器运行：

- `dev` - 以开发模式启动 UI 和智能体 servers
- `dev:debug` - 启动开发 servers 并启用 debug logging
- `dev:ui` - 仅启动 Next.js UI server
- `dev:agent` - 仅启动 ADK agent server
- `build` - 为生产环境构建 Next.js 应用
- `start` - 启动生产 server
- `install:agent` - 为智能体安装 Python 依赖

## 自定义

主 UI 组件位于 `src/app/page.tsx`。你可以：

- 修改主题颜色和样式
- 添加新的 frontend actions
- 自定义 CopilotKit sidebar 外观

## 📚 文档

- [ADK Documentation](https://google.github.io/adk-docs/) - 了解更多 ADK 及其功能
- [CopilotKit Documentation](https://docs.copilotkit.ai) - 探索 CopilotKit 的能力
- [Next.js Documentation](https://nextjs.org/docs) - 了解 Next.js 功能和 API
