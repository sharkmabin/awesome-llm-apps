# 🌍 AQI 分析智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-aqi-analysis-agent)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**


AQI Analysis Agent 是一个强大的空气质量监测和健康建议工具，由 Firecrawl 和 Agno 的 AI Agent framework 驱动。该应用通过分析实时空气质量数据并提供个性化健康建议，帮助用户对户外活动做出明智决策。

## 功能

- **多智能体系统**
    - **AQI Analyzer**：获取并处理实时空气质量数据
    - **Health Recommendation Agent**：生成个性化健康建议

- **空气质量指标**：
  - 综合空气质量指数 (AQI)
  - 颗粒物（PM2.5 和 PM10）
  - 一氧化碳 (CO) 水平
  - 温度
  - 湿度
  - 风速

- **综合分析**：
  - 实时数据可视化
  - 健康影响评估
  - 活动安全建议
  - 户外活动最佳时间建议
  - 天气状况相关性

- **交互功能**：
  - 基于位置的分析
  - 医疗状况考虑
  - 针对活动的建议
  - 可下载报告
  - 用于快速测试的示例查询

## 如何运行

按以下步骤设置并运行应用：

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/ai_aqi_analysis_agent
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **设置你的 API keys**：
    - 从这里获取 OpenAI API key：https://platform.openai.com/api-keys
    - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
    - 从 [Firecrawl website](https://www.firecrawl.dev/app/api-keys) 获取 Firecrawl API key

4. **运行 Gradio 应用**：
    ```bash
    python ai_aqi_analysis_agent.py
    ```

5. **访问 Web 界面**：
    - 终端会显示两个 URL：
      - Local URL：`http://127.0.0.1:7860`（用于本地访问）
      - Public URL：`https://xxx-xxx-xxx.gradio.live`（用于临时公开访问）
    - 点击任一 URL，在浏览器中打开 Web 界面

## 使用方法

1. 在 API Configuration 区域输入你的 API keys
2. 输入位置详情：
   - 城市名称
   - 州（Union Territories/美国城市可选）
   - 国家
3. 提供个人信息：
   - 医疗状况（可选）
   - 计划的户外活动
4. 点击 "Analyze & Get Recommendations" 以接收：
   - 当前空气质量数据
   - 健康影响分析
   - 活动安全建议
5. 尝试示例查询以快速测试

## 备注

空气质量数据通过 Firecrawl 的 Web 抓取能力获取。由于缓存和速率限制，数据可能并不总是与网站上的实时值完全一致。若需要最准确的实时数据，建议直接查看源网站。
