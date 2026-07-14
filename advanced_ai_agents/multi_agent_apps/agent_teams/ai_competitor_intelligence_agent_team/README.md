# 🧲 AI 竞品情报智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-competitor-intelligence-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**


AI Competitor Intelligence Agent Team 是一个强大的竞品分析工具，由 Firecrawl 和 Agno 的 AI Agent framework 驱动。该应用通过从竞品网站提取结构化数据，并使用 AI 生成可执行洞察，帮助企业分析竞争对手。

## 功能

- **多智能体系统**
    - **Firecrawl Agent**：专注于抓取并总结竞品网站
    - **Analysis Agent**：生成详细竞品分析报告
    - **Comparison Agent**：创建竞品之间的结构化对比

- **竞品发现**：
  - 使用 Exa AI 通过 URL 匹配查找相似公司
  - 基于业务描述发现竞争对手
  - 自动提取相关竞品 URL

- **综合分析**：
  - 提供结构化分析报告，包括：
    - 市场缺口和机会
    - 竞争对手弱点
    - 推荐功能
    - 定价策略
    - 增长机会
    - 可执行建议

- **交互式分析**：用户可以输入公司 URL 或描述进行分析

## 要求

该应用需要以下 Python 库：

- `agno`
- `exa-py`
- `streamlit`
- `pandas`
- `firecrawl-py`

你还需要以下 API keys：
- OpenAI
- Firecrawl
- Exa

## 如何运行

按以下步骤设置并运行应用：

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_competitor_intelligence_agent_team
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **设置你的 API keys**：
    - 从这里获取 OpenAI API key：https://platform.openai.com/api-keys
    - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
    - 从 [Firecrawl website](https://www.firecrawl.dev/app/api-keys) 获取 Firecrawl API key
    - 从 [Exa website](https://dashboard.exa.ai/api-keys) 获取 Exa API key

4. **运行 Streamlit 应用**：
    ```bash
    streamlit run ai_competitor_analyser.py
    ```

## 使用方法

1. 在侧边栏输入你的 API keys
2. 输入以下任一内容：
   - 你的公司网站 URL
   - 你的公司描述
3. 点击 "Analyze Competitors" 生成：
   - 竞品对比表
   - 详细分析报告
   - 战略建议
