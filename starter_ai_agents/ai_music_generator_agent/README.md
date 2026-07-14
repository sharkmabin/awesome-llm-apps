## ModelsLab Music Generator

这是一个基于 Streamlit 的应用，允许用户使用 ModelsLab API 和 OpenAI 的 GPT-4 模型生成音乐。用户可以输入描述想要生成音乐类型的提示词，应用会根据该提示生成 MP3 格式的音乐曲目。

## 功能

- **Generate Music**：输入用于生成音乐的详细提示词（类型、乐器、情绪等），应用会生成一段音乐曲目。
- **MP3 Output**：生成的音乐为 MP3 格式，可试听或下载。
- **User-Friendly Interface**：简洁清晰的 Streamlit UI，易于使用。
- **API Key Integration**：需要 OpenAI 和 ModelsLab API key 才能运行。API key 在侧边栏输入，用于身份验证。
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

## 设置

### 要求

1. **API Keys**：
   - **OpenAI API Key**：在 [OpenAI](https://platform.openai.com/api-keys) 注册以获取 API key。
   - **ModelsLab API Key**：在 [ModelsLab](https://modelslab.com/dashboard/api-keys) 注册以获取 API key。

2. **Python 3.8+**：确保已安装 Python 3.8 或更高版本。

### 安装
1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps
   cd starter_ai_agents/ai_models_lab_music_generator_agent
   ```

2. 安装所需的 Python 包：
   ```bash
   pip install -r requirements.txt
   ```
### 运行应用

1. 启动 Streamlit 应用：
   ```bash
   streamlit run models_lab_music_generator_agent.py
   ```

2. 在应用界面中：
   - 输入音乐生成提示词
   - 点击 "Generate Music"
   - 播放音乐并下载。
