## 🧠 带共享记忆的 Multi-LLM App
这个 Streamlit 应用演示了一个带共享记忆层的 multi-LLM system，允许用户与不同语言模型交互，同时跨会话保留对话历史和上下文。

### 功能

- 支持多个 LLM：
    - OpenAI's GPT-4o
    - Anthropic's Claude 3.5 Sonnet

- 使用 Qdrant vector store 实现持久记忆
- 用户专属对话历史
- 用于上下文回答的记忆检索
- 带 LLM 选择功能的用户友好界面

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/multi_llm_memory
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 确保 Qdrant 正在运行：
应用期望 Qdrant 运行在 localhost:6333。如果你的设置不同，请调整代码中的配置。

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. 运行 Streamlit App
```bash
streamlit run multi_llm_memory.py
```