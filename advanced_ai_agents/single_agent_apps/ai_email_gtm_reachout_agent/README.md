# 🚀 AI Email GTM 外联智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-email-gtm-outreach-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个智能、全自动 B2B 外联系统，使用 AI 智能体发现公司、寻找决策者、研究公司情报，并生成个性化冷邮件。

## ✨ 功能

### 🔍 **自动公司发现**
- 使用 Exa search 根据行业、规模和业务标准查找目标公司
- 识别出现增长、近期融资或扩张迹象的公司
- 支持多个公司类别：SaaS/Technology、E-commerce/Retail、Financial Services、Healthcare/Biotech、Manufacturing/Industrial

### 👥 **智能联系人查找**
- 自动发现目标部门中的决策者
- 查找邮箱地址和 LinkedIn profiles
- 面向 CEO、CTO、VP of Engineering、CMO、VP Marketing、Sales Directors、HR Directors 等角色

### 🔬 **深度公司研究**
- 全面收集公司情报
- 分析网站、近期新闻、产品服务、技术栈
- 识别 pain points、增长机会和市场定位
- 提取与个性化外联相关的洞察

### ✉️ **个性化邮件生成**
- 基于研究创建高度个性化冷邮件
- 为不同专业类型使用部门专属模板
- 保持友好、对话式语气（20 岁销售代表风格）
- 避免企业黑话和陈词滥调
- 引用具体公司挑战和成就

### 🎯 **智能定位**
- **Company Categories**：SaaS/Technology、E-commerce、Financial Services、Healthcare、Manufacturing
- **Company Sizes**：Startup (1-50)、SMB (51-500)、Enterprise (500+)、All Sizes
- **Target Departments**：GTM (Sales & Marketing)、HR、Engineering/Tech、Operations、Finance、Product、Executive Leadership
- **Service Types**：Software Solution、Consulting Services、Professional Services、Technology Platform、Custom Development

## 🛠️ 安装

1. **克隆仓库**
```bash
git clone <repository-url>
cd ai_email_gtm_reachout_agent
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

**注意**：请确保已安装 Agno 2.0.4 或更高版本。

3. **设置 API keys**
```bash
# Required API keys
export EXA_API_KEY="your_exa_api_key"
export OPENAI_API_KEY="your_openai_api_key"
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

## 🚀 快速开始

1. **运行应用**
```bash
streamlit run ai_email_gtm_reachout.py
```

2. **配置你的外联 campaign**：
   - 选择目标公司类别和规模
   - 选择目标部门
   - 输入你的联系信息
   - 描述你的服务产品
   - 选择个性化级别

3. **启动自动 campaign**：
   - 点击 "Start Automated Campaign"
   - 观察 AI 发现公司、查找联系人、研究详情并生成个性化邮件

## 📋 使用指南

### Step 1：目标公司发现
- 从预定义公司类别中选择
- 选择偏好的公司规模
- 指定要查找的公司数量 (1-20)

### Step 2：你的信息
- **Required**：Name、Email、Organization、Service Description
- **Optional**：LinkedIn、Phone、Website、Calendar Link

### Step 3：外联配置
- 选择服务/产品类别
- 选择个性化级别（Basic/Medium/Deep）
- 选择目标部门

### Step 4：生成 Campaign
- 审查你的配置
- 点击 "Start Automated Campaign"
- 监控进度并查看生成邮件

## 🎨 邮件模板

系统包含部门专属模板：

### GTM (Sales & Marketing)
- Software Solution templates
- Consulting Services templates

### Human Resources
- Software Solution templates
- Consulting Services templates
- Investment Opportunity templates

### Marketing Professional
- Product Demo templates
- Service Offering templates

### B2B Sales Representative
- Product Demo templates
- Service Offering templates

## 🔧 配置选项

### 公司类别
- **SaaS/Technology Companies**：软件、云服务、技术平台
- **E-commerce/Retail**：在线零售、市场平台、D2C brands
- **Financial Services**：银行、fintech、保险、投资机构
- **Healthcare/Biotech**：医疗服务提供者、生物技术、health tech
- **Manufacturing/Industrial**：制造、工业自动化、供应链

### 个性化级别
- **Basic**：包含公司名称和基础详情的标准个性化
- **Medium**：包含近期公司新闻和成就
- **Deep**：包含具体 pain points 和机会的全面个性化

## 📊 输出格式

每封生成邮件包含：
- **Personalized Email**：可直接发送的冷邮件
- **Company Research**：详细公司情报
- **Contacts Found**：决策者信息

## 🔑 API 要求

### Exa API
- 用于公司发现和研究
- 从 [exa.ai](https://exa.ai) 获取 API key
- 查找公司和收集情报时必需

### OpenAI API
- 用于邮件生成和内容创建
- 从 [platform.openai.com](https://platform.openai.com) 获取 API key
- AI 驱动邮件个性化时必需

## 🎯 使用场景

### Sales Teams
- B2B 销售自动化找潜客
- 规模化个性化外联
- 定位特定行业和公司规模

### Marketing Agencies
- 客户拓展 campaigns
- 为多个客户生成 leads
- 行业专属外联策略

### Consultants
- 商务拓展自动化
- 服务产品推广
- 专业网络扩展

### Startups
- 投资人外联
- 合作伙伴开发
- 客户获取
