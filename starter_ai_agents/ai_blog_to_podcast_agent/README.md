## 📰 ➡️ 🎙️ Blog to Podcast Agent
这是一个基于 Streamlit 的应用，可让用户将任意博客文章转换为播客。该应用使用 OpenAI 的 GPT-4 模型进行摘要，使用 Firecrawl 抓取博客内容，并使用 ElevenLabs API 生成音频。用户只需输入博客 URL，应用就会基于该博客生成一期播客。

## 功能

- **Blog Scraping**：使用 Firecrawl API 抓取任意公开博客 URL 的完整内容。

- **Summary Generation**：使用 OpenAI GPT-4 创建有吸引力且简洁的博客摘要（2000 字符以内）。

- **Podcast Generation**：使用 ElevenLabs voice API 将摘要转换为音频播客。

- **API Key Integration**：需要 OpenAI、Firecrawl 和 ElevenLabs API keys 才能运行，并通过侧边栏安全输入。
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

## 设置

### 要求

1. **API Keys**：
    - **OpenAI API Key**：在 OpenAI 注册以获取 API key。

    - **ElevenLabs API Key**：从 ElevenLabs 获取你的 ElevenLabs API key。

    - **Firecrawl API Key**：从 Firecrawl 获取你的 Firecrawl API key。

2. **Python 3.8+**：确保已安装 Python 3.8 或更高版本。

### 安装
1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps
   cd starter_ai_agents/ai_blog_to_podcast_agent
   ```

2. 安装所需的 Python 包：
   ```bash
   pip install -r requirements.txt
   ```
### 运行应用

1. 启动 Streamlit 应用：
   ```bash
   streamlit run blog_to_podcast_agent.py
   ```

2. 在应用界面中：
    - 在侧边栏输入你的 OpenAI、ElevenLabs 和 Firecrawl API keys。

    - 输入你想转换的博客 URL。

    - 点击 "🎙️ Generate Podcast"。

    - 收听生成的播客或下载它。
