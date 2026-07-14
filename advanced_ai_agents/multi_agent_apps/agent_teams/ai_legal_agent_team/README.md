# 👨‍⚖️ AI 法律智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-legal-team-run-by-ai-agents)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个 Streamlit 应用，使用多个 AI 智能体模拟全服务法律团队，用于分析法律文档并提供全面法律洞察。每个智能体代表不同的法律专家角色，从研究、合同分析到战略规划，共同提供深入的法律分析和建议。

## 功能

- **专业法律 AI 智能体团队**
  - **Legal Researcher**：配备 DuckDuckGo 搜索工具，用于查找并引用相关法律案件和判例。提供带来源的详细研究摘要，并引用上传文档中的具体章节。

  - **Contract Analyst**：专注于全面合同审查，识别关键条款、义务和潜在问题。引用文档中的具体条款进行详细分析。

  - **Legal Strategist**：专注于制定全面法律策略，在同时考虑风险和机会的基础上提供可执行建议。

  - **Team Lead**：协调团队成员之间的分析，确保回复全面、建议来源可靠，并引用文档具体部分。作为三个智能体的 Agent Team 协调者。

- **文档分析类型**
  - 合同审查 - 由 Contract Analyst 完成
  - 法律研究 - 由 Legal Researcher 完成
  - 风险评估 - 由 Legal Strategist、Contract Analyst 完成
  - 合规检查 - 由 Legal Strategist、Legal Researcher、Contract Analyst 完成
  - 自定义查询 - 由 Agent Team 完成，包括 Legal Researcher、Legal Strategist、Contract Analyst

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 从 [OpenAI Platform](https://platform.openai.com) 获取 OpenAI API key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   - 从 [Qdrant Cloud](https://cloud.qdrant.io) 获取 Qdrant API key 和 URL

3. **运行应用**
   ```bash
   streamlit run legal_agent_team.py
   ```
4. **使用界面**
   - 输入 API 凭据
   - 上传法律文档 (PDF)
   - 选择分析类型
   - 如有需要，添加自定义查询
   - 查看分析结果

## 备注

- 仅支持 PDF 文档
- 使用 GPT-4o 进行分析
- 使用 text-embedding-3-small 生成 embeddings
- 需要稳定的互联网连接
- API 使用会产生成本
