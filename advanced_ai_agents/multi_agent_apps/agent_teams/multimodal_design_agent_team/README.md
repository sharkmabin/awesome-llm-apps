# 多模态 AI 设计智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-multimodal-ai-agent-design-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个 Streamlit 应用，使用由 Google 的 Gemini model 驱动的专业 AI 智能体团队，提供全面设计分析。

该应用利用多个专业 AI 智能体，对你和竞争对手产品的 UI/UX 设计进行全面分析，结合视觉理解、用户体验评估和市场研究洞察。

## 功能

- **专业设计 AI 智能体团队**

   - 🎨 **Visual Design Agent**：评估设计元素、模式、配色方案、字体和视觉层级
   - 🔄 **UX Analysis Agent**：评估用户流程、交互模式、可用性和可访问性
   - 📊 **Market Analysis Agent**：提供市场洞察、竞品分析和定位建议

- **多种分析类型**：可从 Visual Design、UX 和 Market Analysis 中选择
- **对比分析**：上传竞品设计以获得对比洞察
- **可自定义关注区域**：选择特定方面进行详细分析
- **上下文感知**：提供额外上下文以获得更相关的洞察
- **实时处理**：通过进度指示器获得即时分析
- **结构化输出**：接收组织良好、可执行的洞察

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_design_agent_team

   # Create and activate virtual environment (optional)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **获取 API Key**
   - 访问 [Google AI Studio](https://aistudio.google.com/apikey)
   - 生成 API key

3. **运行应用**
   ```bash
   streamlit run design_agent_team.py
   ```

4. **使用应用**
   - 在侧边栏输入你的 Gemini API key
   - 上传设计文件（支持格式：JPG、JPEG、PNG）
   - 选择分析类型和关注区域
   - 如有需要，添加上下文
   - 点击 "Run Analysis" 获取洞察


## 技术栈

- **Frontend**：Streamlit
- **AI Model**：Google Gemini 2.0
- **Image Processing**：Pillow
- **Market Research**：DuckDuckGo Search API
- **Framework**：Phidata，用于智能体编排

## 获得最佳结果的建议

- 上传清晰、高分辨率图片
- 包含多个视图/屏幕以提供更好上下文
- 添加竞品设计用于对比分析
- 提供关于目标受众的具体上下文
