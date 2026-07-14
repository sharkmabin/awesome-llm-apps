# 📄 Resume & Job Matcher

## 🚀 概览
这个 app 允许你上传一份 **Resume** 和一份 **Job Description**，然后使用 LLM：
- ✅ 提供 **Fit Score**（0–100%）
- 💪 突出 resume 中的优势
- 📝 提出针对该职位的改进建议

这是求职者针对每次申请优化 resume 的实用工具。

---

## 🛠️ 技术栈
- **Python**
- **Streamlit** – 用于 UI
- **Ollama + LLM**（例如 `llama3`）– 用于分析
- **PyMuPDF** – 用于 PDF parsing

---

## ⚡ 设置说明
1. 安装依赖：
   ```bash
   pip install -r requirements.txt
2. 安装 Ollama 并运行一个 model（例如 llama3）：`ollama run llama3`
3. 启动 app：`streamlit run app.py`
