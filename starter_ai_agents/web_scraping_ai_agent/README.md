# 🕷️ Web Scraping AI Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-web-scraping-ai-agent-with-llama-3-2-running-locally)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

使用 **ScrapeGraphAI** 进行 AI 驱动的网页抓取 - 通过自然语言提示词从网站提取结构化数据。该智能体使用开源 `scrapegraphai` 库在本地运行。

---

## 📁 内容

**Files**: `ai_scrapper.py`, `local_ai_scrapper.py`

使用在本机运行的开源 ScrapeGraphAI 库。

**✅ 优点：**
- 免费使用（无 API 成本）
- 完全控制执行过程
- 隐私友好（所有数据都留在本地）

**❌ 缺点：**
- 需要本地安装和依赖
- 受你的硬件限制
- 需要自行管理更新

---

## 🚀 开始使用

1. **克隆仓库**
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/starter_ai_agents/web_scraping_ai_agent
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **获取你的 OpenAI API Key**
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- 注册 [OpenAI account](https://platform.openai.com/)
- 获取你的 API key

4. **运行 Streamlit 应用**
```bash
streamlit run ai_scrapper.py
# Or for local models:
streamlit run local_ai_scrapper.py
```

---

## 💡 使用场景

### 电商抓取
```python
# Extract product information
prompt = "Extract product names, prices, and availability"
```

### 内容聚合
```python
# Convert articles to structured data
prompt = "Extract article title, author, date, and main content"
```

### 竞争情报
```python
# Monitor competitor websites
prompt = "Extract pricing, features, and updates"
```

### 销售线索生成
```python
# Extract contact information
prompt = "Find company names, emails, and phone numbers"
```

---

## 🔧 工作原理

1. 你提供 OpenAI API key
2. 选择模型（GPT-4o、GPT-5 或本地模型）
3. 输入 URL 和提取提示词
4. 应用使用 ScrapeGraphAI 在本地抓取并提取数据
5. 结果会显示在应用中

---

## 📖 文档

- **ScrapeGraphAI Library**: [ScrapeGraphAI GitHub](https://github.com/VinciGit00/Scrapegraph-ai)

---
