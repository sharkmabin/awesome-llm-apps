# 🛡️ 信任门控多智能体研究团队

构建一个多智能体研究流水线：每个 AI 智能体参与前都必须通过 **信任验证**，并且每个动作都会记录到一个可独立验证的 **哈希链审计轨迹** 中。

## 功能

- **信任门控** — 对智能体进行评分 (0-100) 并分层（金/银/铜）。只有达到阈值的智能体才能参与
- **加密审计轨迹** — 每个智能体动作都会用 SHA-256 哈希记录，并链接到上一条记录。如果任何记录被篡改，后续所有哈希都会失效
- **多智能体流水线** — Researcher → Analyst → Writer，每一步都基于前一步输出继续处理
- **可视化仪表盘** — 查看哪些智能体通过、哪些被阻止，并验证完整审计链
- **零外部依赖** — 完全自包含。只需要 `openai` 和 `streamlit`

## 工作原理

```
                ┌─────────────────────┐
                │   Trust Registry    │
                │  (verify agents)    │
                └──┬───────┬───────┬──┘
                   │       │       │
             ┌─────▼──┐ ┌──▼────┐ ┌▼────────┐
             │Research │ │Analyst│ │ Writer  │
             │ ✅ 75   │ │ ✅ 60 │ │ 🚫 5   │
             └────┬───┘ └──┬────┘ └─────────┘
                  │        │
                  ▼        ▼
          ┌──────────────────────┐
          │  Research Pipeline   │
          │  (trusted only)      │
          └──────────┬───────────┘
                     │
                     ▼
          ┌──────────────────────┐
          │  Hash-Chained Audit  │
          │  (tamper-evident)    │
          └──────────────────────┘
```

1. **信任检查** — 将每个智能体的分数与最低阈值进行校验
2. **门控** — 低于阈值的智能体会被阻止进入流水线
3. **执行** — 已验证的智能体按顺序运行，每一步都基于前一步输出
4. **审计** — 每个动作（包括信任检查）都会记录到哈希链中

## 开始使用

### 前置条件

- Python 3.9+
- OpenAI API key

### 安装

```bash
pip install -r requirements.txt
```

### 设置你的 API key（可选，也可以粘贴到侧边栏）

```bash
export OPENAI_API_KEY=your-api-key
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

### 运行

```bash
streamlit run trust_gated_agents.py
```

### 快速开始（3 步）

1. 在侧边栏粘贴你的 OpenAI API key
2. 点击 **Run Trust-Gated Pipeline** — 系统会预选智能体，并把一个不可信 bot 作为 Writer
3. 观察结果：Researcher (75) 和 Analyst (60) 通过，Untrusted Bot (5) 被阻止

把 Writer 下拉选项切换为 "Report Writer (score 45)"，即可看到 3 个智能体全部通过。

## 审计轨迹

审计轨迹使用与区块链交易日志相同的哈希链模式：

```json
[
  {
    "seq": 0,
    "agent": "researcher-001",
    "action": "trust_verification",
    "hash": "a1b2c3...",
    "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  {
    "seq": 1,
    "agent": "researcher-001",
    "action": "pipeline_step_1",
    "hash": "d4e5f6...",
    "prev_hash": "a1b2c3..."
  }
]
```

每条记录的 `hash` 都由以下内容计算得出：`sequence + timestamp + agent + action + input_hash + output_hash + trust_score + prev_hash`。更改任意记录中的任意字段，都会使后续每个哈希失效。

导出的 JSON 可以独立验证，不需要特殊工具，只需要 SHA-256。

## 为什么这很重要

在多智能体系统中，两个问题会相互叠加：

1. **信任** — 在把工作交给智能体之前，你如何知道哪些智能体可靠？
2. **问责** — 出现问题之后，你如何重建发生过的事情？

信任门控通过在执行前检查凭据来解决第 1 个问题。审计轨迹通过创建防篡改记录来解决第 2 个问题；这些记录会在智能体执行之外保存，存储在外部，而不是智能体自己的记忆中。

## 技术栈

- **Streamlit** — 带可视化信任仪表盘的交互式 UI
- **OpenAI** — 使用 GPT-4o-mini 进行智能体推理
- **SHA-256** — 哈希链审计轨迹（无外部加密依赖）
