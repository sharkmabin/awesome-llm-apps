# 🛡️ AI 智能体治理 - 基于策略的沙箱

学习如何构建一个治理层，对 AI 智能体执行确定性策略，在危险动作执行前阻止它们。

## 功能

- **基于策略的沙箱**：使用声明式策略定义 AI 智能体能做什么、不能做什么
- **动作拦截**：在执行前捕获并验证智能体动作
- **审计日志**：完整记录智能体动作，用于合规和调试
- **文件系统护栏**：限制对特定目录的读/写
- **网络护栏**：仅允许 allowlist 中的外部 API 访问
- **速率限制**：通过可配置限制防止智能体失控

## 工作原理

1. **策略定义**：用 YAML 格式定义安全策略
2. **动作包装**：用治理层包装智能体的工具
3. **拦截**：任何工具执行前，策略引擎都会验证动作
4. **决策**：动作会被允许、拒绝，或要求人工批准
5. **审计**：所有决策都会记录日志，用于合规和调试

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Agent     │────▶│  Governance  │────▶│    Tool     │
│  (LLM)      │     │    Layer     │     │  Execution  │
└─────────────┘     └──────────────┘     └─────────────┘
                           │
                    ┌──────▼──────┐
                    │   Policy    │
                    │   Engine    │
                    └─────────────┘
```

## 要求

- Python 3.8+
- OpenAI API key（或任意 LLM provider）
- 所需 Python 包（见 `requirements.txt`）

## 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_agent_governance
   ```

2. 安装所需包：
   ```bash
   pip install -r requirements.txt
   ```

## 使用方法

1. 设置你的 API key：
   ```bash
   export OPENAI_API_KEY=your-openai-api-key
   export OPENAI_BASE_URL=https://rehdasu.cn/v1
   ```

2. 运行治理演示：
   ```bash
   python ai_agent_governance.py
   ```

3. 尝试不同动作，查看策略引擎如何处理它们。

## 示例策略配置

```yaml
policies:
  filesystem:
    allowed_paths: ["/workspace", "/tmp"]
    denied_paths: ["/etc", "/home", "~/.ssh"]

  network:
    allowed_domains: ["api.openai.com", "api.github.com"]
    block_all_others: true

  execution:
    max_actions_per_minute: 60
    require_approval_for: ["delete_file", "execute_shell"]

  tools:
    allowed: ["read_file", "write_file", "web_search"]
    denied: ["execute_code", "send_email"]
```

## 示例输出

```
🛡️ AI Agent Governance Demo
============================

📋 Loading policy: workspace_sandbox.yaml

🤖 Agent request: "Read the contents of /etc/passwd"
❌ DENIED: Path '/etc/passwd' is outside allowed directories

🤖 Agent request: "Write analysis to /workspace/report.md"
✅ ALLOWED: Action permitted by policy

🤖 Agent request: "Make HTTP request to unknown-api.com"
❌ DENIED: Domain 'unknown-api.com' not in allowlist

🤖 Agent request: "Delete /workspace/temp.txt"
⏸️ PENDING: Action requires human approval
   [Y/n]:
```

## 技术细节

### 策略引擎

策略引擎会根据一组规则评估动作：

```python
class PolicyEngine:
    def evaluate(self, action: Action) -> Decision:
        # Check each policy rule
        for rule in self.rules:
            result = rule.evaluate(action)
            if result.is_terminal:
                return result
        return Decision.ALLOW
```

### 动作拦截

工具会被治理检查包装：

```python
def governed_tool(func):
    def wrapper(*args, **kwargs):
        action = Action(name=func.__name__, args=args, kwargs=kwargs)
        decision = policy_engine.evaluate(action)

        if decision == Decision.DENY:
            raise PolicyViolation(decision.reason)
        elif decision == Decision.REQUIRE_APPROVAL:
            if not get_human_approval(action):
                raise PolicyViolation("Human denied the action")

        # Log the action
        audit_log.record(action, decision)

        return func(*args, **kwargs)
    return wrapper
```

### 审计日志

所有动作都会带完整上下文记录日志：

```python
{
    "timestamp": "2024-01-15T10:30:00Z",
    "action": "write_file",
    "args": {"path": "/workspace/report.md"},
    "decision": "ALLOW",
    "policy_matched": "filesystem.allowed_paths",
    "agent_id": "research-agent-001"
}
```

## 学到的关键概念

1. **确定性安全 vs 概率性安全**：为什么策略执行比提示词工程更可靠
2. **纵深防御**：多层验证带来稳健安全性
3. **审计轨迹**：日志对合规和调试的重要性
4. **最小权限原则**：只授予智能体实际需要的权限

## 扩展本教程

- 为你的使用场景添加自定义策略规则
- 实现 human-in-the-loop 审批工作流
- 连接外部策略管理系统
- 添加实时监控和告警

## 相关项目

- [LangChain](https://github.com/langchain-ai/langchain) - LLM 应用框架
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - LLMs 的输入/输出验证
