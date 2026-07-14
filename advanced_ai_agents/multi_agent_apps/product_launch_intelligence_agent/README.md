# 🚀 AI 产品发布情报智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-multi-agent-product-launch-intelligence-app)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是面向 Go-To-Market (GTM) 和 Product-Marketing 团队的 **精简情报中心**。
该应用使用 **Streamlit + Agno (GPT-4o) + Firecrawl** 构建，可将分散的公共 Web 数据转化为简明、可执行的发布洞察。

## 协调团队中的 3 个专业智能体

| Tab | 你将获得 |
|-----|--------------|
| **Competitor Analysis Agent** | 基于证据拆解竞争对手最新发布，包括定位、差异化因素、定价线索和渠道组合 |
| **Market Sentiment Agent** | 汇总社交讨论和评论主题，并按 🚀 *positive* / ⚠️ *negative* 驱动因素拆分 |
| **Launch Metrics Agent** | 公开可得 KPI，包括采用量、媒体报道和定性 "buzz" 信号 |

额外亮点：

* 🔑 **侧边栏 key 输入** – 安全输入 OpenAI 和 Firecrawl keys (type="password")
* 🧠 **协调式多智能体团队** – 三个专家智能体协作，提供更丰富洞察
  * 🔍 Product Launch Analyst (GTM strategist)
  * 💬 Market Sentiment Specialist (consumer-perception guru)
  * 📈 Launch Metrics Specialist (performance analyst)
* ⚡ **快捷操作** – 按 **J/K/L** 即可触发三种分析，无需操作 UI
* 📑 **自动格式化 Markdown 报告** – 先给出要点摘要，再展开深入分析
* 🛠️ **来源部分** – 每份报告末尾都会列出被抓取或搜索过的 URL

## 🛠️ 技术栈

| 层 | 详情 |
|-------|---------|
| Data | **Firecrawl** async search + crawl API |
| Agents | **Agno Team** (GPT-4o) with FirecrawlTools |
| UI | **Streamlit** 宽布局、tabbed 工作流 |
| LLM | **OpenAI GPT-4o** |

## 🚀 快速开始

1. **克隆**仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/product_launch_intelligence_agent
```

2. **安装**依赖

```bash
pip install -r requirements.txt
```

3. **提供 API keys**（任选一种方式）

   • **环境变量** – 创建 `.env` 文件：
   ```ini
   OPENAI_API_KEY=sk-************************
   OPENAI_BASE_URL=https://rehdasu.cn/v1
   FIRECRAWL_API_KEY=fc-************************
   ```
   • **应用内侧边栏** – 将 keys 粘贴到安全文本输入框

4. **运行应用**

```bash
streamlit run product_launch_intelligence_agent.py
```

5. **浏览** <http://localhost:8501> – 你应该会看到三个分析 tabs。

## 🕹️ 使用应用

1. 在侧边栏输入 **API keys**（或确保它们已存在于你的环境中）。
2. 在主输入框中输入 **company / product / hashtag**。
3. 选择一个 tab，并点击对应的 **Analyze** 按钮；协调团队工作时会出现 spinner。
4. 查看两部分分析：
   * 关键发现的项目符号列表
   * 展开的富格式报告（表格、call-outs、建议）

## 🤖 协调团队如何工作

该应用采用 **协调团队方式**，由三个专业智能体协作：

- **Product Launch Analyst**：评估竞争定位、发布策略、优势和弱点
- **Market Sentiment Specialist**：分析社交媒体情绪、客户反馈和品牌感知
- **Launch Metrics Specialist**：跟踪 KPIs、采用率、媒体报道和表现指标

团队会根据请求的分析类型进行协调，确保最合适的智能体处理每项任务，同时在所有分析类型中保持一致性和全面覆盖。
