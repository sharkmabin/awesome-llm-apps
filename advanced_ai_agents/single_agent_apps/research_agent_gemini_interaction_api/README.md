# 🔬 使用 Google Interactions API 的 AI 研究规划与执行智能体

这是一个使用 **Google's Interactions API** 构建的精简多阶段研究智能体，展示了有状态对话、模型混用、后台执行和自动信息图生成。

## 🌟 功能

- **📋 Phase 1 - 研究规划**：使用 **Gemini 3 Flash** 创建结构化、可执行研究计划
- **🔍 Phase 2 - 任务选择和深度研究**：选择具体任务，并利用内置 Web 搜索的 **Deep Research Agent**
- **📊 Phase 3 - 综合 + TL;DR**：使用 **Gemini 3 Pro** 生成执行报告，并用 **Gemini 3 Pro Image** 自动生成信息图
- **🎨 自动生成信息图**：在每份报告顶部创建白板风格 TL;DR 摘要
- **🔄 有状态对话**：展示 `previous_interaction_id` 如何跨阶段保持上下文
- **⚡ 后台执行**：带进度跟踪的异步研究执行
- **📥 导出报告**：将综合研究报告下载为 markdown 文件

## 🎯 工作原理

```
User Goal
    ↓
[Phase 1] Gemini 3 Flash → Research Plan
    ↓
[Phase 2] Select Tasks → Deep Research Agent → Research Results
    ↓
[Phase 3] Gemini 3 Pro → Executive Report
         + Gemini 3 Pro Image → TL;DR Infographic
```

### Phase 1：规划
1. 输入你的研究目标
2. **Gemini 3 Flash** 创建包含 5-8 个具体任务的编号研究计划
3. 计划作为 `Interaction` 存储，用于有状态延续

### Phase 2：选择和研究
1. 查看研究计划，每个任务都有复选框
2. 选择/取消选择任务，以聚焦你的研究
3. **Deep Research Agent** 使用 `previous_interaction_id` 执行综合 Web 研究

### Phase 3：综合 + 信息图
1. **Gemini 3 Pro** 将发现综合为执行报告
2. **Gemini 3 Pro Image** 自动生成白板 TL;DR 信息图
3. 报告顶部显示信息图，后面是完整文本
4. 下载为 markdown

## 🛠️ 技术栈

| 组件 | 技术 |
|-----------|-----------|
| **Planning Model** | `gemini-3-flash-preview` |
| **Research Agent** | `deep-research-pro-preview-12-2025` |
| **Synthesis Model** | `gemini-3-pro-preview` |
| **Infographic Model** | `gemini-3-pro-image-preview` |
| **UI Framework** | Streamlit |
| **Python SDK** | `google-genai` |

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/research_agent_gemini_interaction_api
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 获取你的 Google API Key

- 注册 [Google AI Studio account](https://ai.google.dev/) 并获取 API key。

4. 运行 Streamlit 应用

```bash
streamlit run research_planner_executor_agent.py
```

5. 在浏览器中打开 `http://localhost:8501`

6. 在侧边栏输入你的 Google API key 并开始研究！

## 📝 示例研究目标

- "Research the B2B HR SaaS market in Germany - key players, regulations, pricing models"
- "Analyze market opportunities for AI-powered customer support tools"
- "Investigate the competitive landscape for sustainable packaging in e-commerce"
- "Research regulatory requirements for fintech products targeting Gen Z"

## ⚠️ 备注

- **Beta API**：Interactions API 处于 Beta 阶段，功能可能变化
- **Deep Research**：综合研究可能需要 2-5 分钟
- **Agent vs Model**：Deep Research 使用 `agent` 参数，而不是 `model`
- **Image Generation**：信息图生成使用标准 `generate_content` API

## 🔗 资源

- [Gemini Interactions API Docs](https://ai.google.dev/gemini-api/docs/interactions)
- [Gemini Models](https://ai.google.dev/gemini-api/docs/models)
- [Google AI Studio](https://ai.google.dev/)

## 📄 许可证

属于 [Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps) collection 的一部分。
