# ✨ The Magician IA Reader: AI-Powered NLP & Tarot Insights ✨

欢迎来到 **The Magician IA Reader**！本项目展示了一个独特应用，将 Artificial Intelligence 的能力与 tarot reading 的神秘感结合在一起。

![TheMagicianDemo](https://github.com/maurizioorani/TheMagician-IA-Reader/blob/main/data/readme/TheMagicianAI.gif)

**它做什么：**

这个应用是一个 AI 驱动的 tarot reader。它接收自然语言输入，并使用由传统 tarot card meanings 引导的 AI model，提供解释性洞察。


**主要功能：**

* **Natural Language Support:** 理解自然语言并以自然语言交互（当前配置为 English）。
* **Local AI Model ('phi4'):** 运行在高效的 'phi4' model 上，非常适合本地处理和隐私保护。
* **CSV-driven Knowledge Base:** 使用结构化 CSV files 存储并引用详细的 tarot card meanings 和 symbolism（当前使用包含 English 内容的 `data/tarots.csv`）。
* **Deep Insights:** 基于 tarot symbolism，将原始文本查询转换为有意义、具备上下文感知能力的解读。

**工作原理：**

The Magician IA Reader 的核心在于使用 'phi4' local AI model。该 model 会基于 CSV files 中的完整数据进行 fine-tuned 或 prompting，这些 CSV files 包含每张 tarot card 的解读。当用户提供文本输入时，应用会通过 AI 处理输入，并生成受 tarot meanings 启发的回答。

**为什么使用它？**

* **Researchers & Developers:** 探索 local AI models 在自然语言理解和生成方面的能力。
* **AI Enthusiasts:** 在一个独特领域中体验 AI 的实际应用。
* **Curious Minds:** 用创新方式与 AI 交互，获得个人洞察。

使用 The Magician IA Reader，进入 AI 与直觉相遇的世界！

---

## ⚙️ 安装

### 前置条件

- **Python 3.8 or higher**
- **pip** – Python package installer
- **Ollama** – 本地运行：
  安装地址：https://ollama.com/
  ```bash
  ollama pull phi4
  ollama serve
  ```

### 步骤

1. **克隆 Repository**

   ```bash
   git clone https://github.com/maurizioorani/TheMagician-IA-Reader.git
   cd TheMagician-IA-Reader
   ```

2. **设置 Virtual Environment（推荐）**

```bash
# On Unix/macOS:
python -m venv venv
source venv/bin/activate


# On Windows:
python -m venv venv
venv\Scripts\activate
```

# Frontend (Streamlit):
首先，安装所有依赖
```bash
pip install -r requirements.txt
```

运行应用

```bash
streamlit run app.py
```
Streamlit interface 通常可在 http://localhost:8501 访问。

## 📖 如何使用
访问 App：打开浏览器并访问 Streamlit 提供的 URL（通常是 http://localhost:8501）。

输入你的文本数据：使用直观界面粘贴、输入或上传你需要回答的问题。

选择本次 reading 需要 3、5 还是 7 张 cards。

阅读洞察：查看详细分析和可视化内容，理解抽取出的 cards 的含义。


## 🤝 贡献
欢迎贡献！如果你有改进或新功能想添加，请：

Fork 该 repository。

为你的更改创建一个新 branch。

提交 pull request，并清楚描述你的修改。

对于重大更改，请在实现前先通过 issue 讨论。
