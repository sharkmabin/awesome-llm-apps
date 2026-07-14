# 🥸 AI Meme Generator Agent - Browser Use

AI Meme Generator Agent 是一个强大的浏览器自动化工具，使用 AI 智能体创建 meme。该应用结合多 LLM 能力和自动化浏览器交互，通过直接操作网站，基于文本提示词生成 meme。

## 功能

- **Multi-LLM Support**
  - Claude 3.5 Sonnet (Anthropic)
  - GPT-4o (OpenAI)
  - Deepseek v3 (Deepseek)
  - 通过 API key 验证自动切换模型

- **Browser Automation**：
  - 直接与 imgflip.com meme 模板交互
  - 自动搜索相关 meme 格式
  - 动态插入顶部/底部字幕文本
  - 从生成的 meme 中提取图片链接

- **Smart Generation Workflow**：
  - 从提示词中提取动作动词
  - 隐喻式模板匹配
  - 多步骤质量验证
  - 对失败生成进行自动重试

- **User-Friendly Interface**：
  - 模型配置侧边栏
  - API key 管理
  - 带可点击链接的直接 meme 预览
  - 响应式错误处理


所需 API keys：
- **Anthropic** (for Claude)
- **Deepseek**
- **OpenAI** (for GPT-4o)

## 如何运行

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd starter_ai_agents/ai_meme_generator_agent_browseruse
   ```
2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```
    如有需要，安装 `playwright`。
    ```bash
    python -m playwright install --with-deps
    ```
3. **运行 Streamlit 应用**：
    ```bash
    streamlit run ai_meme_generator_agent.py

    ```
