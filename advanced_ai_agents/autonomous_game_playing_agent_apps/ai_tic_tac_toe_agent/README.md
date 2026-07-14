# 🎮 Agent X vs Agent O：井字棋游戏

这是一个交互式 Tic-Tac-Toe 游戏，两个由不同语言模型驱动的 AI 智能体相互对战，基于 Agno Agent Framework 构建，并使用 Streamlit 作为 UI。

该示例展示如何构建一个 AI 智能体相互竞争的交互式 Tic Tac Toe 游戏。该应用展示如何：
- 在回合制游戏中协调多个 AI 智能体
- 为不同玩家使用不同语言模型
- 使用 Streamlit 创建交互式 Web 界面
- 处理游戏状态和走法验证
- 显示实时游戏进度和走法历史

## 功能
- 支持多个 AI models（GPT-4、Claude、Gemini 等）
- 实时游戏可视化
- 带棋盘状态的走法历史跟踪
- 交互式玩家选择
- 游戏状态管理
- 走法验证和协调

## 如何运行？

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/autonomous_game_playing_agent_apps/ai_tic_tac_toe_agent

   # Install dependencies
   pip install -r requirements.txt
   ```

### 2. 安装依赖

```shell
pip install -r requirements.txt
```

### 3. 设置 API Keys

该游戏支持多个 AI models。请在此目录创建 `.env` 文件并添加你的 API keys：

1. **创建 `.env` 文件：**
   ```bash
   # In the ai_tic_tac_toe_agent directory
   touch .env
   ```

2. **将你的 API keys 添加到 `.env` 文件：**
   ```env
   # Required for OpenAI models (gpt-4o, o3-mini)
   OPENAI_API_KEY=your_actual_openai_api_key_here
   OPENAI_BASE_URL=https://rehdasu.cn/v1

   # Optional - for additional models
   ANTHROPIC_API_KEY=your_actual_anthropic_api_key_here  # For Claude models
   GOOGLE_API_KEY=your_actual_google_api_key_here        # For Gemini models
   GROQ_API_KEY=your_actual_groq_api_key_here           # For Groq models
   ```

   > **注意：** 请将占位值替换为你的真实 API keys。如果缺少必需 keys，应用会显示有帮助的错误消息。

### 4. 运行游戏

```shell
streamlit run app.py
```

- 打开 [localhost:8501](http://localhost:8501) 查看游戏界面

## 工作原理

游戏由三个智能体组成：

1. **Master Agent (Referee)**
   - 协调游戏
   - 验证走法
   - 维护游戏状态
   - 判断游戏结果

2. **Two Player Agents**
   - 进行策略性落子
   - 分析棋盘状态
   - 遵守游戏规则
   - 响应对手走法

## 可用模型

该游戏支持多种 AI models：
- GPT-4o (OpenAI)
- GPT-o3-mini (OpenAI)
- Gemini (Google)
- Llama 3 (Groq)
- Claude (Anthropic)

## 游戏功能

1. **交互式棋盘**
   - 实时更新
   - 可视化走法跟踪
   - 清晰游戏状态显示

2. **走法历史**
   - 详细走法跟踪
   - 棋盘状态可视化
   - 玩家行动时间线

3. **游戏控制**
   - 开始/暂停游戏
   - 重置棋盘
   - 选择 AI models
   - 查看游戏历史

4. **表现分析**
   - 走法耗时
   - 策略跟踪
   - 游戏统计
