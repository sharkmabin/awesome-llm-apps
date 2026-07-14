# AI Deep Research Agent

这是一个深度研究助手，会进行规划、搜索网页、写入虚拟文件系统，并将每次工具调用渲染为 workspace pane 中的实时 card。基于 Next.js + LangGraph (Python)，并使用 [CopilotKit](https://github.com/CopilotKit/CopilotKit)、[Deep Agents](https://docs.copilotkit.ai/integrations/langgraph/deep-agents)、[AG-UI](https://github.com/ag-ui-protocol/ag-ui) 和 [Tavily](https://www.tavily.com/) 构建。

https://github.com/user-attachments/assets/68d5729f-91f9-4fd9-a579-cd1a8f4aad8d

**Gen UI 概念 — 带 sidecar workspace 的工具渲染组件。** Deep Agent 会发出四个工具：`write_todos`、`write_file`、`read_file` 和 `research`，每个工具都会在聊天中以内联状态 card 形式渲染，同时更新并行 workspace pane（plan、files、可展开工具结果）。本地 React state 通过 `useDefaultTool` 而不是 `useCoAgent` 镜像智能体文件系统，从而绕过 Python `Dict` ↔ TypeScript `Array` 的类型不匹配。

## 前置条件

- Node.js 18+
- Python 3.12+
- [OpenAI API Key](https://platform.openai.com/api-keys)
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- [Tavily API Key](https://app.tavily.com/home)
- [uv](https://docs.astral.sh/uv/)（或 pip）用于 Python deps

## 开始使用

1. 安装 Node 依赖：

```bash
npm install
```

2. 为智能体安装 Python 依赖：

```bash
cd agent
uv venv && source .venv/bin/activate
uv pip install -e .
cd ..
```

或使用 pip：

```bash
cd agent
python -m venv .venv && source .venv/bin/activate
pip install -e .
cd ..
```

3. 在根目录和 `agent/` 目录中都将 `.env.example` 复制为 `.env`，然后填入 `OPENAI_API_KEY` 和 `TAVILY_API_KEY`。

4. 启动智能体（终端 1）：

```bash
cd agent
uv run python main.py
```

5. 启动前端（终端 2）：

```bash
npm run dev
```

打开 [http://localhost:3000](http://localhost:3000)，让助手研究任意主题。

## 架构

```
[User asks research question]
        ↓
Next.js Frontend (CopilotChat + Workspace)
        ↓
CopilotKit Runtime → LangGraphHttpAgent
        ↓
Python Backend (FastAPI + AG-UI)
        ↓
Deep Agent (research_assistant)
    ├── write_todos        (planning, built-in)
    ├── write_file         (filesystem, built-in)
    ├── read_file          (filesystem, built-in)
    └── research(query)
            └── internal Deep Agent [thread-isolated]
                    └── internet_search (Tavily)
```

## 环境变量

| 变量                   | 必需 | 默认值                 | 描述                                         |
| -------------------------- | -------- | ----------------------- | --------------------------------------------------- |
| `OPENAI_API_KEY`           | 是      | -                       | [Get API key](https://platform.openai.com/api-keys) |
| `TAVILY_API_KEY`           | 是      | -                       | [Get API key](https://app.tavily.com/home)          |
| `OPENAI_MODEL`             | 否       | `gpt-5.5`               | 要使用的模型（`gpt-5.5`）                            |
| `LANGGRAPH_DEPLOYMENT_URL` | 否       | `http://localhost:8123` | 后端 URL                                         |
| `SERVER_HOST`              | 否       | `0.0.0.0`               | 后端 host                                        |
| `SERVER_PORT`              | 否       | `8123`                  | 后端 port                                        |

## 了解更多

- [Deep Agents documentation](https://docs.copilotkit.ai/integrations/langgraph/deep-agents)
- [Building Frontends for Deep Agents](https://www.copilotkit.ai/blog/how-to-build-a-frontend-for-langchain-deep-agents-with-copilotkit)
- [CopilotKit documentation](https://docs.copilotkit.ai)
- [Tavily documentation](https://docs.tavily.com/welcome)

## 许可证

适用上游许可证，见 [`CopilotKit/CopilotKit`](https://github.com/CopilotKit/CopilotKit)。
