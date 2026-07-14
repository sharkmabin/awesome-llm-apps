# 🎬 Multimodal Video Moment Finder

<p align="center">
  <img src="assets/hero_banner.png" alt="Multimodal Video Moment Finder" width="700">
</p>

使用图片或文本查找视频中的任意时刻。拖入截图来找到它出现的位置，或用文字描述一个场景。纯视觉匹配，零转录。

由 **Gemini Embedding 2** 提供原生跨模态搜索能力。

## 工作原理

1. **上传视频** — 使用 ffmpeg 以 1fps 提取 frames
2. **嵌入每一帧** — 使用 `gemini-embedding-2-preview` 原生生成 embeddings
3. **按图片搜索** — 嵌入你的图片，并与所有 frames 计算 cosine similarity
4. **按文本搜索** — 嵌入你的描述，并与 frames 进行跨模态匹配
5. **跳转到该时刻** — 点击任意结果，在对应 timestamp 播放视频

无需 transcription。无需 captions。无需 OCR。embedding model 会直接理解视觉内容。

## 技术栈

- **Backend**: FastAPI + Gemini Embedding 2 + ChromaDB
- **Frontend**: Next.js (dark theme, split panel)
- **Frame extraction**: ffmpeg（1fps）
- **Frame descriptions**: Gemini 3 Flash
- **Models**: `gemini-embedding-2-preview` (embeddings), `gemini-3-flash-preview` (descriptions)

## 项目结构

```
advanced_llm_apps/multimodal_video_moment_finder/
├── backend/
│   ├── server.py           # FastAPI server with upload, search & video management endpoints
│   ├── video_store.py      # Video processing, frame extraction, embedding & ChromaDB storage
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── app/
│   │   ├── page.tsx        # Main UI — video upload, image/text search, result playback
│   │   ├── layout.tsx      # Root layout
│   │   └── globals.css     # Global styles
│   ├── package.json
│   ├── next.config.ts
│   └── tsconfig.json
└── README.md
```

## 设置

### 前置条件

- Python 3.10+
- Node.js 18+
- 已安装 ffmpeg（`brew install ffmpeg` 或 `apt install ffmpeg`）
- [Google AI API key](https://aistudio.google.com/apikey)

### Backend

```bash
cd advanced_llm_apps/multimodal_video_moment_finder/backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export GOOGLE_API_KEY="your-api-key"
python server.py
```

Backend 运行在 `http://localhost:8890`。

### Frontend

```bash
cd advanced_llm_apps/multimodal_video_moment_finder/frontend
npm install
echo 'NEXT_PUBLIC_API_URL=http://localhost:8890' > .env.local
npm run dev
```

Frontend 运行在 `http://localhost:3000`。

## 使用

1. 打开 `http://localhost:3000`
2. 上传视频（ffmpeg 支持的任意格式）
3. 等待 frame extraction 和 embedding（1 frame/second）
4. 搜索：
   - **Image**：拖入截图或照片，查找它出现的位置
   - **Text**：描述一个场景（"person on stage", "aerial view of city"）
5. 点击任意结果，跳转到视频中的对应时刻

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload-video` | 上传并索引视频 |
| POST | `/find-moment` | 按图片搜索（multipart form） |
| POST | `/find-moment-text` | 按文本描述搜索 |
| GET | `/videos` | 列出已索引视频 |
| DELETE | `/videos/{id}` | 删除视频 |
| GET | `/health` | 状态检查 |

## Architecture

<p align="center">
  <img src="assets/architecture_diagram.png" alt="Architecture Diagram" width="600">
</p>

## 关键洞察

Gemini Embedding 2 会原生地将图片和文本嵌入到同一个 vector space 中。这意味着你可以使用另一张图片或一段文本描述来搜索某个视觉时刻，而不需要任何中间 captioning 或 transcription 步骤。model 会直接理解 frame 中的内容。
