# 🧠 Headroom - Context 优化层

通过智能 context compression 将 LLM API 成本降低 50-90%。工具输出中有 70-95% 是冗余样板内容，Headroom 会在保持准确性的同时将其压缩掉。

## 📋 概览

这个 app 演示如何使用 [Headroom](https://github.com/chopratejas/headroom)，在构建 AI 智能体和重度使用工具的 LLM 应用时显著减少 token 使用量。不同于简单截断，Headroom 使用统计分析保留重要内容，并压缩不重要内容。

### 主要收益

- **💰 47-92% token reduction**，已在真实 workloads 中验证
- **🎯 零代码改动** - 作为 transparent proxy 工作
- **🔄 可逆压缩** - LLM 可通过 CCR 取回原始数据
- **🧠 内容感知** - 针对 code、logs、JSON 优化处理
- **⚡ Provider caching** - 自动优化 prefix 以提升 cache hits
- **🔌 Framework native** - LangChain、Agno、MCP、任意 OpenAI client

## 🚀 功能

- **SmartCrusher**：对 JSON tool outputs 进行统计压缩，保留首项、末项、异常值和与查询相关的匹配项
- **CacheAligner**：稳定 prefixes，以改善 provider-side caching（OpenAI、Anthropic、Google）
- **RollingWindow**：管理 context limits，同时不破坏 tool call/response 配对
- **Code-Aware Compression**：使用 tree-sitter 的 AST-based compression
- **LLMLingua-2 Integration**：可选的 ML-based 20x compression
- **Memory System**：持久、LLM 驱动的记忆，支持零延迟 inline extraction
- **CCR (Compress-Cache-Retrieve)**：可逆压缩，LLM 可在需要时请求原始数据

## 📦 安装

### 基础安装

```bash
pip install headroom-ai
```

### 带 Framework Integrations

```bash
pip install "headroom-ai[proxy]"      # Proxy server (zero code changes)
pip install "headroom-ai[langchain]"  # LangChain integration
pip install "headroom-ai[agno]"       # Agno agent framework
pip install "headroom-ai[code]"       # AST-based code compression
pip install "headroom-ai[llmlingua]"  # ML-based compression
pip install "headroom-ai[all]"        # Everything
```

## 💻 使用

### 选项 1：Proxy（零代码改动）

```bash
headroom proxy --port 8787
```

将你现有的 tools 指向该 proxy：

```bash
# Claude Code
ANTHROPIC_BASE_URL=http://localhost:8787 claude

# Cursor or any OpenAI-compatible client
OPENAI_BASE_URL=http://localhost:8787/v1 cursor
```

### 选项 2：LangChain Integration

```python
from langchain_openai import ChatOpenAI
from headroom.integrations import HeadroomChatModel

# Wrap your model - that's it!
llm = HeadroomChatModel(ChatOpenAI(model="gpt-4o"))
response = llm.invoke("Analyze these logs and find the error")
```

### 选项 3：Agno Agent Framework

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from headroom.integrations.agno import HeadroomAgnoModel

# Wrap your model
model = HeadroomAgnoModel(OpenAIChat(id="gpt-4o"))
agent = Agent(model=model, tools=[search_github, search_code, query_db])

response = agent.run("Investigate the memory leak")
print(f"Tokens saved: {model.total_tokens_saved}")
```

## 📊 真实世界性能

这些数字来自真实 API calls，而不是估算：

| 场景 | Before | After | Savings |
|----------|--------|-------|---------|
| Code search（100 个结果） | 17,765 tokens | 1,408 tokens | **92%** |
| SRE incident debugging | 65,694 tokens | 5,118 tokens | **92%** |
| Codebase exploration | 78,502 tokens | 41,254 tokens | **47%** |
| GitHub issue triage | 54,174 tokens | 14,761 tokens | **73%** |
| Multi-tool agent | 15,662 tokens | 6,100 tokens | **76%** |

## 🔬 证明：Needle in Haystack Test

**Setup:** 100 条 production log entries。一个关键 FATAL error 埋在第 67 个位置。

**Before Headroom:** 10,144 tokens
**After Headroom:** 1,260 tokens (**87.6% reduction**)

**The question:** "What caused the outage? What's the error code? What's the fix?"

**Both responses (baseline and Headroom):** *"payment-gateway service, error PG-5523, fix: Increase max_connections to 500, 1,847 transactions affected"*

**答案相同。tokens 减少 87.6%。**

```bash
# Run it yourself
python headroom_demo.py
```

## 🎯 最佳使用场景

**适合使用 Headroom 的情况：**
- ✅ 构建带多个工具的 AI 智能体（search、database、APIs）
- ✅ 处理大型 tool outputs（logs、code search results、API responses）
- ✅ Context window 被冗余数据填满
- ✅ 大规模降低 LLM API 成本

**Headroom 擅长处理：**
- 🔍 Code search results
- 📋 Log 分析
- 🗄️ Database query results
- 🔗 API response processing
- 🤖 Multi-tool 智能体工作流

## 🛡️ 安全保证

- **绝不移除 human content** - 保留 user/assistant messages
- **绝不破坏 tool ordering** - tool calls 和 responses 保持配对
- **Parse failures are no-ops** - malformed content 会原样通过
- **Compression is reversible** - LLM 可通过 CCR 取回原始内容

## 🔗 资源

- **GitHub**: https://github.com/chopratejas/headroom
- **PyPI**: https://pypi.org/project/headroom-ai/
- **Documentation**: https://github.com/chopratejas/headroom/tree/main/docs
- **Demo Video**: https://github.com/chopratejas/headroom/releases

## 🔌 Provider 支持

| Provider | Token Counting | Cache Optimization |
|----------|----------------|-------------------|
| OpenAI | tiktoken (exact) | Automatic prefix caching |
| Anthropic | Official API | cache_control blocks |
| Google | Official API | Context caching |
| Cohere | Official API | - |
| Mistral | Official tokenizer | - |

## 🤝 贡献

欢迎贡献！你可以：
- 报告 bugs
- 建议新的 compression strategies
- 添加 benchmarks
- 改进 documentation

## 📄 License

Apache License 2.0 - 参见 [LICENSE](https://github.com/chopratejas/headroom/blob/main/LICENSE)。

## 🙏 致谢

由 [Tejas Chopra](https://github.com/chopratejas) 为 AI developer community 构建。
