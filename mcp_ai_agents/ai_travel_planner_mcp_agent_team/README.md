## 🌍 MCP Travel Planner Agent Team

这是一个复杂的基于 Streamlit 的 AI 旅行规划应用，使用多个 MCP servers 和 Google Maps 集成来创建极其详细、个性化的旅行行程。该应用使用 Airbnb MCP 获取真实住宿数据，并使用自定义 Google Maps MCP 进行精确距离计算和位置服务。

## ✨ 功能

### 🤖 AI 驱动的旅行规划
- **Extremely Detailed Itineraries**：创建全面的逐日行程，包含具体时间、地址和费用
- **Distance Calculations**：使用 Google Maps MCP 计算所有地点之间的精确距离和旅行时间
- **Real-Time Accommodation Data**：集成 Airbnb MCP 获取当前价格和可订状态
- **Personalized Recommendations**：根据用户偏好和预算约束自定义行程

### 🏨 Airbnb MCP Integration
- **真实住宿列表**，包含当前价格和可订状态
- **房源详情**，包括设施、住客评价和预订可用性
- **预算友好的推荐**，按地点和偏好筛选
- **直接预订信息**，包含实时价格

### 🗺️ Google Maps MCP Integration
- 行程中所有地点之间的**精确距离计算**
- 用于交通规划的**旅行时间估算**
- 用于兴趣点和导航的**位置服务**
- 对所有推荐地点进行**地址验证**
- 带逐向导航的**交通优化**

### 🔍 Google Search Integration
- **当前天气预报**，包含详细穿衣建议
- **餐厅研究**，包含具体地址、价格范围和评价
- **景点详情**，包括开放时间、票价和最佳参观时间
- **本地洞察**和文化信息
- **实用旅行提示**，包括货币兑换和安全信息

### 📅 其他功能
- **Calendar Export**：将行程下载为 .ics 文件，用于 Google Calendar、Apple Calendar 或 Outlook
- **Comprehensive Cost Breakdown**：对所有旅行组成部分进行详细预算分析
- **Buffer Time Planning**：在日程中包含交通时间和意外延误
- **Multiple Accommodation Options**：提供 3 个住宿选择，并标明距市中心的距离


## 设置

### 要求

1. **API Keys**（两者都必需）：
    - **OpenAI API Key**：从 [OpenAI Platform](https://platform.openai.com/api-keys) 获取 API key
    - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
    - **Google Maps API Key**：从 [Google Cloud Console](https://console.cloud.google.com/apis/credentials) 获取 API key

2. **Python 3.8+**：确保已安装 Python 3.8 或更高版本。

3. **MCP Servers**：应用会自动连接到：
    - **Airbnb MCP Server**：提供真实 Airbnb 列表和价格数据
    - **Custom Google Maps MCP**：支持精确距离计算和位置服务

### 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/mcp_ai_agents/ai_travel_planner_mcp_agent_team
   ```

2. 安装所需的 Python 包：
   ```bash
   pip install -r requirements.txt
   ```

### 运行应用

1. 启动 Streamlit 应用：
   ```bash
   streamlit run app.py
   ```

2. 在应用界面中：
   - 在侧边栏输入你的 **OpenAI API key**
   - 在侧边栏输入你的 **Google Maps API key**
   - 指定目的地、旅行时长、预算和偏好
   - 点击 "🎯 Generate Itinerary" 创建详细旅行计划

3. **可选**：将行程下载为日历文件 (.ics)，以导入 Google Calendar、Apple Calendar 或 Outlook

## 故障排查

### 常见问题与解决方案

- **"Error: [error message]"**：检查互联网连接和 API keys
  - 验证 OpenAI 和 Google Maps API keys 都已正确输入
  - 几分钟后重试 - MCP servers 可能暂时不可用

- **缺少距离信息**：Google Maps MCP 连接问题
  - 检查 Google Maps API key 是否有效
  - 确保 API key 具有 Maps API 所需权限
  - 尝试刷新页面并重新输入密钥

- **响应缓慢**：MCP servers 可能需要一些时间响应
  - 应用配置了 60 秒超时
  - 等待流程完成 - 详细行程需要时间生成

- **网络/防火墙问题**：一些企业网络可能会阻止 MCP 连接
  - 尝试切换网络
  - 如有必要使用 VPN
  - 如果 MCP servers 无法访问，应用会显示连接错误

### API Key 问题

- **OpenAI API Key**：确保你的 OpenAI 账号有额度且 key 有效
- **Google Maps API Key**：确保该 key 已启用 Maps API，并正确设置 billing

### 工具状态

应用会显示成功使用了哪些数据源：
- 🏨 **"Your travel itinerary is ready with Airbnb data!"** = Airbnb MCP 连接成功
- 📝 **"Used general knowledge for accommodation suggestions"** = Airbnb MCP 失败，使用通用知识作为 fallback

**该应用被设计为可靠运行！** 即使 MCP 连接失败，它也会使用可用工具和信息生成全面行程。

## 项目结构

```
├── app.py              # Main Streamlit application with MCP integration
├── requirements.txt    # Python dependencies
└── README.md          # This documentation
```

## 工作原理

AI Travel Planner Agent Team 使用复杂的多步骤流程来创建极其详细的旅行行程：

### 🤖 AI 智能体架构
- **GPT-4o Model**：以高级推理能力驱动智能旅行规划
- **Multi-MCP Integration**：结合 Airbnb 和 Google Maps MCP servers 获取实时数据
- **Google Search Tools**：提供当前天气、评价和本地洞察
- **Direct Response Generation**：无需追问澄清问题即可创建完整行程
