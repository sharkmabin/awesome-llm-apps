# 🎮 使用 DeepSeek R1 的 AI 3D PyGame 可视化器

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-3d-pygame-visualizer-with-deepseek-r1)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

该项目通过 PyGame 代码生成器和带 browser use 的可视化器，展示 R1 的代码能力。系统使用 DeepSeek 进行推理，使用 OpenAI 进行代码提取，并使用浏览器自动化智能体在 Trinket.io 上可视化代码。

### 功能

- 从自然语言描述生成 PyGame 代码
- 使用 DeepSeek Reasoner 进行代码逻辑和解释
- 使用 OpenAI GPT-4o 提取干净代码
- 使用 browser agents 在 Trinket.io 上自动化代码可视化
- 提供精简的 Streamlit 界面
- 多智能体系统处理不同任务（导航、编码、执行、查看）

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_ai_agents/autonomous_game_playing_agent_apps/ai_3dpygame_r1
```

2. 安装所需依赖：
```bash
pip install -r requirements.txt
```

3. 获取你的 API Keys
- 注册 [DeepSeek](https://platform.deepseek.com/) 并获取 API key
- 注册 [OpenAI](https://platform.openai.com/) 并获取 API key
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

4. 运行 AI PyGame Visualizer
```bash
streamlit run ai_3dpygame_r1.py
```

5. Browser use 会自动打开你的 Web 浏览器，并导航到控制台输出中提供的 URL，以便与 PyGame generator 交互。

### 工作原理？

1. **查询处理：** 用户输入所需 PyGame 可视化的自然语言描述。
2. **代码生成：**
   - DeepSeek Reasoner 分析查询，并提供带代码的详细推理
   - OpenAI agent 从推理中提取干净、可执行代码
3. **可视化：**
   - Browser agents 自动化在 Trinket.io 上运行代码的过程
   - 多个专业智能体处理不同任务：
     - 导航到 Trinket.io
     - 代码输入
     - 执行
     - 可视化查看
4. **用户界面：** Streamlit 提供直观界面，用于输入查询、查看代码和管理可视化过程。
