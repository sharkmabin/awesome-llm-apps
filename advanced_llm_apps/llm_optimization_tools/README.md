# 🎯 LLM 优化工具

一组用于优化 LLM 应用的工具和技术：降低成本、提升性能，并最大化效率。

---

## 📚 可用工具

### 🎯 [Toonify Token Optimization](toonify_token_optimization/)

使用 TOON (Token-Oriented Object Notation) 格式，**将 LLM API 成本降低 30-60%**。

#### 它做什么：
- 将 JSON 数据转换为紧凑的 TOON 格式
- 显著减少 token 使用量
- 保持数据结构和可读性
- 节省 API calls 成本

#### 主要功能：
- ✅ 相比 JSON，**平均减少 63.9% token**
- ✅ 对 tabular data，**最高节省 73.4%**
- ✅ 人类可读格式
- ✅ 往返转换（JSON ↔ TOON）
- ✅ 支持 schema validation
- ✅ 交互式 Streamlit app

#### 快速示例：
```python
from toon import encode, decode

# Your data (247 bytes as JSON)
data = {
  "products": [
    {"id": 101, "name": "Laptop Pro", "price": 1299},
    {"id": 102, "name": "Magic Mouse", "price": 79}
  ]
}

# Convert to TOON (98 bytes - 60% reduction!)
toon_str = encode(data)
# products[2]{id,name,price}:
#   101,Laptop Pro,1299
#   102,Magic Mouse,79

# Pass to LLM with reduced cost
response = llm.complete(f"Analyze: {toon_str}")
```

#### 使用场景：
- 📊 将大型 datasets 传给 LLMs
- 💰 显著降低 API 成本
- 🔄 优化 context window 使用
- 📈 提升响应速度

#### 开始使用：
```bash
cd toonify_token_optimization/
pip install -r requirements.txt
python quick_test.py
```

**📖 [完整文档 →](toonify_token_optimization/README.md)**

---

## 💡 为什么要优化？

### 节省成本
LLM API 成本基于 token 数量。减少 tokens = 节省费用！

**节省示例 (GPT-4)**：
- 1,000 API calls：**节省 $2.15**
- 100,000 API calls：**节省 $214.70**
- 1M API calls：**节省 $2,147.00** 💰

### 性能
更少 tokens = 更快处理速度和更高效率。

### Context Window
使用紧凑格式，最大化 context window 中可容纳的内容。

---

## 🎯 最佳实践

### 1. 对结构化数据使用紧凑格式
向 LLMs 传递数据时，使用高效序列化：
- ✅ TOON 用于 tabular/structured data
- ✅ CSV 用于简单 datasets
- ❌ 避免带有过多空白的冗长 JSON

### 2. 优化 Prompts
- 保持简洁清晰
- 移除不必要的 examples
- 使用结构化格式

### 3. 批处理
- 对相似 requests 分组
- 尽可能复用 context
- 缓存高频 responses

### 4. 选择合适的 Model
- 简单任务使用较小 models
- 将 GPT-4 留给复杂推理
- 考虑 fine-tuned models

---

## 📊 对比表

| Format | Size | Tokens | Cost (per 1M calls) | 最适合 |
|--------|------|--------|---------------------|----------|
| **JSON (verbose)** | 247 B | 85 | $2,550 | 兼容性 |
| **JSON (compact)** | 189 B | 67 | $2,010 | 标准用途 |
| **TOON** | 98 B | 39 | $1,170 | 结构化数据 |
| **CSV** | 112 B | 42 | $1,260 | 简单表格 |

*基于 GPT-4 pricing（$0.03/1K input tokens）*

---

## 🚀 未来工具（即将推出）

### 计划新增：

#### 📦 Prompt Compression
在保留含义的同时自动压缩长 prompts。

#### 🗜️ Context Optimization
面向长对话的智能 context window 管理。

#### 📈 Token Analytics
追踪并分析你的应用中的 token 使用情况。

#### 💾 Response Caching
智能缓存，避免冗余 API calls。

---

## 🤝 贡献

有优化技巧想分享？我们很乐意收录！

**如何贡献：**
1. Fork 该 repository
2. 为你的工具创建一个新文件夹
3. 包含 README、代码和 examples
4. 提交 pull request

**指南：**
- 必须显著降低成本或提升性能
- 包含 benchmarks 和 comparisons
- 提供清晰文档
- 添加 usage examples

---

## 📖 其他资源

### 学习资源
- [LLM Token Basics](https://platform.openai.com/tokenizer)
- [Cost Optimization Guide](https://openai.com/pricing)
- [Best Practices for Production](https://platform.openai.com/docs/guides/production-best-practices)

### 相关项目
- [TOON Format Spec](https://github.com/toon-format/toon)
- [Toonify Library](https://github.com/ScrapeGraphAI/toonify)

---

## 💬 支持

- 📧 有问题？在 GitHub 上 open an issue
- 💡 有建议？我们一直在寻找新的优化技术！
- 🌟 觉得有用？给 repository 点 star！

---

## 📄 License

此集合中的工具可能使用不同 license。请查看每个工具文件夹以了解具体 license 信息。

---

**省钱、更快、构建得更好！🚀💰**
