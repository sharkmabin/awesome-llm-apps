# Multimodal Agentic RAG

这是一个使用 Gemini Embedding 2 和 Google ADK 构建的多模态 RAG app。添加文本、URL、PDF、图像、音频或视频；提出问题；然后获得带清晰引用、基于证据的答案。

UI 包含一个 3D embedding view，用于检查搜索空间。每个来源显示为一个点。当你提问时，查询会被投影到同一空间，并高亮被引用的来源。

![Architecture diagram](assets/multimodal-agentic-rag-architecture.png)

## 它能做什么

- 从本地 in-memory index 添加和移除多模态来源。
- 使用 Gemini Embedding 2 生成来源和查询 embeddings。
- 需要 `GOOGLE_API_KEY`；该 app 不使用本地向量或答案兜底。
- 基于已存储 embeddings 的 cosine similarity 检索证据。
- 运行 Google ADK agent，协调基于检索上下文的答案生成。
- 将引用与答案文本分开显示，避免 citation IDs 让响应显得杂乱。
- 将来源和查询向量投影到 3D PCA view 中以供检查。

## 架构

| 层 | 作用 |
| --- | --- |
| React + Vite frontend | 来源管理器、Q&A 面板、引用、trace 和 3D embedding view |
| FastAPI backend | 摄取、检索、answer API 和 embedding-space snapshots |
| `MultimodalRagStore` | In-memory source metadata、chunks、embeddings、search 和 PCA projection |
| Gemini Embedding 2 | 支持模态下的来源和查询 embeddings |
| Google ADK agent | 答案协调器，接收与 UI 中显示相同的 retrieval packet |

关键实现细节是：`/ask` 只执行一次检索，并将同一个 retrieval packet 传入 ADK answer flow。因此，答案和引用面板基于同一份排序后的证据。

## 项目结构

```text
rag_tutorials/multimodal_agentic_rag/
|-- README.md
|-- assets/
|   `-- multimodal-agentic-rag-architecture.png
|-- backend/
|   |-- app_state.py
|   |-- rag_store.py
|   |-- requirements.txt
|   |-- server.py
|   `-- agentic_rag_agent/
|       |-- __init__.py
|       `-- agent.py
`-- frontend/
    |-- index.html
    |-- package.json
    |-- src/
    |   |-- App.tsx
    |   |-- main.tsx
    |   `-- styles.css
    |-- tsconfig.json
    `-- vite.config.ts
```

## 本地运行

启动 backend：

```bash
cd rag_tutorials/multimodal_agentic_rag/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GOOGLE_API_KEY="your-google-ai-studio-key"
python server.py
```

backend 运行在：

```text
http://localhost:8897
```

在另一个终端启动 frontend：

```bash
cd rag_tutorials/multimodal_agentic_rag/frontend
npm install
npm run dev -- --port 5177
```

frontend 运行在：

```text
http://localhost:5177
```

如果 backend 使用了不同端口：

```bash
VITE_API_URL=http://localhost:8897 npm run dev -- --port 5177
```

## 试用

1. 打开 `http://localhost:5177`。
2. 添加文本、URL、PDF、图像、音频或视频来源。
3. 在 Q&A 面板中提问。
4. 查看答案和引用。
5. 在 embedding view 中检查来源点和查询点。

## API

| Method | Endpoint | 描述 |
| --- | --- | --- |
| `GET` | `/health` | Backend 状态、ADK 可用性、provider、dimensions 和来源数量 |
| `GET` | `/space` | 当前来源、投影点、event trail 和 projection metadata |
| `POST` | `/sources/text` | 添加文本来源 |
| `POST` | `/sources/url` | 获取并索引公开 URL |
| `POST` | `/sources/file` | 上传并索引 PDF、图像、音频或视频 |
| `DELETE` | `/sources/{source_id}` | 移除来源及其 chunks |
| `POST` | `/ask` | 检索证据、运行 ADK answer flow 并返回引用 |

## 说明

- 存储位于内存中。重启 backend 会重置 demo index。
- URL 摄取会阻止 localhost 和私有 IP 范围，除非设置 `ALLOW_PRIVATE_URLS=true`。
- 通过 Gemini File API 上传的媒体文件会在嵌入完成后清理。
- 阻塞式媒体处理运行在线程池中，因此不会占用 FastAPI event loop。
- 生产环境中，请将 in-memory store 替换为持久化存储，并添加身份验证、后台摄取、evals、可观测性和托管向量数据库。
