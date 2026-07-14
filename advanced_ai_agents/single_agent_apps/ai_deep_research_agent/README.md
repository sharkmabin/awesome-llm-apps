# 使用 OpenAI Agents SDK 和 Firecrawl 的深度研究智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-deep-research-agent-with-openai-agents-sdk-and-firecrawl)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个强大的研究助手，利用 OpenAI 的 Agents SDK 和 Firecrawl 的 deep research 能力，对任意主题和问题执行综合 Web 研究。

## 功能

- **深度 Web 研究**：自动搜索 Web、提取内容并综合发现
- **增强分析**：使用 OpenAI 的 Agents SDK，用额外上下文和洞察扩展研究发现
- **交互式 UI**：清晰的 Streamlit 界面，便于交互
- **可下载报告**：将研究发现导出为 markdown 文件

## 工作原理

1. **输入阶段**：用户提供研究主题和 API 凭据
2. **研究阶段**：工具使用 Firecrawl 搜索 Web 并提取相关信息
3. **分析阶段**：基于发现生成初始研究报告
4. **增强阶段**：第二个智能体扩展初始报告，添加深度和上下文
5. **输出阶段**：向用户展示增强报告，并可供下载

## 要求

- Python 3.8+
- OpenAI API key
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- Firecrawl API key
- 所需 Python 包（见 `requirements.txt`）

## 安装

1. 克隆此仓库：
   ```bash
   git clone  https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_deep_research_agent
   ```

2. 安装所需包：
   ```bash
   pip install -r requirements.txt
   ```

## 使用方法

1. 运行 Streamlit 应用：
   ```bash
   streamlit run deep_research_openai.py
   ```

2. 在侧边栏输入你的 API keys：
   - OpenAI API key
   - Firecrawl API key

3. 在主输入字段中输入你的研究主题

4. 点击 "Start Research" 并等待流程完成

5. 查看并下载增强后的研究报告

## 示例研究主题

- "Latest developments in quantum computing"
- "Impact of climate change on marine ecosystems"
- "Advancements in renewable energy storage"
- "Ethical considerations in artificial intelligence"
- "Emerging trends in remote work technologies"

## 技术细节

该应用使用两个专业智能体：

1. **Research Agent**：利用 Firecrawl 的 deep research endpoint 从多个 Web 来源收集全面信息。

2. **Elaboration Agent**：通过添加详细解释、示例、案例研究和实践影响，增强初始研究。

Firecrawl deep research 工具会执行多轮 Web 搜索、内容提取和分析，以全面覆盖主题。
