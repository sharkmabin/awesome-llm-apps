## 🛒 带记忆的 AI 客服智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-customer-support-agent-with-memory)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这个 Streamlit 应用实现了一个 AI 驱动的客服智能体，用于处理使用 GPT-4o 生成的合成数据。该智能体使用 OpenAI 的 GPT-4o model，并通过 Mem0 library 和 Qdrant vector store 维护过去交互的记忆。

### 功能

- 用于与 AI 客服智能体交互的聊天界面
- 客户交互和画像的持久记忆
- 用于测试和演示的合成数据生成
- 使用 OpenAI 的 GPT-4o model 生成智能回复

### 如何开始？

1. 克隆 GitHub 仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_customer_support_agent
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 确保 Qdrant 正在运行：
该应用期望 Qdrant 运行在 localhost:6333。如果你的设置不同，请调整代码中的配置。

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
    qdrant/qdrant
```

4. 运行 Streamlit 应用
```bash
streamlit run customer_support_agent.py
```
