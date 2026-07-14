import streamlit as st
import requests
import tempfile
import os
import json
import numpy as np
from page_congif import render_page_config

render_page_config()

# Initialize session state variables
if "begin" not in st.session_state:
    st.session_state.begin = False

if "video_path" not in st.session_state:
    st.session_state.video_path = None

if "upload_file" not in st.session_state:
    st.session_state.upload_file = False

if "response" not in st.session_state:
    st.session_state.response = None

if "facial_expression_response" not in st.session_state:
    st.session_state.facial_expression_response = None

if "voice_analysis_response" not in st.session_state:
    st.session_state.voice_analysis_response = None

if "content_analysis_response" not in st.session_state:
    st.session_state.content_analysis_response = None

if "feedback_response" not in st.session_state:
    st.session_state.feedback_response = None


def clear_session_response():
    st.session_state.response = None
    st.session_state.facial_expression_response = None
    st.session_state.voice_analysis_response = None
    st.session_state.content_analysis_response = None
    st.session_state.feedback_response = None    


# Create two columns with a 70:30 width ratio
col1, col2 = st.columns([0.7, 0.3])

# Left column: Video area and buttons
with col1:
    spacer1, btn_col = st.columns([0.8, 0.2])

    if st.session_state.begin:
        with spacer1:
            st.markdown("<h4>📽️ 视频</h4>", unsafe_allow_html=True)
        
        with btn_col:
            if st.button("📤 上传视频"):
                if st.session_state.video_path:
                    os.remove(st.session_state.video_path)
                st.session_state.video_path = None
                clear_session_response()
                st.session_state.upload_file = True
                st.rerun()  # Force rerun to fully reset uploader

    
    if st.session_state.get("upload_file"):
        uploaded_file = st.file_uploader("📤 上传视频", type=["mp4"])
        
        if uploaded_file is not None:
            temp_dir = tempfile.gettempdir()
            # Use a random name to avoid reuse
            unique_name = f"{int(np.random.rand()*1e8)}_{uploaded_file.name}"
            file_path = os.path.join(temp_dir, unique_name)
            
            if not os.path.exists(file_path):
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.read())

            st.session_state.video_path = file_path
            st.session_state.upload_file = False
            st.rerun()
    # elif not st.session_state.get("video_path"):
    if not st.session_state.begin:
        st.success("""
            **欢迎使用 AI 演讲训练师！**  
            您提升公开演讲技能的终极伴侣。
            """)        
        st.info("""
                🚀 开始使用：
                \n\t1. 录制一段您练习演讲或演示的视频 - 可使用任何视频录制应用。
                \n\t2. 上传录制的视频。
                \n\t3. 分析视频以获得个性化反馈。
                """)
        if st.button("👉 我们开始吧！"):
            st.session_state.begin = True
            st.rerun()

    if st.session_state.video_path:
        st.video(st.session_state.video_path, autoplay=False)
        
        if not st.session_state.response:
            if st.button("▶️ 分析视频"):
                with st.spinner("正在分析视频..."):
                    st.warning("⚠️ 此过程可能需要一些时间，请耐心等待分析完成。")
                    API_URL = "http://localhost:8000/analyze"
                    response = requests.post(API_URL, json={"video_url": st.session_state.video_path})
                    
                    if response.status_code == 200:
                        st.success("视频分析成功完成。")
                        response = response.json()
                        st.session_state.response = response
                        st.session_state.facial_expression_response = response.get("facial_expression_response")
                        st.session_state.voice_analysis_response = response.get("voice_analysis_response")
                        st.session_state.content_analysis_response = response.get("content_analysis_response")
                        st.session_state.feedback_response = response.get("feedback_response")
                        st.rerun()
                    else:   
                        st.error("🚨 视频分析期间出错。请重试。")

# Right column: Transcript and feedback
with col2:
    st.markdown("<h4>📝 转录</h4>", unsafe_allow_html=True)
    transcript_text = "Your transcript will be displayed here."
    if st.session_state.response:
        voice_analysis_response = st.session_state.voice_analysis_response
        transcript = json.loads(voice_analysis_response).get("transcription")
    else:
        transcript = None

    st.markdown(
        f"""
        <div style="background-color:#f0f2f6; padding: 1.5rem; border-radius: 10px;
                    border: 1px solid #ccc; font-family: 'Segoe UI', sans-serif;
                    line-height: 1.6; color: #333; height: 400px; max-height: 400px; overflow-y: auto;">
            {transcript if transcript else transcript_text}
        </div>
        <br>
        """,
        unsafe_allow_html=True
    )

    if st.button("📝 获取反馈"):
        st.switch_page("pages/1 - Feedback.py")