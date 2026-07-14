# 使用 Google ADK 的 AI 财务教练智能体 💰

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-multi-agent-personal-finance-coach)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

**AI Financial Coach** 是一个由 Google 的 ADK (Agent Development Kit) 框架驱动的个性化财务顾问。该应用基于用户输入的收入、支出、债务和财务目标，提供全面的财务分析和建议。

## 功能

- **多智能体财务分析系统**
    - Budget Analysis Agent：分析支出模式并推荐优化方案
    - Savings Strategy Agent：创建个性化储蓄计划和应急基金策略
    - Debt Reduction Agent：使用 avalanche 和 snowball 方法制定优化债务偿还策略

- **支出分析**：
  - 支持 CSV 上传和手动支出录入
  - 基于日期、类别和金额跟踪进行 CSV 交易分析
  - 按类别可视化拆分支出
  - 自动支出分类和模式检测

- **储蓄建议**：
  - 应急基金规模和构建策略
  - 不同目标之间的自定义储蓄分配
  - 用于持续储蓄的实用自动化技巧
  - 进度跟踪和里程碑建议

- **债务管理**：
  - 通过利率优化处理多笔债务
  - 比较 avalanche 和 snowball 方法
  - 可视化债务还清时间线和利息节省分析
  - 可执行的减债建议

- **交互式可视化**：
  - 用于支出拆分的饼图
  - 用于收入与支出对比的柱状图
  - 债务对比图
  - 进度跟踪指标


## 如何运行

按以下步骤设置并运行应用：

1. **获取 API Key**：
   - 从 Google AI Studio 获取免费的 Gemini API Key：https://aistudio.google.com/apikey
   - 在项目根目录创建 `.env` 文件并添加你的 API key：
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

2. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/ai_financial_coach_agent/
   ```

3. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

4. **运行 Streamlit 应用**：
   ```bash
   streamlit run ai_financial_coach_agent.py
   ```

## CSV 文件格式

该应用接受包含以下必需列的 CSV 文件：
- `Date`：YYYY-MM-DD 格式的交易日期
- `Category`：支出类别
- `Amount`：交易金额（支持货币符号和逗号格式）

示例：
```csv
Date,Category,Amount
2024-01-01,Housing,1200.00
2024-01-02,Food,150.50
2024-01-03,Transportation,45.00
```

可以直接从应用侧边栏下载模板 CSV 文件。
