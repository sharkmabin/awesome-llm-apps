## 🔍 AI 欺诈调查智能体

这是一个 AI 驱动的自主欺诈调查智能体，会将托育服务提供者许可记录与实体建筑数据交叉比对，以检测异常。该智能体使用公开数据，包括 Cook County 房产记录、Illinois DCFS 许可、Google Maps 和 Secretary of State，来发现实物证据与纸面资料不匹配的设施。

### 功能

- 按 ZIP code 搜索 Illinois DCFS 许可数据库中的提供者
- 将许可容量与 Cook County GIS records 中的实际建筑面积进行交叉比对
- 应用 IL 建筑规范计算最大合法托育容纳人数
- 分析 Google Street View 图像，验证设施是否看起来像真实托育中心
- 检查 Google Places 中的营业状态、评分，以及该地址是否显示为完全不同的业务
- 通过 Illinois Secretary of State 验证商业实体注册
- 发现跨提供者模式：共享所有者、地址集群、没有公开足迹的实体
- 实时叙述完整调查过程，智能体工作时可见推理过程

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_fraud_investigation_agent
```

2. 安装所需依赖

```bash
pip install -r requirements.txt
```

3. 获取你的 OpenRouter API Key

- 在 [openrouter.ai](https://openrouter.ai) 注册并创建 API key
- 免费层足以用于演示调查
- 默认模型：`anthropic/claude-sonnet-4.6`

4. 获取你的 Google Maps API Key（*可选，省略则跳过视觉分析*）

- 在 [console.cloud.google.com](https://console.cloud.google.com) 创建项目
- 启用：**Geocoding API**、**Places API**、**Street View Static API**
- 创建 API key，并将其限制为这三个 APIs

5. 运行 Streamlit 应用

```bash
streamlit run fraud_investigation_agent.py
```

### 工作原理？

AI Fraud Investigation Agent 使用 7 个专业工具，全部由公开数据源驱动：

- **Provider Search** — 查询 Illinois DCFS licensing portal，获取某个 ZIP code 中所有活跃提供者，并返回容量、许可类型和许可状态

- **Property Analysis** — 从 Cook County Assessor's open data 拉取建筑面积、地块大小、房产类别和建造年份（Socrata API，无需认证）

- **Capacity Calculation** — 应用 Illinois DCFS Part 407 建筑规范计算：`(building_sqft × 0.65) ÷ 35 = max legal children`。900 sq ft 建筑不能合法服务 50 名儿童，这是数学上不可能，而不是观点

- **Street View** — 捕获四个方向的 Google Street View 图像，检查该地址看起来是真实托育设施还是完全不同的东西

- **Places Info** — 查询 Google Places 中该地址当前列出的业务、经营状态、评分和近期评价

- **Business Registration** — 查询 Illinois Secretary of State，验证提供者是否为已注册法律实体

- **Geocoding** — 将地址转换为坐标，用于空间分析

该智能体会调查 ZIP code 中的每个提供者，并在工作时叙述其推理。当它注意到可疑情况时，例如建筑对其许可证来说太小、已关闭店面声称运营托育服务、同一名称出现在多个提供者中，它会沿着这条线索继续调查，并解释其重要性。

### 智能体能（和不能）检测什么

**可以检测：**
- 对于建筑面积而言物理上不可能的许可容量
- Google 显示为不同业务或关闭/空置建筑的地址
- 没有 Google listing、没有评价、没有商业注册的提供者
- 出现在多个提供者中的共享所有者姓名或代理人

**不能检测：**
- 出勤欺诈（为未到场儿童计费）— 需要非公开 CCAP billing records
- 任何需要访问 DHS 内部或县级 billing data 的欺诈

所有发现都是调查线索，不是法律结论。智能体会使用 "requires further investigation" 和 "exhibits anomalies" 之类措辞，而绝不会使用 "fraud"。

### 地理范围

该演示仅覆盖 **Cook County, Illinois**。房产数据来自 Cook County Assessor's open data，因此 ZIP code 选择器仅限于 10 个高密度 Chicago 社区，这些社区以 subsidized childcare providers 集中而闻名：

| ZIP | Neighborhood |
|-----|-------------|
| 60623 | Little Village / North Lawndale |
| 60629 | Chicago Lawn |
| 60644 | Austin |
| 60621 | Englewood |
| 60628 | Roseland |
| 60619 | Chatham / Auburn Gresham |
| 60636 | West Englewood |
| 60612 | Near West Side |
| 60620 | Auburn Gresham |
| 60624 | Garfield Park |

完整的 [Surelock Homes](https://github.com/oso95/Surelock-Homes) 系统支持 Minnesota 和更多 Illinois counties，并提供 FastAPI 后端、streaming dashboard 和离线模式。
