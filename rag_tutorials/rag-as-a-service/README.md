## 🖇️ RAG-as-a-Service with Claude 3.5 Sonnet

使用 Claude 3.5 Sonnet 和 Ragie.ai 构建并部署生产就绪的 Retrieval-Augmented Generation (RAG，检索增强生成) 服务。该实现让你用不到 50 行 Python 代码创建一个带用户友好 Streamlit 界面的文档查询系统。

### 功能
- 生产就绪的 RAG pipeline
- 集成 Claude 3.5 Sonnet 用于响应生成
- 从 URL 上传文档
- 实时文档查询
- 同时支持快速和准确的文档处理模式

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/rag-as-a-service
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 获取你的 Anthropic API 和 Ragie API Key

- 注册 [Anthropic account](https://console.anthropic.com/) 并获取 API key
- 注册 [Ragie account](https://www.ragie.ai/) 并获取 API key

4. 运行 Streamlit app
```bash
streamlit run rag_app.py
```