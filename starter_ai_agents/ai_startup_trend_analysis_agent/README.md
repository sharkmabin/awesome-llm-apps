## 📈 AI Startup Trend Analysis Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-startup-trend-analysis-agent-using-claude-3-5-sonnet)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

AI Startup Trend Analysis Agent 是面向早期创业者的工具，可通过识别特定行业中的新兴趋势、潜在市场空白和增长机会，生成可执行的洞察。创业者可以使用这些数据驱动的洞察来验证想法、发现市场机会，并为创业项目做出更明智的决策。它结合 Newspaper4k 和 DuckDuckGo 扫描并分析创业相关文章和市场数据。借助 Claude 3.5 Sonnet，它会处理这些信息以提取新兴模式，帮助创业者识别有前景的创业机会。


### 功能
- **User Prompt**：创业者可以输入感兴趣的具体创业领域或技术进行研究。
- **News Collection**：该智能体使用 DuckDuckGo 收集最新创业新闻、融资轮次和市场分析。
- **Summary Generation**：使用 Newspaper4k 为已验证的信息生成简明摘要。
- **Trend Analysis**：系统会在分析的报道中识别创业融资、技术采用和市场机会方面的新兴模式。
- **Streamlit UI**：应用提供基于 Streamlit 构建的友好界面，便于交互。

### 如何开始
1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/starter_ai_agents/ai_startup_trend_analysis_agent
   ```

2. **创建并激活虚拟环境**：
   ```bash
   # For macOS/Linux
   python -m venv venv
   source venv/bin/activate

   # For Windows
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **安装所需包**：
   ```bash
   pip install -r requirements.txt
   ```

4. **运行应用**：
   ```bash
   streamlit run startup_trends_agent.py
   ```
### 重要说明
- 系统专门使用 Claude 的 API 进行高级语言处理。你可以从 [Anthropic's website](https://www.anthropic.com/api) 获取 Anthropic API key。

