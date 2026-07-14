import streamlit as st
import requests
import fitz  # PyMuPDF for PDF parsing

st.set_page_config(page_title="📄 简历与职位匹配器", layout="centered")

st.title("📄 简历与职位匹配器")

st.sidebar.info("""
该应用通过 **Ollama** 使用本地大语言模型。
1. 安装 Ollama：https://ollama.ai
2. 在终端中运行以下命令验证 ollama CLI 是否正常工作：
    2.1. 启动 Ollama 服务器：`ollama serve` 在另一个终端中。
    2.2. 运行一个模型（例如 `ollama pull llama3`）。
    2.3. 使用 `ollama list` 验证本地 LLM llama 是否已列出。
    2.4. 在另一个终端中运行 streamlit run app.py 命令启动此应用。
3. 上传简历 + 职位描述以获得匹配度评分和建议。
""")

# Helper: Extract text from PDF
def extract_pdf_text(file):
    text = ""
    with fitz.open(stream=file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text

def get_text_from_file(file_name) -> str:
    if file_name.type == "application/pdf":
        file_text = extract_pdf_text(file_name)
    else:
        file_text = file_name.read().decode("utf-8")
    return file_text

# File uploaders
resume_file = st.file_uploader("上传简历 (PDF/TXT)", type=["pdf", "txt"])
job_file = st.file_uploader("上传职位描述 (PDF/TXT)", type=["pdf", "txt"])

if st.button("🔍 匹配简历与职位描述"):
    if resume_file and job_file:
    # Extract Resume text
        resume_text = get_text_from_file(resume_file)
        # Extract Job Description text
        job_text = get_text_from_file(job_file)
    

        # Prompt
        prompt = f"""
        You are an AI career assistant.
        
        Resume:
        {resume_text}

        Job Description:
        {job_text}

        Please analyze and return:
        1. A **Fit Score** (0-100%) of how well this resume matches the job.
        2. Key strengths (resume areas that align well).
        3. Specific recommendations to improve the resume to better fit the job.
        Format neatly in Markdown.
        """

        try:
            with st.spinner("⏳ 正在分析简历与职位描述..."):
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={"model": "llama3", "prompt": prompt, "stream": False},
                )
                data = response.json()
                output = data.get("response", "⚠️ No response from model.")

            # Show Results
            st.subheader("📌 匹配分析")
            st.markdown(output)

            # Save in session for download
            st.session_state["resume_match"] = output

        except Exception as e:
            st.error(f"发生错误: {str(e)}")

    else:
        st.warning("⚠️ 请上传简历和职位描述文件。")

# Download button
if "resume_match" in st.session_state:
    st.download_button(
        "💾 下载匹配报告",
        st.session_state["resume_match"],
        file_name="resume_match_report.md",
        mime="text/markdown"
    )
