## 💰 AI 个人财务规划师

这个 Streamlit 应用是一个 AI 驱动的个人财务规划师，使用 OpenAI GPT-4o 生成个性化财务计划。它自动化研究、规划，以及创建定制预算、投资策略和储蓄目标的过程，帮助你轻松掌控财务未来。

### 功能
- 设置你的财务目标，并提供当前财务状况详情
- 使用 GPT-4o 生成智能且个性化的财务建议
- 获得定制预算、投资计划和储蓄策略

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_personal_finance_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM provider）并获取 API key。

4. 获取你的 SerpAPI Key

- 注册 [SerpAPI account](https://serpapi.com/) 并获取 API key。

5. 运行 Streamlit 应用
```bash
streamlit run finance_agent.py
```