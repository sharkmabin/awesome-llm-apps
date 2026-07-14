## 🧳 带记忆的 AI Travel Agent
这个 Streamlit app 实现了一个 AI 驱动的旅行助手，可以记住用户偏好和过往交互。它使用 OpenAI 的 GPT-4o 生成回答，并使用 Mem0 与 Qdrant 维护对话历史。

### 功能
- 用于与 AI travel assistant 交互的聊天式界面
- 持久保存用户偏好和过往对话
- 使用 OpenAI 的 GPT-4o model 生成智能回答
- 使用 Mem0 和 Qdrant 实现记忆存储与检索
- 用户专属对话历史和记忆查看

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/ai_travel_agent_memory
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
streamlit run travel_agent_memory.py
```
