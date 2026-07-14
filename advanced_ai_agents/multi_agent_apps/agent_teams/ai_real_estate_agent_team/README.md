# 🏠 AI 房地产智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-real-estate-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个 AI SEO Audit Team。**

**AI Real Estate Agent Team** 是一个高级房产搜索与分析平台，由专业 AI 智能体和 Firecrawl 的 extract endpoint 驱动。该应用使用先进的 Web 抓取和 AI 搜索能力，提供全面的房地产洞察、市场分析和房产推荐。

## 功能

- **多智能体分析系统**
    - **Property Search Agent**：使用直接 Firecrawl 集成查找房产
    - **Market Analysis Agent**：提供简明市场趋势和社区洞察
    - **Property Valuation Agent**：给出简要房产估值和投资分析

- **多平台房产搜索**：
  - **Zillow**：拥有全面房源的最大房地产市场
  - **Realtor.com**：National Association of Realtors 官方网站
  - **Trulia**：专注社区的房地产搜索
  - **Homes.com**：综合房产搜索平台

- **高级房产分析**：
  - 提取详细房产信息（地址、价格、卧室数、浴室数、sqft）
  - 分析房产特征和设施
  - 房源 URL 和经纪人联系信息
  - 可点击房产链接，便于导航

- **全面市场洞察**：
  - 当前市场状况（买方/卖方市场）
  - 价格趋势和市场方向
  - 带关键洞察的社区分析
  - 投资潜力评估
  - 战略建议

- **顺序手动执行**：
  - 针对速度和可靠性优化
  - 智能体之间直接传递数据流
  - 手动协调以获得更好控制
  - 降低开销并提升性能

- **交互式 UI 功能**：
  - 实时跟踪智能体进度
  - 每个搜索阶段的进度指示器
  - 可下载分析报告
  - 用于性能监控的耗时信息

## 要求

该应用需要以下 Python 库：

- `agno`
- `streamlit`
- `firecrawl-py`
- `python-dotenv`
- `pydantic`

你还需要以下 API keys：
- **Cloud Version**：Google AI (Gemini) + Firecrawl
- **Local Version**：仅 Firecrawl（本地使用 Ollama）

## 如何运行

按照以下步骤设置并运行应用：

### **API Version (Gemini 2.5 Flash)**

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_real_estate_agent_team
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **设置你的 API keys**：
    - 从这里获取 Google AI API key：https://aistudio.google.com/app/apikey
    - 从 [Firecrawl website](https://firecrawl.dev) 获取 Firecrawl API key

4. **运行 Streamlit 应用**：
    ```bash
    streamlit run real_estate_agent_team.py
    ```

### **Local Version (Ollama)**

1. **安装 Ollama**：
   ```bash
   #Pull the model: make sure to have a device that has more than 16GB RAM to run this model locally!
   ollama pull gpt-oss:20b
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **设置你的 API key**：
    - 从 [Firecrawl website](https://firecrawl.dev) 获取 Firecrawl API key

4. **运行本地 Streamlit 应用**：
    ```bash
    streamlit run local_ai_real_estate_agent_team.py
    ```

## 使用方法

### **Cloud Version**

1. 在侧边栏输入你的 API keys：
   - Google AI API Key
   - Firecrawl API Key

2. 选择要搜索的房地产网站：
   - Zillow
   - Realtor.com
   - Trulia
   - Homes.com

3. 配置你的房产需求：
   - 位置（城市、州）
   - 预算范围
   - 房产详情（类型、卧室数、浴室数、sqft）
   - 特殊特征和时间线

4. 点击 "Start Property Analysis" 以生成：
   - 带详情的房源列表
   - 市场分析和趋势
   - 房产估值和推荐

### **Local Version**

1. 在侧边栏输入你的 Firecrawl API key
2. 确保 Ollama 正在运行 `gpt-oss:20b` 模型
3. 按照与云版本相同的房产配置步骤操作
4. 使用本地 AI 处理获得同样全面的分析

## 智能体工作流

### **Property Search Agent**
- 使用直接 Firecrawl 集成搜索房地产网站
- 聚焦匹配用户条件的房产
- 提取包含所有详情的结构化房产数据
- 使用可点击房源 URL 组织结果

### **Market Analysis Agent**
- **市场状况**：买方/卖方市场、价格趋势
- **关键社区**：房产所在区域的简要概览
- **投资前景**：关于投资潜力的 2-3 个关键点
- **格式**：每个章节控制在 100 词以内的简明要点

### **Property Valuation Agent**
- **价值评估**：公平价格、价格过高/过低分析
- **投资潜力**：High/Medium/Low，并附简要理由
- **关键建议**：每个房产一个可执行洞察
- **格式**：每个房产 50 词以内的简要评估

## 技术架构

### **数据源**：
- **Firecrawl Extract API**：结构化房产数据提取
- **Pydantic Schemas**：结构化数据校验和格式化

### **AI 框架**：
- **Cloud Version**：结合 Google Gemini 2.5 Flash 的 Agno Framework
- **Local Version**：结合 Ollama gpt-oss:20b 的 Agno Framework
- **Streamlit**：交互式 Web 应用界面

### **性能特性**：
- **顺序执行**：手动协调以获得最佳性能
- **进度跟踪**：实时更新分析进度
- **错误恢复**：优雅处理提取失败
- **直接集成**：绕过工具包装器以加快执行速度

## 文件结构

```
ai_real_estate_agent_team/
├── real_estate_agent_team.py           # API version (Google Gemini)
├── local_ai_real_estate_agent_team.py  # Local version (Ollama)
├── requirements.txt                    # Python dependencies
├── README.md                          # This documentation
└── .env                               # Environment variables (create this)
```

## API 要求

### **Cloud Version**

#### **Google AI API**
- **Model**：Gemini 2.5 Flash
- **Usage**：多智能体分析和房产洞察
- **Rate Limits**：适用标准 Google AI 速率限制

#### **Firecrawl API**
- **Endpoint**：用于结构化数据的 Extract API
- **Usage**：从房地产网站提取房源
- **Rate Limits**：Firecrawl 标准速率限制

### **Local Version**

#### **Firecrawl API**
- **Endpoint**：用于结构化数据的 Extract API
- **Usage**：从房地产网站提取房源
- **Rate Limits**：Firecrawl 标准速率限制

#### **Ollama (Local)**
- **Model**：gpt-oss:20b
- **Usage**：所有 AI 处理均在本地完成
- **Requirements**：建议约 16GB RAM
- **No API costs**：完全本地处理

