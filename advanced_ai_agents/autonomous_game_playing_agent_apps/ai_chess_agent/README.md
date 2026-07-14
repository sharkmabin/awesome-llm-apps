# ♜ Agent White vs Agent Black：国际象棋游戏

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-multi-agent-chess-game)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个高级国际象棋游戏系统，两个 AI 智能体在 Streamlit 应用中使用 Autogen 对弈。它内置稳健的走法验证和游戏状态管理。

## 功能

### 多智能体架构
- Player White：由 OpenAI 驱动的战略决策者
- Player Black：由 OpenAI 驱动的战术对手
- Board Proxy：用于走法合法性和游戏状态的验证智能体

### 安全和验证
- 稳健的走法验证系统
- 防止非法走法
- 实时棋盘状态监控
- 安全的游戏进程控制

### 策略玩法
- AI 驱动的位置评估
- 深度战术分析
- 动态策略适应
- 完整国际象棋规则实现


### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/autonomous_game_playing_agent_apps/ai_chess_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM provider）并获取 API key。

4. 运行 Streamlit 应用
```bash
streamlit run ai_chess_agent.py
```
