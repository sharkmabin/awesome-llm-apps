# Multi-MCP Agent Router

这是一个 Streamlit 应用，用于演示 **multi-agent + MCP** 模式：多个专门的 AI 智能体分别连接不同的 MCP servers，以处理特定领域任务。

它不是让一个智能体拥有所有工具，而是由 router 将你的请求发送给一个**专家**，例如代码审查员、安全审计员、研究员或 BIM 工程师，每个专家只访问自己所需的 MCP 工具。

## 功能

- **4 Specialized Agents**：Code Reviewer、Security Auditor、Researcher 和 BIM Engineer
- **MCP Tool Routing**：每个智能体连接不同的 MCP servers（GitHub、filesystem、fetch 等）
- **Agent Selection**：基于查询类型自动路由，或手动选择智能体
- **Streaming Responses**：通过 Anthropic API 从 Claude 实时输出
- **Conversation Memory**：会话内按智能体保存对话历史

## 架构

```
User Query
    |
    v
[Router] --> Classifies intent
    |
    +-- Code Review  --> GitHub MCP + Filesystem MCP
    +-- Security     --> GitHub MCP + Fetch MCP
    +-- Research     --> Fetch MCP + Filesystem MCP
    +-- BIM/Revit    --> Custom MCP (named pipes)
```

## 设置

### 要求

- Python 3.10+
- Anthropic API Key
- MCP servers（可选，应用在有或没有它们的情况下都能运行）

### 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp_ai_agents/multi_mcp_agent_forge
   ```

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 运行应用：
   ```bash
   streamlit run agent_forge.py
   ```

4. 在侧边栏输入你的 Anthropic API key，然后开始提问。

## 工作原理

1. **Agent Definitions**：每个智能体都有名称、system prompt 和 MCP server configs 列表
2. **Router**：对用户查询进行分类，并选择最合适的智能体
3. **MCP Connection**：被选中的智能体连接到分配给它的 MCP servers
4. **Execution**：Claude 在访问该智能体专属工具的情况下处理查询
5. **Response**：结果以流式方式返回到 Streamlit UI

## 扩展

通过在 `AGENTS` 字典中定义新智能体来添加它们：

```python
AGENTS["my_agent"] = Agent(
    name="My Agent",
    description="Handles X tasks",
    system_prompt="You are an expert in X...",
    mcp_servers=[{"command": "npx", "args": ["-y", "@some/mcp-server"]}]
)
```

## 致谢

灵感来自 [cadre-ai/Agent Forge](https://github.com/WeberG619/cadre-ai) —— 一个面向 Claude Code 的生产级多智能体框架，包含 17 个专门智能体、持久记忆和桌面自动化。
