# 🛡️ Life Insurance Coverage Advisor Agent

这是一个 Streamlit 应用，帮助用户估算可能需要的定期寿险保额，并展示当前可用的保单选项。该应用由 **Agno** 智能体框架驱动，使用 **OpenAI GPT-5** 作为 LLM，使用 **E2B** 沙盒进行确定性的保额计算，并使用 **Firecrawl** 进行实时网页研究。

## 亮点
- 精简的信息采集表单（年龄、收入、受抚养人、债务、资产、现有保障、期限、所在地）。
- 智能体在 E2B 沙盒中运行 Python 代码，使用类似贴现现金流的收入替代模型计算保额。
- 使用 Firecrawl 搜索收集适合用户所在地和保障需求的最新定期寿险产品。
- 返回简明的保额估算、计算拆解，以及最多三个带来源链接的产品建议。

## 前置条件
你需要为每个外部服务准备 API key：

| 服务 | 用途 | 获取位置 |
| --- | --- | --- |
| OpenAI (GPT-5-mini) | 核心推理模型 | https://platform.openai.com/api-keys |
| Firecrawl | 网页搜索 + 爬取工具 | https://www.firecrawl.dev/app/api-keys |
| E2B | 安全代码执行沙盒 | https://e2b.dev |

## 安装
1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
```
2. 创建并激活虚拟环境（可选但推荐）。

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
4. 运行 Streamlit 应用：
   ```bash
   streamlit run life_insurance_advisor_agent.py
   ```

## 使用应用
1. 在侧边栏输入 OpenAI、Firecrawl 和 E2B API keys（密钥保存在本地 Streamlit 会话中）。
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
2. 提供所需的财务信息，并选择收入替代期限。
3. 点击 **Generate Coverage & Options** 启动 Agno 智能体工作流。
4. 查看推荐保额、理由和建议的保险公司。原始智能体输出可在展开区域中用于调试。

## 免责声明
本项目仅用于教育和原型验证目的，并**不**提供持牌财务建议。请始终让合格专业人士验证输出，并直接向保险提供商确认细节。
