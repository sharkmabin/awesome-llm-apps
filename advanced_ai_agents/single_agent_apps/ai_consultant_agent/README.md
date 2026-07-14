# 🤝 使用 Google ADK 的 AI 咨询智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-consultant-agent-with-gemini-2-5-flash)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个由 Google Agent Development Kit 驱动的强大商业顾问，可结合实时 Web 研究，提供全面市场分析、战略规划和可执行商业建议。


## 功能

- **实时 Web 研究**：使用 Perplexity AI search 获取当前市场数据、趋势和竞品情报
- **市场分析**：利用 Web 搜索和 AI 洞察分析市场状况与机会
- **战略建议**：生成带时间线和实施计划的可执行商业策略
- **风险评估**：识别潜在风险并提供缓解策略
- **交互式 UI**：清晰的 Google ADK Web 界面，便于咨询
- **评估系统**：内置带 session 跟踪的评估和调试能力

## 工作原理

1. **输入阶段**：用户通过 ADK Web 界面提供商业问题或咨询请求
2. **研究阶段**：智能体使用 Perplexity AI 进行实时 Web 研究，收集当前市场数据
3. **分析阶段**：智能体使用市场分析工具处理查询并生成洞察
4. **策略阶段**：基于分析和 Web 研究生成战略建议
5. **综合阶段**：智能体将发现整合为带引用的综合咨询报告
6. **输出阶段**：呈现带时间线和实施步骤的可执行建议

## 要求

- Python 3.8+
- Google API key（用于 Gemini model）
- Perplexity API key（用于实时 Web 搜索）
- 所需 Python 包（见 `requirements.txt`）

## 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps
   ```

2. 安装所需包：
   ```bash
   pip install -r requirements.txt
   ```

## 使用方法

1. 设置你的 API keys：
   ```bash
   export GOOGLE_API_KEY=your-google-api-key
   export PERPLEXITY_API_KEY=your-perplexity-api-key
   ```

2. 启动 Google ADK Web 界面：
   ```bash
   adk web
   ```

3. 打开浏览器并访问 `http://localhost:8000`

4. 从可用智能体中选择 "AI Business Consultant"

5. 输入你的商业问题或咨询请求

6. 查看带实时 Web 数据和引用的综合分析与战略建议

7. 使用 Eval tab 保存并评估咨询 sessions

## 示例咨询主题

- "I want to launch a SaaS startup for small businesses"
- "Should I expand my retail business to e-commerce?"
- "What are the market opportunities in healthcare technology?"
- "How should I position my new fintech product?"
- "What are the risks of entering the renewable energy market?"

## 技术细节

该应用使用专业分析工具：

1. **Perplexity Search Tool**：使用 Perplexity AI 的 "sonar" model 进行实时 Web 研究，收集带引用的当前市场数据、竞争对手信息和行业趋势。

2. **Market Analysis Tool**：处理商业查询并生成市场洞察、竞品分析和机会识别。

3. **Strategic Recommendations Tool**：创建带优先级、时间线和实施路线图的可执行商业策略。

该智能体基于 Google ADK 的 LlmAgent framework 构建，使用 Gemini 2.5 Flash model，提供由实时 Web 研究支持的快速准确商业咨询能力。

## 评估和测试

该智能体包含内置评估功能：

- **Session Management**：跟踪咨询历史和进度
- **Test Case Creation**：将成功咨询保存为评估案例
- **Performance Metrics**：监控工具使用和响应质量
- **Custom Evaluation**：为特定业务需求配置指标
