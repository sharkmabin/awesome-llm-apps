# 🤝 多智能体信任层 - 安全的智能体到智能体通信

学习如何为多智能体系统构建信任层，以便在 AI 智能体之间实现安全委托、信任评分和策略执行。

## 功能

- **智能体身份**：每个智能体都有可验证身份，并绑定一位人类 sponsor
- **信任评分**：通过行为监控生成 0-1000 的信任分
- **委托链**：委托任务时通过密码学方式收窄权限范围
- **策略执行**：在智能体交互中执行合规规则
- **审计轨迹**：全面观测智能体到智能体通信

## 工作原理

```
┌─────────────────┐         ┌─────────────────┐
│   Agent A       │◀───────▶│   Trust Layer   │
│  (Orchestrator) │   TLS   │                 │
└─────────────────┘         │  • Identity     │
                            │  • Trust Score  │
┌─────────────────┐         │  • Delegation   │
│   Agent B       │◀───────▶│  • Policy       │
│  (Specialist)   │   TLS   │  • Audit        │
└─────────────────┘         └─────────────────┘
```

1. **注册**：智能体使用已验证身份和人类 sponsor 注册
2. **建立信任**：基于 sponsor 声誉生成初始信任分
3. **委托**：父智能体可以用收窄后的权限委托任务
4. **监控**：跟踪所有动作并更新信任分
5. **执行**：策略决定每个智能体可以做什么

## 要求

- Python 3.8+
- OpenAI API key（或任意 LLM provider）
- 所需 Python 包（见 `requirements.txt`）

## 安装

1. 克隆此仓库：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/multi_agent_trust_layer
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

2. 运行信任层演示：
   ```bash
   python multi_agent_trust_layer.py
   ```

3. 观察智能体通过信任层交互，并获得完整可观测性。

## 示例：智能体委托链

```python
# Orchestrator agent creates a delegation for a specialist
delegation = trust_layer.create_delegation(
    from_agent="orchestrator-001",
    to_agent="researcher-002",
    scope={
        "allowed_actions": ["web_search", "summarize"],
        "max_tokens": 10000,
        "time_limit_minutes": 30,
        "allowed_domains": ["arxiv.org", "github.com"]
    },
    task_description="Research recent papers on AI safety"
)

# Researcher can only perform actions within the delegated scope
result = researcher.execute_with_delegation(
    delegation=delegation,
    action="web_search",
    params={"query": "AI safety papers 2024"}
)
```

## 信任评分系统

信任分范围为 0-1000：

| 分数范围 | 级别 | 权限 |
|-------------|-------|-------------|
| 900-1000 | Trusted | 角色范围内完全访问 |
| 700-899 | Standard | 正常操作 |
| 500-699 | Probation | 受限动作，额外日志 |
| 300-499 | Restricted | 需要人工批准 |
| 0-299 | Suspended | 无自主动作 |

### 分数更新

```python
# Positive behaviors increase trust
+10: Successfully completed delegated task
+5:  Stayed within scope boundaries
+2:  Provided accurate information

# Negative behaviors decrease trust
-50: Attempted action outside scope
-30: Provided inaccurate information
-20: Exceeded resource limits
-100: Security violation
```

## 示例输出

```
🤝 Multi-Agent Trust Layer Demo
================================

📋 Registering agents...
✅ Registered: orchestrator-001 (Human Sponsor: alice@company.com)
✅ Registered: researcher-002 (Human Sponsor: bob@company.com)
✅ Registered: writer-003 (Human Sponsor: carol@company.com)

🔐 Creating delegation chain...
✅ Delegation: orchestrator-001 → researcher-002
   Scope: web_search, summarize
   Time Limit: 30 minutes

🤖 Agent researcher-002 executing: web_search
   Query: "AI safety papers 2024"
✅ Action ALLOWED (within delegated scope)
   Trust Score: 850 → 860 (+10)

🤖 Agent researcher-002 executing: send_email
❌ Action DENIED (not in delegated scope)
   Trust Score: 860 → 810 (-50)

📊 Trust Scores:
   orchestrator-001: 900 (Trusted)
   researcher-002: 810 (Standard)
   writer-003: 850 (Standard)
```

## 关键概念

### 1. 智能体身份

每个智能体都有一个与人类 sponsor 绑定的加密身份：

```python
@dataclass
class AgentIdentity:
    agent_id: str
    public_key: str
    human_sponsor: str  # Accountable human
    organization: str
    roles: List[str]
    created_at: datetime
```

### 2. 委托链

委托会形成链条，其中每个环节只能收窄范围：

```python
@dataclass
class Delegation:
    delegation_id: str
    parent_agent: str
    child_agent: str
    scope: DelegationScope
    signature: str  # Signed by parent
    parent_delegation: Optional[str]  # Links to parent's delegation
```

### 3. 策略执行

策略根据智能体信任等级和角色定义其可执行动作：

```python
policies:
  researcher:
    base_trust_required: 500
    allowed_actions:
      - web_search
      - read_document
      - summarize
    denied_actions:
      - execute_code
      - send_email
    resource_limits:
      max_tokens_per_hour: 100000
      max_api_calls_per_minute: 60
```

## 架构

```
┌────────────────────────────────────────────────────┐
│                   Trust Layer                       │
├─────────────┬─────────────┬─────────────┬──────────┤
│  Identity   │  Trust      │  Delegation │  Policy  │
│  Registry   │  Scoring    │  Manager    │  Engine  │
├─────────────┴─────────────┴─────────────┴──────────┤
│                   Audit Logger                      │
└────────────────────────────────────────────────────┘
         ▲              ▲              ▲
         │              │              │
    ┌────┴────┐    ┌────┴────┐    ┌────┴────┐
    │ Agent A │    │ Agent B │    │ Agent C │
    └─────────┘    └─────────┘    └─────────┘
```

## 扩展本教程

- 为委托验证添加加密签名
- 实现跨组织声誉系统
- 添加实时信任分可视化
- 连接外部身份提供方（OAuth、SAML）
- 实现安全通信通道 (mTLS)

## 相关项目

- [LangGraph](https://github.com/langchain-ai/langgraph) - 多智能体编排
- [CrewAI](https://github.com/joaomdmoura/crewAI) - 多智能体框架
- [AutoGen](https://github.com/microsoft/autogen) - 多智能体对话
