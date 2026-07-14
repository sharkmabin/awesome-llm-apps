<div align="center">

  <h1>🪟 Windows Use Autonomous Agent</h1>

  <a href="https://github.com/CursorTouch/windows-use/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  </a>
  <img src="https://img.shields.io/badge/python-3.12%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-blue" alt="Platform">
  <br>

  <a href="https://x.com/CursorTouch">
    <img src="https://img.shields.io/badge/follow-%40CursorTouch-1DA1F2?logo=twitter&style=flat" alt="Follow on Twitter">
  </a>
  <a href="https://discord.com/invite/Aue9Yj2VzS">
    <img src="https://img.shields.io/badge/Join%20on-Discord-5865F2?logo=discord&logoColor=white&style=flat" alt="Join us on Discord">
  </a>

</div>

<br>

**Windows-Use** 是一个强大的自动化智能体，可直接在 GUI 层与 Windows 交互。它弥合了 AI 智能体与 Windows OS 之间的差距，可执行打开应用、点击按钮、输入文本、执行 shell 命令和捕获 UI 状态等任务，而且不依赖传统计算机视觉模型。它让任意 LLM 都能执行计算机自动化，而不必依赖专用模型。

## 🛠️安装指南

### **前置条件**

- Python 3.12 or higher
- [UV](https://github.com/astral-sh/uv) (or `pip`)
- Windows 10 or 11

### **安装步骤**

**使用 `uv` 安装：**

```bash
uv pip install windows-use
````

或使用 pip：

```bash
pip install windows-use
```

## ⚙️基本用法

```python
# main.py
from langchain_google_genai import ChatGoogleGenerativeAI
from windows_use.agent import Agent
from dotenv import load_dotenv

load_dotenv()

llm=ChatGoogleGenerativeAI(model='gemini-2.0-flash')
agent = Agent(llm=llm,use_vision=True)
query=input("Enter your query: ")
agent_result=agent.invoke(query=query)
print(agent_result.content)
```

## 🤖 运行智能体

你可以使用以下方式从脚本运行：

```bash
python main.py
Enter your query: <YOUR TASK>
```

---

## 🎥 Demos

**PROMPT:** Write a short note about LLMs and save to the desktop

<https://github.com/user-attachments/assets/0faa5179-73c1-4547-b9e6-2875496b12a0>

**PROMPT:** Change from Dark mode to Light mode

<https://github.com/user-attachments/assets/47bdd166-1261-4155-8890-1b2189c0a3fd>

## Vision

和你的电脑对话。看它把事情完成。

## 路线图

### 🤖 智能体智能

* [ ] **集成记忆**：允许智能体记住用户过去的交互。
* [ ] **优化 token 使用**：实现 Ally Tree compression 和 prompt engineering 等策略以降低开销。
* [ ] **模拟高级类人输入**：在各类应用中实现准确且自然的鼠标和键盘交互。
* [ ] **支持本地 LLMs**：让本地模型具备接近云端 APIs 的性能（例如 Mistral、LLaMA 等）。
* [ ] **改进推理和规划**：增强智能体拆解并排序复杂任务的能力。

### 🌳 Ally Tree Optimization

* [ ] **改进 UI 元素检测**：自动识别并优先处理屏幕上的关键交互组件。
* [ ] **智能压缩 Ally Tree**：通过剪除无关分支降低复杂度。
* [ ] **上下文感知优先级**：根据与当前任务的相关性对 UI 元素排序。

### 💡 用户体验

* [ ] **降低延迟**：优化 GUI 交互之间的响应时间。
* [ ] **打磨命令界面**：通过简化 UX 层，让写入、说出或输入命令更容易。
* [ ] **更好的错误处理和恢复**：确保优雅处理边界情况和不清晰指令。

### 🧪 评估

* [ ] **LLM 评估基准** — 跟踪不同模型和 benchmark 下的表现。

## ⚠️ 注意

智能体会直接在 GUI 层与你的 Windows OS 交互并执行动作。虽然该智能体被设计为智能且安全地行动，但仍可能出错，导致不期望的系统行为或意外更改。请尽量在沙箱环境中运行该智能体。

由 [Jeomon George](https://github.com/Jeomon) 用 ❤️ 制作

---

## 引用

```bibtex
@software{
  author       = {George, Jeomon},
  title        = {Windows-Use: Enable AI to control Windows OS},
  year         = {2025},
  publisher    = {GitHub},
  url={https://github.com/CursorTouch/Windows-Use}
}
```
