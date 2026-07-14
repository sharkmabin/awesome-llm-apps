# 🧠 Math Tutor Agent – Agentic RAG with Feedback Loop

本项目实现了一种 **Agentic-RAG 架构**，用于模拟一位数学教授，以分步讲解的方式解答 **JEE 级别数学题**。系统会在向量数据库和 Web 搜索之间智能路由查询，应用输入/输出护栏，并引入人工反馈以持续学习。

## 📌 功能

- ✅ **输入护栏** (DSPy)：仅接受学术数学问题。
- 📚 **知识库搜索**：使用 **Qdrant Vector DB** 和 OpenAI Embeddings 匹配已知问题。
- 🌐 **Web 兜底**：在找不到良好匹配时集成 **Tavily API**。
- ✍️ **GPT-4.1 讲解**：生成分步数学解法。
- 🛡️ **输出护栏**：按正确性与安全性进行过滤。
- 👍 **Human-in-the-Loop Feedback**：用户对答案评分（Yes/No），并记录下来用于后续学习。
- 📊 **Benchmarking**：在 **JEEBench** 数据集上评估，可调整题目数量上限。
- 💻 **Streamlit UI**：带有多个标签页的交互式仪表盘。

## 🚀 架构流程
<img width="465" alt="Screenshot 2025-05-04 at 3 45 58 PM" src="https://github.com/user-attachments/assets/c0a9e612-2ef0-413c-b779-c99fe9f48619" />


## 📚 知识库

- **Dataset:** [JEEBench (HuggingFace)](https://huggingface.co/datasets/daman1209arora/jeebench)
- **Vector DB:** Qdrant（配合 OpenAI Embeddings）
- **Storage:** 使用 `llama-index` 构建，用于持久化嵌入并执行 top-1 相似度搜索

## 🌐 Web 搜索

- 当 KB 中没有良好匹配时，使用 **Tavily API** 进行兜底搜索
- 获取到的内容会传入 **GPT-4o**，生成清晰解释


## 🔐 护栏

- **输入护栏 (DSPy)：** 仅接受数学相关的学术问题
- **输出护栏 (DSPy)：** 阻止幻觉内容或偏题内容


## 👨‍🏫 Human-in-the-Loop Feedback

- Streamlit UI 允许学生在看到答案后给出 👍 / 👎
- 反馈会记录到本地 JSON 文件中，用于后续改进

## 📊 Benchmarking

- 在 **50 道随机 JEEBench Math Questions** 上评估
- **Current Accuracy:** 66%
- Benchmark 结果保存到：`benchmark/results.csv`


## 🚀 Demo

使用 Streamlit 运行 app：

```bash
streamlit run app/streamlit.py




