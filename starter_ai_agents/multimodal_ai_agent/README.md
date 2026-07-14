## 🧬 Multimodal AI Agent

这是一个使用 Google 的 Gemini 2.5 模型，将视频分析与网页搜索能力结合起来的 Streamlit 应用。该智能体可以分析上传的视频，并结合视觉理解与网页搜索来回答问题。

### 功能

- 使用 Gemini 2.5 Flash/Pro 进行视频分析
- 通过 DuckDuckGo 集成网页研究
- 支持多种视频格式（MP4、MOV、AVI）
- 实时视频处理
- 结合视觉与文本分析

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd starter_ai_agents/multimodal_ai_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 Google Gemini API Key

- 注册 [Google AI Studio account](https://aistudio.google.com/apikey) 并获取你的 API key。

4. 将 Gemini API Key 设置为环境变量

```bash
GOOGLE_API_KEY=your_api_key_here
```

5. 运行 Streamlit 应用
```bash
streamlit run multimodal_agent.py
```
