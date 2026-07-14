# AI 心理健康智能体团队 🧠

AI Mental Wellbeing Agent Team 是一个支持性的心理健康评估和指导系统，由 [AG2](https://github.com/ag2ai/ag2?tab=readme-ov-file)（原 AutoGen）的 AI Agent framework 驱动。该应用通过协调专业 AI 智能体提供个性化心理健康支持，每个智能体都会基于情绪状态、压力水平、睡眠模式和当前症状等用户输入，关注心理健康护理的不同方面。本项目基于 AG2 的新 swarm 功能，并通过 initiate_swarm_chat() 方法运行。

## 功能

- **专业心理健康支持团队**
    - 🧠 **Assessment Agent**：以临床精确性和同理心分析情绪状态和心理需求
    - 🎯 **Action Agent**：创建即时行动计划，并将用户连接到合适资源
    - 🔄 **Follow-up Agent**：设计长期支持策略和预防计划

- **综合心理健康支持**：
  - 详细心理评估
  - 即时应对策略
  - 资源推荐
  - 长期支持规划
  - 危机预防策略
  - 进度监测系统

- **可自定义输入参数**：
  - 当前情绪状态
  - 睡眠模式
  - 压力水平
  - 支持系统信息
  - 近期生活变化
  - 当前症状

- **交互式结果**：
   - 实时评估摘要
   - 可展开区域中的详细建议
   - 清晰行动步骤和资源
   - 长期支持策略

## 如何运行

按以下步骤设置并运行应用：

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/ai_mental_wellbeing_agent
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

3. **创建环境文件**：
   在项目目录中创建 `.env` 文件：
   ```bash
   echo "AUTOGEN_USE_DOCKER=0" > .env
   ```
   这会禁用 AutoGen 中代码执行对 Docker 的要求。

4. **设置 OpenAI API Key**：
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - 从 [OpenAI's platform](https://platform.openai.com) 获取 OpenAI API key
   - 运行时你会在应用侧边栏输入这个 key

5. **运行 Streamlit 应用**：
   ```bash
   streamlit run ai_mental_wellbeing_agent.py
   ```


## ⚠️ 重要提示

该应用是支持性工具，不能替代专业心理健康护理。如果你正在经历自伤想法或严重危机：

- 拨打 National Crisis Hotline：988
- 拨打 Emergency Services：911
- 立即寻求专业帮助
