# 🧠 DevPulseAI — 多智能体信号情报

这是一个参考实现，展示如何构建 **多智能体流水线**：从多个来源聚合技术信号，评估相关性分数，评估风险，并综合生成可执行情报摘要。

> **设计哲学：** 只在**需要推理的地方**使用智能体。确定性操作（采集、规范化、去重）实现为普通工具函数，而不是智能体。

---

## 架构

```
┌─────────────────────────────────────────────────────────┐
│                    DATA SOURCES                         │
│  GitHub · ArXiv · HackerNews · Medium · HuggingFace     │
└──────────────────────┬──────────────────────────────────┘
                       │ raw signals
                       ▼
┌──────────────────────────────────────────────────────────┐
│  SignalCollector (UTILITY — no LLM)                      │
│  • Normalizes to unified schema                          │
│  • Deduplicates via source:id composite key              │
│  • Filters incomplete signals                            │
└──────────────────────┬───────────────────────────────────┘
                       │ normalized signals
                       ▼
┌──────────────────────────────────────────────────────────┐
│  RelevanceAgent (AGENT — gpt-4.1-mini)                   │
│  • Scores each signal 0–100 for developer relevance      │
│  • Considers: novelty, impact, actionability, timeliness  │
│  • Falls back to heuristics if no API key                 │
└──────────────────────┬───────────────────────────────────┘
                       │ scored signals
                       ▼
┌──────────────────────────────────────────────────────────┐
│  RiskAgent (AGENT — gpt-4.1-mini)                        │
│  • Assesses security vulnerabilities                      │
│  • Flags breaking changes and deprecations                │
│  • Rates risk: LOW / MEDIUM / HIGH / CRITICAL             │
└──────────────────────┬───────────────────────────────────┘
                       │ risk-assessed signals
                       ▼
┌──────────────────────────────────────────────────────────┐
│  SynthesisAgent (AGENT — gpt-4.1)                        │
│  • Cross-references relevance + risk data                 │
│  • Produces executive summary                             │
│  • Generates actionable recommendations                   │
└──────────────────────┬───────────────────────────────────┘
                       │
                       ▼
              📄 Intelligence Digest
```

---

## 为什么信号采集不是智能体

这是一个**有意且有明确立场的设计选择**，不是捷径。

信号采集涉及：

- 从 HTTP APIs 获取数据（确定性）
- 将字段规范化到统一 schema（机械转换）
- 按组合键去重（哈希比较）

**这些任务都不需要推理、判断或语言理解。**

把采集包装进 `Agent` class 只会是_装饰性的_，它会有一个永远不会被调用的 LLM import。这会误导读者，以为 LLM 是必要的，但实际逻辑只是一个带 `set()` 的 `for` loop。

> **经验法则：** 如果你可以把逻辑写成无歧义的纯函数，它就是 utility。如果输出依赖理解上下文、做判断或生成自然语言，它就是智能体。

---

## 智能体角色和模型选择

| Component | Type | Model | 为什么选择这个模型 |
|---|---|---|---|
| `SignalCollector` | **Utility** | _none_ | 确定性，不需要推理 |
| `RelevanceAgent` | **Agent** | `gpt-4.1-mini` | 分类任务，快速、便宜、高吞吐 |
| `RiskAgent` | **Agent** | `gpt-4.1-mini` | 结构化分析，谨慎但成本不高 |
| `SynthesisAgent` | **Agent** | `gpt-4.1` | 交叉引用和总结，需要最强推理 |

默认使用**单一 provider (OpenAI)**，以降低上手门槛。可通过环境变量按智能体覆盖：

```bash
export MODEL_RELEVANCE=gpt-4.1-nano    # cheaper, faster
export MODEL_RISK=o4-mini               # deeper reasoning for risk
export MODEL_SYNTHESIS=gpt-4.1          # default, strongest
```

---

## 如何运行

### 快速验证（不需要 API Key）

```bash
cd advanced_ai_agents/multi_agent_apps/devpulse_ai
python verify.py
```

这会使用 mock data 在 **<1 second** 内运行完整流水线。没有网络调用，也不需要 API keys。

预期输出：

```
[OK] DevPulseAI reference pipeline executed successfully
```

### 完整流水线（带 API Key）

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
export OPENAI_BASE_URL=https://rehdasu.cn/v1
python main.py
```

没有 API key 时，智能体会自动回退到启发式评分。

### Streamlit 仪表盘

```bash
streamlit run streamlit_app.py
```

---

## 项目结构

```
devpulse_ai/
├── agents/
│   ├── __init__.py              # Package exports + design docs
│   ├── signal_collector.py      # UTILITY — normalize & dedup
│   ├── relevance_agent.py       # AGENT  — score relevance (gpt-4.1-mini)
│   ├── risk_agent.py            # AGENT  — assess risks (gpt-4.1-mini)
│   └── synthesis_agent.py       # AGENT  — produce digest (gpt-4.1)
├── adapters/
│   ├── github.py                # GitHub trending repos
│   ├── arxiv.py                 # ArXiv recent papers
│   ├── hackernews.py            # HackerNews top stories
│   ├── medium.py                # Medium AI/ML blogs
│   └── huggingface.py           # HuggingFace trending models
├── workflows/
│   └── signal-intelligence-pipeline.json
├── main.py                      # Full pipeline runner
├── verify.py                    # Mock-data verification (<1s)
├── streamlit_app.py             # Interactive dashboard
└── requirements.txt             # Minimal deps (single provider)
```

---

## 可选扩展（高级用户）

这些对参考实现来说**不是必需的**，但展示了架构如何扩展：

1. **多 provider 模型** — 通过更新模型配置，将 `RelevanceAgent` 替换为使用 Anthropic Claude 或 Google Gemini。`agno` framework 支持多个 providers。

2. **向量搜索** — 添加 Pinecone 或 Qdrant adapter，以语义方式存储和检索信号，用于长期模式检测。

3. **流式摘要** — 使用来自 `SynthesisAgent` 的 WebSocket streaming，实现实时情报 feed。

4. **自定义 adapters** — 通过实现返回标准 schema (`id`, `source`, `title`, `description`, `url`, `metadata`) 的 `List[Dict]` 的 `fetch_*` function，添加新的信号来源。

5. **反馈循环** — 将用户反馈（👍/👎）存储到 Supabase，并用它随时间微调相关性评分。

---

## 依赖

```
agno              # Agent framework
openai            # LLM provider (single default)
httpx             # HTTP client for adapters
feedparser        # RSS/Atom parsing for Medium
streamlit>=1.30   # Interactive dashboard
```

不需要 `google-generativeai`。如果用户想要多 provider 支持，Gemini 是可选扩展，请单独安装 `google-genai`（不是已弃用的 `google-generativeai`）。

---

## 设计权衡

| 决策 | 权衡 | 原因 |
|---|---|---|
| 默认单 provider | 灵活性更低 | 将上手所需 keys 从 2+ 降到 1 |
| 信号采集作为 utility | 演示不那么 "agentic" | 诚实架构，只在有推理的地方使用智能体 |
| 启发式回退 | 没有 API key 时质量较低 | 流水线始终可运行，即使在评估时也是如此 |
| 每个来源默认 5 条信号 | 数据更少 | 保持演示快速（带 API <10s，mock <1s） |
| 智能体中不使用 async | 吞吐量更低 | 代码更简单，教学价值更清晰 |

---

_作为 [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) 的参考实现构建。_
