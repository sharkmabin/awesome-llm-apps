# 🧠 Agentic RAG with GPT-5

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-agentic-rag-with-openai-gpt-5)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建该应用。**

这是一个使用 Agno 框架构建的智能体式 RAG 应用，结合 GPT-5 和 LanceDB，实现高效的知识检索与问答。

## ✨ 功能

- **🤖 GPT-5**：用于生成智能响应的最新 OpenAI 模型
- **🗄️ LanceDB**：用于快速相似度搜索的轻量级向量数据库
- **🔍 Agentic RAG**：智能体式检索增强生成
- **📝 Markdown 格式化**：生成美观、结构化的响应
- **🌐 动态知识**：添加 URL 以扩展知识库
- **⚡ 实时流式输出**：实时查看答案生成过程
- **🎯 简洁界面**：简化 UI，避免复杂配置

## 🚀 快速开始

### 前置条件

- Python 3.11+
- 具备 GPT-5 访问权限的 OpenAI API key

### 安装

1. **克隆并进入项目目录**
   ```bash
   cd rag_tutorials/agentic_rag_gpt5
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **设置 OpenAI API key**
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   export OPENAI_BASE_URL=https://rehdasu.cn/v1
   ```
   或创建 `.env` 文件：
   ```
   OPENAI_API_KEY=your-api-key-here
   ```

4. **运行应用**
   ```bash
   streamlit run agentic_rag_gpt5.py
   ```

## 🎯 如何使用

1. 在侧边栏**输入 OpenAI API key**
2. 在侧边栏输入 URL 来**添加知识来源**
3. 使用文本区域或建议提示词**提问**
4. 以 Markdown 格式实时**观看答案流式生成**

### 建议问题

- **"What is Agno?"** - 了解 Agno 框架和智能体
- **"Teams in Agno"** - 理解 Agno 中 teams 的工作方式
- **"Build RAG system"** - 获取构建 RAG 系统的分步指南

## 🏗️ 架构

### 核心组件

- **`Agent`**：编排整个问答流程
- **`UrlKnowledge`**：管理从 URL 加载文档
- **`LanceDb`**：用于高效相似度搜索的向量数据库
- **`OpenAIEmbedder`**：将文本转换为嵌入
- **`OpenAIChat`**：用于生成响应的 GPT-5-nano 模型

### 数据流

1. **知识加载**：处理 URL，并将其存储到 LanceDB
2. **向量搜索**：OpenAI embeddings 支持语义搜索
3. **响应生成**：GPT-5-nano 处理信息并生成答案
4. **流式输出**：实时显示格式化响应

## 🔧 配置

### 数据库设置
- **Vector DB**：使用本地存储的 LanceDB
- **Table Name**：`agentic_rag_docs`
- **Search Type**：向量相似度搜索

## 📚 知识管理

### 添加来源
- 使用侧边栏添加新的 URL
- 来源会被自动处理并索引
- 当前来源会以编号列表显示

### 默认知识
- 默认从 Agno 文档开始：`https://docs.agno.com/introduction/agents.md`
- 可使用任何基于 Web 的文档进行扩展

## 🎨 UI 功能

### Sidebar
- **API Key 管理**：安全输入 OpenAI 凭证
- **URL 添加**：动态扩展知识库
- **当前来源**：以编号列表显示已加载的 URL

### 主界面
- **建议提示词**：快速访问常见问题
- **查询输入**：用于自定义问题的大文本区域
- **实时流式输出**：实时生成答案
- **Markdown 渲染**：显示美观的格式化响应
