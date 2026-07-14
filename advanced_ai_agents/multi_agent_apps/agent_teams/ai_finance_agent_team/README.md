## 💲 带 Web 访问能力的 AI 金融智能体团队

这个脚本演示如何仅用 20 行 Python 代码，基于 GPT-4o 构建一个像金融分析师一样协作的 AI 智能体团队。该系统结合 Web 搜索能力和金融数据分析工具，提供全面的金融洞察。

### 功能
- 具有专业角色的多智能体系统：
    - Web Agent 用于通用互联网研究
    - Finance Agent 用于详细金融分析
    - Team Agent 用于协调智能体之间的协作
- 通过 YFinance 访问实时金融数据
- 使用 DuckDuckGo 提供 Web 搜索能力
- 使用 SQLite 持久化存储智能体交互

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_finance_agent_team
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 获取你的 OpenAI API Key

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商）并获取 API key。
- 将你的 OpenAI API key 设置为环境变量：
```bash
export OPENAI_API_KEY='your-api-key-here'
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

4. 运行 AI 智能体团队
```bash
python3 finance_agent_team.py
```

5. 打开 Web 浏览器，访问控制台输出中提供的 URL，通过 playground 界面与 AI 智能体团队交互。
