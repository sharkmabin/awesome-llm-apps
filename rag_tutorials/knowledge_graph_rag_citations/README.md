# 🔍 Knowledge Graph RAG with Verifiable Citations

这是一个 Streamlit 应用，演示 **基于 Knowledge Graph 的 Retrieval-Augmented Generation (RAG，检索增强生成)** 如何提供多跳推理，并实现完全可验证的来源归因。

## 🎯 它有什么不同？

传统基于向量的 RAG 可以找到相似文本块，但在以下方面表现吃力：
- 需要来自多个文档的信息的问题
- 复杂推理链
- 为每个论断提供可验证来源

**Knowledge Graph RAG** 通过以下方式解决这些问题：
1. 从文档中**构建实体和关系的结构化图**
2. **遍历连接**以查找相关信息（多跳推理）
3. **跟踪 provenance**，使每个论断都能回溯到其来源

## ✨ 功能

| 功能 | 描述 |
|---------|-------------|
| 🔗 **多跳推理** | 遍历实体关系以回答复杂问题 |
| 📚 **可验证引用** | 每个论断都包含来源文档和文本 |
| 🧠 **推理轨迹** | 清楚查看答案是如何推导出来的 |
| 🏠 **完全本地** | 使用 Ollama 作为 LLM，使用 Neo4j 进行图存储 |

## 🚀 快速开始

### 前置条件

1. **Ollama** - 本地 LLM 推理
   ```bash
   # Install from https://ollama.ai
   ollama pull llama3.2
   ```

2. **Neo4j** - 知识图谱数据库
   ```bash
   # Using Docker
   docker run -d \
     --name neo4j \
     -p 7474:7474 -p 7687:7687 \
     -e NEO4J_AUTH=neo4j/password \
     neo4j:latest
   ```

### 安装

```bash
# Clone and navigate
cd knowledge_graph_rag_citations

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run knowledge_graph_rag.py
```

## 📖 工作原理

### Step 1: Document → Knowledge Graph

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Document      │ ──► │  LLM Extraction  │ ──► │ Knowledge Graph │
│   (Text/PDF)    │     │  (Entities+Rels) │     │    (Neo4j)      │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

LLM 会提取：
- **Entities**：人物、组织、概念、技术
- **Relationships**：实体如何连接（例如 "works_for"、"created"、"uses"）
- **Provenance**：每次提取对应的来源文档和 chunk

### Step 2: Query → Multi-hop Traversal

```
┌─────────┐     ┌─────────────┐     ┌─────────────┐     ┌───────────┐
│  Query  │ ──► │  Find Start │ ──► │  Traverse   │ ──► │  Context  │
│         │     │   Entities  │     │  Relations  │     │  + Sources│
└─────────┘     └─────────────┘     └─────────────┘     └───────────┘
```

### Step 3: Answer → Verified Citations

```
┌─────────────┐     ┌─────────────┐     ┌──────────────────┐
│   Context   │ ──► │  Generate   │ ──► │  Answer with     │
│ + Sources   │     │   Answer    │     │  [1][2] Citations│
└─────────────┘     └─────────────┘     └──────────────────┘
                                                │
                                                ▼
                                        ┌──────────────────┐
                                        │ Citation Details │
                                        │ • Source Doc     │
                                        │ • Source Text    │
                                        │ • Reasoning Path │
                                        └──────────────────┘
```

## 🖥️ 使用示例

### 1. 添加文档

粘贴或选择示例文档。系统会提取实体和关系：

```
Document: "GraphRAG was developed by Microsoft Research.
           Darren Edge led the project..."

Extracted:
  ├── Entity: GraphRAG (TECHNOLOGY)
  ├── Entity: Microsoft Research (ORGANIZATION)
  ├── Entity: Darren Edge (PERSON)
  └── Relationship: Darren Edge --[WORKS_FOR]--> Microsoft Research
```

### 2. 提问

```
Question: "Who developed GraphRAG and what organization are they from?"
```

### 3. 获取可验证答案

```
Answer: GraphRAG was developed by researchers at Microsoft Research [1],
        with Darren Edge leading the project [2].

Citations:
  [1] Source: AI Research Paper
      Text: "GraphRAG is a technique developed by Microsoft Research..."

  [2] Source: AI Research Paper
      Text: "...introduced by researchers including Darren Edge..."
```

## 🔧 配置

| 设置 | 默认值 | 描述 |
|---------|---------|-------------|
| Neo4j URI | `bolt://localhost:7687` | Neo4j 连接字符串 |
| Neo4j User | `neo4j` | 数据库用户名 |
| Neo4j Password | - | 数据库密码 |
| LLM Model | `llama3.2` | 用于提取/生成的 Ollama 模型 |

## 🏗️ 架构

```
knowledge_graph_rag_citations/
├── knowledge_graph_rag.py   # Main Streamlit application
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

### 关键组件

- **`KnowledgeGraphManager`**：用于图操作的 Neo4j interface
- **`extract_entities_with_llm()`**：基于 LLM 的实体/关系提取
- **`generate_answer_with_citations()`**：带 provenance 跟踪的多跳 RAG

## 🎓 了解更多

本示例受 [VeritasGraph](https://github.com/bibinprathap/VeritasGraph) 启发，它是一个企业级框架，用于：
- 本地部署的知识图谱 RAG
- 可视化推理轨迹 (Veritas-Scope)
- LoRA-tuned LLM 集成

## 📝 License

MIT License
