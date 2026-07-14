# 🧬 自进化 AI 智能体

这是一个基于 [EvoAgentX](https://github.com/EvoAgentX/EvoAgentX) 构建的多智能体应用，可将单个自然语言目标转化为可运行程序。它会**自动生成多智能体工作流**，执行工作流生成代码，然后用第二个模型**验证并修复**代码，不需要手动连接智能体。

内置示例接收目标 *"Generate HTML code for a Tetris game that can be played in the browser"*，并写出一个可直接游玩的 `index.html`。

## ✨ 它展示了什么

- **自动工作流生成** — `WorkFlowGenerator` 根据纯英文目标设计智能体和步骤。
- **多智能体执行** — `AgentManager` + `WorkFlow` 实例化并运行生成的智能体。
- **跨模型代码验证** — 生成过程运行在 OpenAI `gpt-4o-mini` 上；单独的 Anthropic Claude pass 会验证并修复输出。
- **设计上自进化** — 工作流由系统自身构建和优化，而不是手写编码。

## 🛠️ 如何开始

1. **克隆仓库**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/ai_self_evolving_agent
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   pip install git+https://github.com/EvoAgentX/EvoAgentX.git
   ```

3. **设置你的 API keys**
   ```bash
   export OPENAI_API_KEY=<your-openai-api-key>
   export OPENAI_BASE_URL=https://rehdasu.cn/v1
   export ANTHROPIC_API_KEY=<your-anthropic-api-key>
   ```
   （或将它们放入此文件夹中的 `.env` 文件。）

4. **运行智能体**
   ```bash
   python ai_Self-Evolving_agent.py
   ```
   生成的游戏会写入 `examples/output/tetris_game/index.html`，在浏览器中打开即可游玩。

## 🔧 工作原理

1. 用自然语言**定义目标**（例如构建 Tetris game）。
2. **生成工作流** — `WorkFlowGenerator` 为该目标生成多智能体图。
3. **运行工作流** — `AgentManager` 构建智能体，`WorkFlow` 使用 `gpt-4o-mini` 执行它们。
4. **验证输出** — Claude model（通过 LiteLLM）会经由 `CodeVerification` 审查并修复生成代码。
5. **保存结果** — 提取最终代码并写入输出目录。

## 📚 了解更多

该示例由开源 **EvoAgentX** framework 驱动。有关文档、教程和额外优化器（TextGrad、AFlow、MIPRO），请参阅 [EvoAgentX repository](https://github.com/EvoAgentX/EvoAgentX)。
