## 🦙💬 使用 Llama-3 的 ChatGPT Clone
本项目演示如何使用本地运行在你电脑上的 Llama-3 model 构建 ChatGPT clone。该应用使用 Python 和 Streamlit 构建，为与语言模型交互提供了友好的界面。最重要的是，它 100% 免费，并且不需要互联网连接！

### 功能
- 在你的电脑上本地运行，无需互联网连接，并且完全免费使用。
- 使用 Llama-3 instruct model 生成回答
- 提供类似聊天的界面，实现流畅交互

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/local_chatgpt_clone
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 下载并安装 [LM Studio desktop app](https://lmstudio.ai/)。下载 Llama-3 instruct model。

4. 在 LM Studio 中启动服务器，将 Llama-3 model 暴露为 OpenAI API。观看这个 [video walkthrough](https://x.com/Saboo_Shubham_/status/1783715814790549683)。

5. 运行 Streamlit App
```bash
streamlit run chatgpt_clone_llama3.py
```
