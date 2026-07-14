# 🔥 使用 Firecrawl FIRE-1 Agent 的 AI 创业公司洞察

这是一个高级 Web 提取和分析工具，使用 Firecrawl 的 FIRE-1 agent + extract v1 endpoint 以及 Agno Agent framework 构建，可即时获取新创业公司的详情。该应用会自动从创业公司网站提取结构化数据，并提供 AI 驱动的商业分析，让你无需手动研究即可轻松获得公司洞察。

## 功能

- 🌐 **智能 Web 提取**：

  - 从任意公司网站提取结构化数据
  - 自动识别公司信息、使命和产品特性
  - 按顺序处理多个网站
- 🔍 **高级 Web 导航**：

  - 与按钮、链接和动态元素交互
  - 处理分页和多步骤流程
  - 跨多个页面访问信息
- 🧠 **AI 商业分析**：

  - 为提取的公司数据生成有洞察力的摘要
  - 识别独特价值主张和市场机会
  - 提供可执行商业情报
- 📊 **结构化数据输出**：

  - 用一致 JSON schema 组织信息
  - 提取公司名称、描述、使命和产品特性
  - 标准化输出以便进一步处理
- 🎯 **交互式 UI**：

  - 用户友好的 Streamlit 界面
  - 并行处理多个 URLs
  - 清晰展示提取数据和分析

## 如何运行

1. **设置环境**

   ```bash
   # Clone the repository

   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_startup_insight_fire1_agent
   ```

   # Install dependencies


   ```
   pip install -r requirements.txt

   ```
2. **配置 API Keys**

   - 从 [Firecrawl](https://firecrawl.dev) 获取 Firecrawl API key
   - 从 [OpenAI Platform](https://platform.openai.com) 获取 OpenAI API key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
3. **运行应用**

   ```bash
   streamlit run ai_startup_insight_fire1_agent.py
   ```

## 使用方法

1. 使用上面的命令启动应用
2. 在侧边栏提供你的 Firecrawl 和 OpenAI API keys
3. 在文本区域输入一个或多个公司网站 URLs（每行一个）
4. 点击 "🚀 Start Analysis" 开始提取和分析流程
5. 在 tabbed interface 中查看每个网站的结构化数据和 AI 分析

## 可尝试的示例网站

- https://www.spurtest.com
- https://cluely.com
- https://www.harvey.ai

## 使用的技术

- **Firecrawl FIRE-1**：高级 Web 提取智能体
- **Agno Agent Framework**：用于 AI 分析能力
- **OpenAI GPT Models**：用于生成商业洞察
- **Streamlit**：用于交互式 Web 界面

## 要求

- Python 3.8+
- Firecrawl API key
- OpenAI API key
- 用于 Web 提取的互联网连接
