# 🖼️ Generative UI and Agentic Frontends

**会渲染 UI 的智能体，而不只是输出文本。**

Generative UI (Gen UI) 应用让 LLM 输出丰富、可交互的前端组件，而不是只输出普通聊天消息。模型决定*展示什么*，前端渲染真实组件，用户可以点击、编辑和回应，从而闭合推理与界面之间的循环。

本节收集了用于在常见技术栈上构建 Gen UI 应用的自包含模板：

- **AG-UI / CopilotKit** — 面向 React 应用的流式智能体 ↔ UI 协议
- **Vercel AI SDK** — `streamUI` / React Server Components 生成式 UI
- **LangChain / LangGraph UI** — 将结构化工具调用渲染为组件
- **Custom tool-call → component renderers** — 任意框架中的最小 DIY 模式
