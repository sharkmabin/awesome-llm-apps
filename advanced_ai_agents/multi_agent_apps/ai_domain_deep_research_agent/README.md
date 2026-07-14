# 🔍 AI 领域深度研究智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-domain-deep-research-agent)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个使用 Agno Agent framework、Together AI 的 Qwen model 和 Composio tools 构建的高级 AI 研究智能体。该智能体通过生成研究问题、经由多个搜索引擎寻找答案，并结合 Google Docs 集成编写专业报告，帮助用户对任意主题开展全面研究。

## 功能

- 🧠 **智能问题生成**：

  - 自动生成 5 个关于你主题的具体研究问题
  - 根据你指定的领域定制问题
  - 专注生成 yes/no 问题，以获得清晰研究结果
- 🔎 **多源研究**：

  - 使用 Tavily Search 获取全面 Web 结果
  - 利用 Perplexity AI 进行更深入分析
  - 结合多个来源进行彻底研究
- 📊 **专业报告生成**：

  - 将研究发现编写成 McKinsey 风格报告
  - 使用执行摘要、分析和结论组织内容
  - 创建包含完整报告的 Google Doc
- 🖥️ **用户友好界面**：

  - 清晰的 Streamlit UI 和直观工作流
  - 实时进度跟踪
  - 可展开区域用于查看详细结果

## 如何运行

1. **设置环境**

   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_domain_deep_research_agent

   # Install dependencies
   pip install -r requirements.txt

   composio add googledocs
   composio add perplexityai
   ```
2. **配置 API Keys**

   - 从 [Together AI](https://together.ai) 获取 Together AI API key
   - 从 [Composio](https://composio.ai) 获取 Composio API key
   - 将它们添加到 `.env` 文件，或在应用侧边栏中输入
3. **运行应用**

   ```bash
   streamlit run ai_domain_deep_research_agent.py
   ```

## 使用方法

1. 使用上面的命令启动应用
2. 在侧边栏输入你的 Together AI 和 Composio API keys
3. 在主界面输入你的研究主题和领域
4. 点击 "Generate Research Questions" 创建具体问题
5. 审查问题并点击 "Start Research" 开始研究流程
6. 研究完成后，点击 "Compile Final Report" 生成专业报告
7. 在应用中查看报告，并在 Google Docs 中访问

## 技术细节

- **Agno Framework**：用于创建和编排 AI 智能体
- **Together AI**：提供 Qwen 3 235B model，用于高级语言处理
- **Composio Tools**：集成搜索引擎和 Google Docs 功能
- **Streamlit**：为用户界面提供交互元素

## 示例使用场景

- **学术研究**：快速收集跨不同学科的学术主题信息
- **市场分析**：研究市场趋势、竞争对手和行业发展
- **政策研究**：分析政策影响和历史背景
- **技术评估**：研究新兴技术及其潜在影响

## 依赖

- agno
- composio_agno
- streamlit
- python-dotenv

## 许可证

本项目是 awesome-llm-apps collection 的一部分，并基于 MIT License 提供。
