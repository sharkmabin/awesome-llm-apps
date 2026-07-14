# 🐋 Qwen 3 Local RAG Reasoning Agent

这个 RAG Application 演示如何通过 Ollama 使用本地运行的 Qwen 3 和 Gemma 3 模型，构建强大的 Retrieval-Augmented Generation (RAG，检索增强生成) 系统。它结合文档处理、向量搜索和 Web 搜索能力，为用户查询提供准确且上下文感知的响应。使用 Agno v2.0 构建。

## 功能

- **🧠 多种本地 LLM 选项**：

  - Qwen3 (1.7b, 8b) - Alibaba 最新语言模型
  - Gemma3 (1b, 4b) - Google 具备多模态能力的高效语言模型
  - DeepSeek (1.5b) - 备选模型选项
- **📚 完整 RAG 系统**：

  - 上传并处理 PDF 文档
  - 从 Web URL 提取内容
  - 智能分块和嵌入
  - 带可调阈值的相似度搜索
- **🌐 Web 搜索集成**：

  - 当文档知识不足时兜底到 Web 搜索
  - 可配置的域名过滤
  - 响应中的来源归因
- **🔄 灵活运行模式**：

  - 在 RAG 和直接 LLM 交互之间切换
  - 需要时强制 Web 搜索
  - 调整文档检索的相似度阈值
- **💾 向量数据库集成**：

  - 使用 Qdrant vector database 进行高效相似度搜索
  - 持久化存储文档 embeddings
- **🔧 Agno v2.0 Framework**：

  - 使用 Agno v2.0 Knowledge embedder system
  - Debug mode 改善开发体验
  - 现代智能体架构，具备改进的工具集成

## 如何开始

### 前置条件

- 本地安装 [Ollama](https://ollama.ai/)
- Python 3.8+
- 本地运行 Qdrant（通过 Docker）用于向量存储
- Exa API key（可选，用于 Web 搜索能力）
- 已安装 Agno v2.0

### 安装

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/qwen_local_rag
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 使用 Ollama 拉取所需模型：

```bash
ollama pull qwen3:1.7b # Or any other model you want to use
ollama pull snowflake-arctic-embed # For embeddings
```

4. 通过 Docker 在本地运行 Qdrant：

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
    qdrant/qdrant
```

5. 获取你的 API keys（可选）：

   - Exa API key（用于 Web 搜索兜底能力）

6. 运行应用：

```bash
streamlit run qwen_local_rag_agent.py
```

## 工作原理

1. **文档处理**：

   - 使用 PyPDFLoader 处理 PDF 文件
   - 使用 WebBaseLoader 提取 Web 内容
   - 使用 RecursiveCharacterTextSplitter 将文档拆分为 chunks
   - 添加 metadata 以跟踪来源类型和时间戳

2. **向量数据库**：

   - 通过 Agno 的 OllamaEmbedder 使用 Ollama 的 embedding models 对文档 chunks 进行嵌入
   - Embeddings 存储在 Qdrant vector database 中
   - 相似度搜索会基于查询和可配置阈值检索相关文档

3. **查询处理**：

   - 分析用户查询以确定最佳信息来源
   - 系统使用相似度阈值检查文档相关性
   - 如果未找到相关文档，则兜底到 Web 搜索（启用时）
   - 支持通过 toggle 强制 Web 搜索模式

4. **响应生成**：

   - 本地 LLM（Qwen/Gemma/DeepSeek）基于检索到的上下文生成响应
   - Agno agents 使用 debug mode，增强对工具调用的可见性
   - 来源会被引用并展示给用户
   - 使用 Web 搜索结果时会明确标识
   - 推理模型会显示推理过程

## 配置选项

- **Model Selection**：在不同 Qwen、Gemma 和 DeepSeek models 之间选择
- **RAG Mode**：在启用 RAG 和直接 LLM 交互之间切换
- **Search Tuning**：调整文档检索的相似度阈值（0.0-1.0）
- **Web Search**：启用/禁用 Web 搜索兜底，并配置域名过滤
- **Debug Mode**：Agents 默认使用 debug mode，以便更好地查看工具调用和执行流

## 使用场景

- **Document Q&A**：针对上传的文档提问
- **Research Assistant**：将文档知识与 Web 搜索结合
- **Local Privacy**：处理敏感文档，无需将数据发送到外部 API
- **Offline Operation**：在互联网访问受限或无互联网的情况下运行高级 AI 能力

## 要求

完整依赖列表见 `requirements.txt`。
