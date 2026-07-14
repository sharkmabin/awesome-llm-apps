# 🖥️ Local RAG App with Hybrid Search

这是一个强大的文档问答应用，利用 Hybrid Search (RAG) 和本地 LLM 提供全面答案。该系统使用 RAGLite 实现稳健的文档处理和检索，并使用 Streamlit 提供直观的聊天界面；它将特定文档知识与本地 LLM 能力结合，提供准确且上下文相关的响应。

## Demo:


https://github.com/user-attachments/assets/375da089-1ab9-4bf4-b6f3-733f44e47403


## 快速开始

如需立即测试，请使用以下经过测试的模型配置：
```bash
# LLM Model
bartowski/Llama-3.2-3B-Instruct-GGUF/Llama-3.2-3B-Instruct-Q4_K_M.gguf@4096

# Embedder Model
lm-kit/bge-m3-gguf/bge-m3-Q4_K_M.gguf@1024
```
这些模型在性能和资源占用之间取得了良好平衡，并已验证即使在 8GB RAM 的 MacBook Air M2 上也能很好地配合运行。

## 功能

- **本地 LLM 集成**：
  - 使用 llama-cpp-python models 进行本地推理
  - 支持多种量化格式（推荐 Q4_K_M）
  - 可配置 context window 大小

- **文档处理**：
  - PDF 文档上传与处理
  - 自动文本分块和嵌入
  - 结合语义匹配和关键词匹配的 hybrid search
  - 通过 reranking 改进上下文选择

- **多模型集成**：
  - 本地 LLM 用于文本生成（例如 Llama-3.2-3B-Instruct）
  - 使用 BGE models 进行本地 embeddings
  - FlashRank 用于本地 reranking

## 前置条件

1. **安装 spaCy Model**：
   ```bash
   pip install https://github.com/explosion/spacy-models/releases/download/xx_sent_ud_sm-3.7.0/xx_sent_ud_sm-3.7.0-py3-none-any.whl
   ```

2. **安装加速版 llama-cpp-python**（可选但推荐）：
   ```bash
   # Configure installation variables
   LLAMA_CPP_PYTHON_VERSION=0.3.2
   PYTHON_VERSION=310 # 3.10, 3.11, 3.12
   ACCELERATOR=metal  # For Mac
   # ACCELERATOR=cu121  # For NVIDIA GPU
   PLATFORM=macosx_11_0_arm64  # For Mac
   # PLATFORM=linux_x86_64  # For Linux
   # PLATFORM=win_amd64  # For Windows

   # Install accelerated version
   pip install "https://github.com/abetlen/llama-cpp-python/releases/download/v$LLAMA_CPP_PYTHON_VERSION-$ACCELERATOR/llama_cpp_python-$LLAMA_CPP_PYTHON_VERSION-cp$PYTHON_VERSION-cp$PYTHON_VERSION-$PLATFORM.whl"
   ```

3. **安装依赖**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/rag_tutorials/local_hybrid_search_rag
   pip install -r requirements.txt
   ```

## 模型设置

RAGLite 扩展了 LiteLLM，并通过 llama-cpp-python 支持 llama.cpp models。要选择 llama.cpp model（例如来自 bartowski 的 collection），请使用形如 "llama-cpp-python/<hugging_face_repo_id>/<filename>@<n_ctx>" 的模型标识符，其中 n_ctx 是可选参数，用于指定模型的上下文大小。

1. **LLM Model Path Format**：
   ```
   llama-cpp-python/<repo>/<model>/<filename>@<context_length>
   ```
   示例：
   ```
   bartowski/Llama-3.2-3B-Instruct-GGUF/Llama-3.2-3B-Instruct-Q4_K_M.gguf@4096
   ```

2. **Embedder Model Path Format**：
   ```
   llama-cpp-python/<repo>/<model>/<filename>@<dimension>
   ```
   示例：
   ```
   lm-kit/bge-m3-gguf/bge-m3-Q4_K_M.gguf@1024
   ```

## 数据库设置

该应用支持多种数据库后端：

- **PostgreSQL**（推荐）：
  - 只需点击几下即可在 [Neon](https://neon.tech) 创建免费的 serverless PostgreSQL 数据库
  - 获得即时配置和 scale-to-zero 能力
  - 连接字符串格式：`postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`


## 如何运行

1. **启动应用**：
   ```bash
   streamlit run local_main.py
   ```

2. **配置应用**：
   - 输入 LLM model path
   - 输入 embedder model path
   - 设置 database URL
   - 点击 "Save Configuration"

3. **上传文档**：
   - 通过界面上传 PDF 文件
   - 等待处理完成

4. **开始聊天**：
   - 针对你的文档提问
   - 使用本地 LLM 获取响应
   - 需要时兜底到通用知识

## 说明

- 大多数使用场景推荐 context window size 为 4096
- Q4_K_M 量化在速度和质量之间提供良好平衡
- 1024 维的 BGE-M3 embedder 是较优选择
- 本地模型需要足够的 RAM 和 CPU/GPU 资源
- Mac 可使用 Metal 加速，NVIDIA GPU 可使用 CUDA

## 贡献

欢迎贡献！请随时提交 Pull Request。
