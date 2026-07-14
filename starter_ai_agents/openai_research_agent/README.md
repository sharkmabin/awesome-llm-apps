# OpenAI Researcher Agent
这是一个使用 OpenAI 的 Agents SDK 和 Streamlit 构建的多智能体研究应用。该应用利用多个专门的 AI 智能体，让用户能够对任何主题开展全面研究。

### 功能

- 多智能体架构：
    - Triage Agent：规划研究方法并协调工作流
    - Research Agent：搜索网页并收集相关信息
    - Editor Agent：将收集到的事实整理成完整报告

- 自动事实收集：从研究中捕获重要事实并附带来源归属
- 结构化报告生成：创建组织良好的报告，包含标题、大纲和来源引用
- 交互式 UI：使用 Streamlit 构建，便于输入研究主题和查看结果
- 跟踪与监控：为整个研究工作流集成 tracing

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/starter_ai_agents/openai_research_agent
```

2. 安装所需依赖：

```bash
cd awesome-llm-apps/starter_ai_agents/openai_research_agent
pip install -r requirements.txt
```

3. 获取你的 OpenAI API Key

- - 注册 [OpenAI account](https://platform.openai.com/) 并获取你的 API key。
- 设置 OPENAI_API_KEY 环境变量。
```bash
export OPENAI_API_KEY='your-api-key-here'
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

4. 运行 AI 智能体团队
```bash
streamlit run openai_researcher_agent.py
```

然后打开浏览器并访问终端中显示的 URL（通常是 http://localhost:8501）。

### 研究流程：
- 在侧边栏输入研究主题，或选择提供的示例之一
- 点击 "Start Research" 开始流程
- 在 "Research Process" 标签页实时查看研究过程
- 完成后，切换到 "Report" 标签页查看并下载生成的报告
