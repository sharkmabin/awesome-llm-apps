# 👨‍🏫 AI 教学智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-teaching-agent-team)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个 Streamlit 应用，汇集一组专业 AI 教学智能体，像专业教师团队一样协作。每个智能体都扮演一种专业教育角色：课程设计师、学习路径专家、资源馆员和练习指导老师，通过 Google Docs 共同创建完整的学习体验。

## 🪄 认识你的 AI 教学智能体团队

#### 🧠 Professor Agent
- 在 Google Docs 中创建基础知识库
- 使用合适的标题和章节组织内容
- 包含详细解释和示例
- 输出：带目录的综合知识库文档

#### 🗺️ Academic Advisor Agent
- 在结构化 Google Doc 中设计学习路径
- 创建渐进式里程碑标记
- 包含时间预估和前置条件
- 输出：带清晰推进路径的可视化路线图文档

#### 📚 Research Librarian Agent
- 在有组织的 Google Doc 中整理资源
- 包含学术论文和教程链接
- 添加描述和难度级别
- 输出：带质量评分的分类资源列表

#### ✍️ Teaching Assistant Agent
- 在交互式 Google Doc 中开发练习
- 创建结构化练习章节
- 包含解答指南
- 输出：带答案的完整练习册


## 如何运行

1. 克隆仓库
  ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_teaching_agent_team

   # Install dependencies
   pip install -r requirements.txt
   ```

## 配置 - 重要步骤

1. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- 在 [OpenAI Platform](https://platform.openai.com/) 创建账户
- 进入 API Keys 区域
- 创建新的 API key

2. 获取你的 Composio API Key
- 在 [Composio Platform](https://composio.ai/) 创建账户
- **重要** - 要使用该应用，你需要为 google docs 和 composio 创建新的 connection ID。按下面两个步骤操作：
  - composio add googledocs (IN THE TERMINAL)
  - 创建一个新 connection
  - 选择 OAUTH2
  - 选择 Google Account 并完成。
  - 在 composio 账户网站上，进入 apps，选择 google docs 工具，并[点击 create integration](https://app.composio.dev/app/googledocs)（紫色按钮），然后点击 Try connecting default’s googldocs 按钮即可。

3. 注册并获取 [SerpAPI Key](https://serpapi.com/)

## 如何使用？

1. 启动 Streamlit 应用
```bash
streamlit run teaching_agent_team.py
```

2. 使用应用
- 在侧边栏输入你的 OpenAI API key（如果未在环境中设置）
- 在侧边栏输入你的 Composio API key
- 输入你想学习的主题（例如 "Python Programming"、"Machine Learning"）
- 点击 "Generate Learning Plan"
- 等待智能体生成你的个性化学习计划
- 在界面中查看结果和终端输出
