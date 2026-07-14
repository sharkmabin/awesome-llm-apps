# 🤖 使用 R1 的 AI 系统架构顾问

这是一个 Agno 智能体系统，采用结合 DeepSeek R1 推理和 Claude 的双模型方法，提供专家级软件架构分析和建议。该系统为复杂软件系统提供详细技术分析、实现路线图和架构决策。

## 功能

- **双 AI 模型架构**
  - **DeepSeek Reasoner**：提供关于架构模式、工具和实现策略的初始技术分析和结构化推理
  - **Claude-3.5**：基于 DeepSeek 的分析生成详细解释、实现路线图和技术规格

- **综合分析组件**
  - 架构模式选择
  - 基础设施资源规划
  - 安全措施和合规
  - 数据库架构
  - 性能需求
  - 成本估算
  - 风险评估

- **分析类型**
  - 实时事件处理系统
  - 医疗数据平台
  - 金融交易平台
  - 多租户 SaaS 解决方案
  - 数字内容分发网络
  - 供应链管理系统

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_system_architect_r1

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 从 DeepSeek platform 获取 DeepSeek API key
   - 从 [Anthropic Platform](https://www.anthropic.com) 获取 Anthropic API key

3. **运行应用**
   ```bash
   streamlit run ai_system_architect_r1.py
   ```

4. **使用界面**
   - 在侧边栏输入 API 凭据
   - 用以下内容组织你的提示词：
     - Project Context
     - Requirements
     - Constraints
     - Scale
     - Security/Compliance needs
   - 查看详细分析结果

## 示例测试提示词：

### 1. Financial Trading Platform
"We need to build a high-frequency trading platform that processes market data streams, executes trades with sub-millisecond latency, maintains audit trails, and handles complex risk calculations. The system needs to be globally distributed, handle 100,000 transactions per second, and have robust disaster recovery capabilities."
### 2. Multi-tenant SaaS Platform
"Design a multi-tenant SaaS platform for enterprise resource planning that needs to support customization per tenant, handle different data residency requirements, support offline capabilities, and maintain performance isolation between tenants. The system should scale to 10,000 concurrent users and support custom integrations."

## 备注

- 同时需要 DeepSeek 和 Anthropic API keys
- 提供带详细解释的实时分析
- 支持基于聊天的交互
- 为所有架构决策提供清晰推理
- API 使用会产生成本

