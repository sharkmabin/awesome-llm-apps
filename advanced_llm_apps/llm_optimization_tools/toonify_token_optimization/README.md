# 🎯 Toonify Token 优化

使用 TOON (Token-Oriented Object Notation) 格式进行结构化数据序列化，将 LLM API 成本降低 30-60%。

## 📋 概览

这个 app 演示如何使用 [Toonify](https://github.com/ScrapeGraphAI/toonify)，在向 Large Language Models 传递结构化数据时显著减少 token 使用量。TOON 格式在保持显式结构和人类可读性的同时，实现了接近 CSV 的紧凑性。

### 主要收益

- 相比 JSON，**💰 平均减少 63.9% token**
- 对最佳使用场景（tabular data），**🎯 最高节省 73.4%**
- 按 GPT-4 pricing，**💵 每百万 API requests 节省 $2,147**
- **📖 人类可读** 格式
- **⚡ 极低开销**（典型 payloads <1ms）

## 🚀 功能

- **JSON vs TOON Comparison**：直观看到大小差异
- **Token Cost Calculator**：为你的使用场景计算节省金额
- **LLM Integration Example**：将优化后的数据传给 GPT/Claude
- **Real-world Examples**：产品目录、问卷、分析数据
- **Benchmarking**：衡量你的数据的压缩比例

## 📦 安装

1. 安装所需依赖：

```bash
pip install -r requirements.txt
```

2. 设置你的 API key（可选，用于 LLM integration demo）：

```bash
export OPENAI_API_KEY='your-api-key-here'
export OPENAI_BASE_URL=https://rehdasu.cn/v1
```

## 💻 使用

### 基础示例

运行基础对比 demo：

```bash
python toonify_demo.py
```

### 交互式 Demo

运行交互式 Streamlit app：

```bash
streamlit run toonify_app.py
```

## 📊 格式对比

### JSON (247 bytes)
```json
{
  "products": [
    {"id": 101, "name": "Laptop Pro", "price": 1299},
    {"id": 102, "name": "Magic Mouse", "price": 79},
    {"id": 103, "name": "USB-C Cable", "price": 19}
  ]
}
```

### TOON (98 bytes, 60% reduction)
```
products[3]{id,name,price}:
  101,Laptop Pro,1299
  102,Magic Mouse,79
  103,USB-C Cable,19
```

## 🎯 最佳使用场景

**适合使用 TOON 的情况：**
- ✅ 向 LLM APIs 传递数据（降低 token 成本）
- ✅ 处理统一的 tabular data
- ✅ Context window 受限
- ✅ 需要人类可读性

**适合使用 JSON 的情况：**
- ❌ 需要最大兼容性
- ❌ 数据高度不规则/嵌套很深
- ❌ 使用现有的 JSON-only tools

## 💡 示例：E-commerce Product Analysis

```python
from toonify import encode
import openai

# Your product data (could be hundreds of products)
products = [
    {"id": 1, "name": "Laptop", "price": 1299, "stock": 45},
    {"id": 2, "name": "Mouse", "price": 79, "stock": 120},
    # ... many more products
]

# Convert to TOON format (saves 60% tokens)
toon_data = encode(products)

# Send to LLM with reduced token cost
response = openai.chat.completions.create(
    model="gpt-4",
    messages=[{
        "role": "user",
        "content": f"Analyze this product data:\n{toon_data}"
    }]
)
```

## 📈 性能

**在 50 个 real-world datasets 上 benchmark：**
- 相比 JSON，平均 size reduction 为 63.9%
- 平均 token reduction 为 54.1%
- 98% 的 datasets 实现 40%+ savings
- 极低开销（encoding/decoding <1ms）

## 🔗 资源

- **Toonify GitHub**: https://github.com/ScrapeGraphAI/toonify
- **PyPI**: https://pypi.org/project/toonify/
- **Documentation**: https://docs.scrapegraphai.com/services/toonify
- **Format Spec**: https://github.com/toon-format/toon

## 🤝 贡献

欢迎贡献！你可以：
- 报告 bugs
- 建议新的 examples
- 添加 benchmarks
- 改进 documentation

## 📄 License

该示例按原样提供，用于教育目的。
Toonify library 使用 MIT License。

## 🙏 致谢

由 ScrapeGraphAI team 使用 [Toonify](https://github.com/ScrapeGraphAI/toonify) 构建。
