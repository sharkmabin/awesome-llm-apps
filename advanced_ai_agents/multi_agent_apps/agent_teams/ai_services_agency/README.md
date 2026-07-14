# AI Services Agency 👨‍💼

这是一个 AI 应用，使用多个 AI 智能体模拟全服务数字代理机构，用于分析和规划软件项目。每个智能体代表项目生命周期中的不同角色，从战略规划到技术实现。

## 演示：

https://github.com/user-attachments/assets/a0befa3a-f4c3-400d-9790-4b9e37254405

## 功能

### 五个专业 AI 智能体

- **CEO Agent**：战略领导者和最终决策者
  - 使用结构化评估分析创业想法
  - 在产品、技术、营销和财务领域做出战略决策
  - 使用 AnalyzeProjectRequirements 工具

- **CTO Agent**：技术架构与可行性专家
  - 评估技术需求和可行性
  - 提供架构决策
  - 使用 CreateTechnicalSpecification 工具

- **Product Manager Agent**：产品战略专家
  - 定义产品战略和路线图
  - 协调技术团队和营销团队
  - 关注产品市场匹配

- **Developer Agent**：技术实现专家
  - 提供详细的技术实现指导
  - 建议最佳技术栈和云解决方案
  - 估算开发成本和时间线

- **Client Success Agent**：营销战略负责人
  - 制定上市策略
  - 规划客户获取方式
  - 与产品团队协调

### 自定义工具

该代理机构使用基于 OpenAI Schema 构建的专业工具进行结构化分析：
- **分析工具**：AnalyzeProjectRequirements，用于市场评估和创业想法分析
- **技术工具**：CreateTechnicalSpecification，用于技术评估

### 🤝 多智能体协作

该代理机构通过明确的沟通流协调五位专家：
- CEO 推动整个团队的战略监督
- CTO 和 Developer 协作评估实现可行性
- Product 和 Client Success 协调路线图与上市规划
- 每项分析都会在 Streamlit UI 的专属区域中返回

### 🔗 智能体沟通流
- CEO ↔️ All Agents（战略监督）
- CTO ↔️ Developer（技术实现）
- Product Manager ↔️ Client Success Manager（上市策略）
- Product Manager ↔️ Developer（功能实现）
- （以及更多！）

## 如何运行

按以下步骤设置并运行应用：
在开始之前，请先在这里获取你的 OpenAI API Key：https://platform.openai.com/api-keys
默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_services_agency
   ```

2. **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```

3. **运行 Streamlit 应用**：
    ```bash
    streamlit run agency.py
    ```

4. 按提示在侧边栏中**输入你的 OpenAI API Key**，然后开始分析你的创业想法！
