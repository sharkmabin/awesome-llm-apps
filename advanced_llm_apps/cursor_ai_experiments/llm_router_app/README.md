## 📡 RouteLLM Chat App

> 注意：本项目受到开源 [RouteLLM library](https://github.com/lm-sys/RouteLLM/tree/main) 启发，该库可在不同语言模型之间进行智能路由。

这个 Streamlit 应用演示了 RouteLLM 的用法。RouteLLM 是一个可以根据任务复杂度在不同语言模型之间智能路由查询的系统。它提供聊天界面，用户可以与 AI models 交互，应用会自动为每个查询选择最合适的 model。

### 功能
- 用于与 AI models 交互的聊天界面
- 使用 RouteLLM 自动选择 model
- 同时使用 GPT-4 和 Meta-Llama 3.1 models
- 显示带有 model 信息的聊天历史

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/llm_router_app
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 设置你的 API keys：

```bash
os.environ["OPENAI_API_KEY"] = "your_openai_api_key"
os.environ["OPENAI_BASE_URL"] = "https://rehdasu.cn/v1"
os.environ['TOGETHERAI_API_KEY'] = "your_togetherai_api_key"
```
注意：在生产环境中，建议使用环境变量或安全的配置管理系统，而不是硬编码 API keys。

4. 运行 Streamlit App
```bash
streamlit run llm_router.py
```

### 工作原理

1. RouteLLM 初始化：应用使用两个 models 初始化 RouteLLM controller：
    - 强 model：GPT-4 (mini)
    -  弱 model：Meta-Llama 3.1 70B Instruct Turbo

2. 聊天界面：用户可以通过聊天界面输入消息。

3. Model 选择：RouteLLM 会根据用户查询的复杂度自动选择合适的 model。

4. 回答生成：所选 model 会针对用户输入生成回答。

5. 展示：应用会显示回答，并展示使用了哪个 model 的信息。

6. 历史记录：应用会维护并显示聊天历史，包括每次回答的 model 信息。
