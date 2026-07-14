# 📊 AI Data Analysis Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-data-analysis-agent)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个使用 Agno Agent 框架和 Openai 的 gpt-4o 模型构建的 AI 数据分析智能体。该智能体由 OpenAI 的语言模型和 DuckDB 高效数据处理能力驱动，帮助用户通过自然语言查询分析 csv、excel 文件，让不具备 SQL 专长的用户也能轻松进行数据分析。

## 功能

- 📤 **File Upload Support**：
  - 上传 CSV 和 Excel 文件
  - 自动检测数据类型并推断 schema
  - 支持多种文件格式

- 💬 **Natural Language Queries**：
  - 将自然语言问题转换为 SQL 查询
  - 即时获得关于数据的答案
  - 不需要 SQL 知识

- 🔍 **Advanced Analysis**：
  - 执行复杂数据聚合
  - 过滤并排序数据
  - 生成统计摘要
  - 创建数据可视化

- 🎯 **Interactive UI**：
  - 用户友好的 Streamlit 界面
  - 实时查询处理
  - 清晰展示结果

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/starter_ai_agents/ai_data_analysis_agent

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 从 [OpenAI Platform](https://platform.openai.com) 获取 OpenAI API key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

3. **运行应用**
   ```bash
   streamlit run ai_data_analyst.py
   ```

## 使用

1. 使用上面的命令启动应用
2. 在 Streamlit 侧边栏中提供你的 OpenAI API key
3. 通过 Streamlit 界面上传 CSV 或 Excel 文件
4. 用自然语言询问关于数据的问题
5. 查看结果和生成的可视化
