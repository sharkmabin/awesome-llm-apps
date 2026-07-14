import streamlit as st
import asyncio
from manager import TourManager
from agents import set_default_openai_key
import json

def tts(text):
    from pathlib import Path
    from openai import OpenAI

    client = OpenAI()
    speech_file_path = Path(__file__).parent / f"speech_tour.mp3"
        
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="nova",
        input=text,
        instructions="""You are a friendly and engaging tour guide. Speak naturally and conversationally, as if you're walking alongside the visitor. 
        Use a warm, inviting tone throughout. Avoid robotic or formal language. Make the tour feel like a casual conversation with a knowledgeable friend.
        Use natural transitions between topics and maintain an enthusiastic but relaxed pace."""
        )
    response.stream_to_file(speech_file_path)
    return speech_file_path

def run_async(func, *args, **kwargs):
    try:
        return asyncio.run(func(*args, **kwargs))
    except RuntimeError:
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(func(*args, **kwargs))

# Set page config for a better UI
st.set_page_config(
    page_title="AI 音频导览智能体",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Sidebar for API key
with st.sidebar:
    st.title("🔑 设置")
    api_key = st.text_input("OpenAI API 密钥：", type="password")
    if api_key:
        st.session_state["OPENAI_API_KEY"] = api_key
        st.success("API 密钥已保存！")

set_default_openai_key(api_key)

# Main content
st.title("🎧 AI 音频导览智能体")
st.markdown("""
    <div class='welcome-card'>
        <h3>欢迎使用您的个性化音频导览指南！</h3>
        <p>我将帮助您探索任何地点，提供引人入胜、自然的声音导览，贴合您的兴趣.</p>
    </div>
""", unsafe_allow_html=True)

# Create a clean layout with cards
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📍 您想探索哪里？")
    location = st.text_input("", placeholder="输入城市、地标或位置...")
    
    st.markdown("### 🎯 您感兴趣的是？")
    interests = st.multiselect(
        "",
        options=["History", "Architecture", "Culinary", "Culture"],
        default=["History", "Architecture"],
        help="Select the topics you'd like to learn about"
    )

with col2:
    st.markdown("### ⏱️ 导览设置")
    duration = st.slider(
        "游览时长（分钟）",
        min_value=5,
        max_value=60,
        value=10,
        step=5,
        help="选择您希望游览的时长"
    )
    
    st.markdown("### 🎙️ 语音设置")
    voice_style = st.selectbox(
        "导师语音风格",
        options=["Friendly & Casual", "Professional & Detailed", "Enthusiastic & Energetic"],
        help="Select the personality of your tour guide"
    )

# Generate Tour Button
if st.button("🎧 生成游览", type="primary"):
    if "OPENAI_API_KEY" not in st.session_state:
        st.error("请在侧边栏中输入您的 OpenAI API 密钥。")
    elif not location:
        st.error("请输入位置")
    elif not interests:
        st.error("请至少选择一个兴趣点。")
    else:
        with st.spinner(f"正在为您创建{location}的个性化游览..."):
            mgr = TourManager()
            final_tour = run_async(
                mgr.run, location, interests, duration
            )

            # Display the tour content in an expandable section
            with st.expander("📝 导览内容", expanded=True):
                st.markdown(final_tour)
            
            # Add a progress bar for audio generation
            with st.spinner("🎙️ 正在生成音频导览..."):
                progress_bar = st.progress(0)
                tour_audio = tts(final_tour)
                progress_bar.progress(100)
            
            # Display audio player with custom styling
            st.markdown("### 🎧 收听您的导览")
            st.audio(tour_audio, format="audio/mp3")
            
            # Add download button for the audio
            with open(tour_audio, "rb") as file:
                st.download_button(
                    label="📥 下载音频导览",
                    data=file,
                    file_name=f"{location.lower().replace(' ', '_')}_tour.mp3",
                    mime="audio/mp3"
                )