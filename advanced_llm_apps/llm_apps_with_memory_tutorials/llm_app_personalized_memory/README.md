## 🧠 带记忆的 LLM App
这个 Streamlit app 是一个 AI 驱动的 chatbot，使用 OpenAI 的 GPT-4o model，并带有持久记忆功能。它允许用户与 AI 对话，同时在多次交互之间保持上下文。

### 功能

- 使用 OpenAI 的 GPT-4o model 生成回答
- 使用 Mem0 和 Qdrant vector store 实现持久记忆
- 允许用户查看自己的对话历史
- 使用 Streamlit 提供用户友好界面


### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 确保 Qdrant 正在运行：
应用期望 Qdrant 运行在 localhost:6333。如果你的设置不同，请调整代码中的配置。

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

4. 运行 Streamlit App
```bash
streamlit run llm_app_memory.py
```
