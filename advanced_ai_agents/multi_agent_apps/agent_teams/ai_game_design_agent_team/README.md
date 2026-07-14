# AI 游戏设计智能体团队 🎮

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-game-design-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

AI Game Design Agent Team 是一个协作式游戏设计系统，由 [AG2](https://github.com/ag2ai/ag2?tab=readme-ov-file)（原 AutoGen）的 AI Agent framework 驱动。该应用通过协调多个专业 AI 智能体来生成完整游戏概念，每个智能体都会根据游戏类型、目标受众、美术风格和技术要求等用户输入，专注于游戏设计的不同方面。本项目基于 AG2 的新 swarm 功能，并通过 initiate_chat() 方法运行。

## 功能

- **专业游戏设计智能体团队**

  - 🎭 **Story Agent**：专注叙事设计和世界观构建，包括角色发展、剧情弧线、对白写作和背景设定创建
  - 🎮 **Gameplay Agent**：关注游戏机制和系统设计，包括玩家成长、战斗系统、资源管理和平衡
  - 🎨 **Visuals Agent**：处理美术指导和音频设计，涵盖 UI/UX、角色/环境美术风格、音效和音乐创作
  - ⚙️ **Tech Agent**：提供技术架构和实现指导，包括引擎选择、优化策略、联网需求和开发路线图
  - 🎯 **Task Agent**：协调所有专业智能体，并确保不同游戏方面连贯整合

- **综合游戏设计输出**：

  - 详细叙事和世界观构建元素
  - 核心玩法机制和系统
  - 视觉和音频方向
  - 技术规格和需求
  - 开发时间线和预算考量
  - 团队产出的连贯游戏设计

- **可自定义输入参数**：

  - 游戏类型和目标受众
  - 美术风格和视觉偏好
  - 平台需求
  - 开发约束（时间、预算）
  - 核心机制和玩法特性

- **交互式结果**：
  - 快速展示每个智能体的游戏设计想法
  - 详细结果以可展开区域呈现，便于导航和参考

## 如何运行

按以下步骤设置并运行应用：

1. **克隆仓库**：

   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_game_design_agent_team
   ```

2. **安装依赖**：

   ```bash
   pip install -r requirements.txt
   ```

3. **设置 OpenAI API Key**：
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

   - 从 [OpenAI's platform](https://platform.openai.com) 获取 OpenAI API key
   - 运行时你会在应用侧边栏输入这个 key

4. **运行 Streamlit 应用**：
   ```bash
   streamlit run game_design_agent_team.py
   ```

## 使用方法

1. 在侧边栏输入你的 OpenAI API key
2. 填写游戏详情：
   - 背景氛围和设定
   - 游戏类型和目标受众
   - 视觉风格偏好
   - 技术需求
   - 开发约束
3. 点击 "Generate Game Concept"，接收来自所有智能体的综合设计文档
4. 在可展开区域中审查游戏设计各方面的输出
