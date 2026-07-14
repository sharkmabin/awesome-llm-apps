import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.google import Gemini
from agno.media import Video
import time
from pathlib import Path
import tempfile

st.set_page_config(
    page_title="多模态AI智能体",
    page_icon="🧬",
    layout="wide"
)

st.title("多模态AI智能体 🧬")

# Get Gemini API key from user in sidebar
with st.sidebar:
    st.header("🔑 配置")
    gemini_api_key = st.text_input("输入您的 Gemini API 密钥", type="password")
    st.caption(
        "从 [Google AI Studio] 获取您的API密钥"
        "(https://aistudio.google.com/apikey) 🔑"
    )

# Initialize single agent with both capabilities
@st.cache_resource
def initialize_agent(api_key):
    return Agent(
        name="Multimodal Analyst",
        model=Gemini(id="gemini-2.5-flash", api_key=api_key),
        markdown=True,
    )

if gemini_api_key:
    agent = initialize_agent(gemini_api_key)

    # File uploader
    uploaded_file = st.file_uploader("上传视频文件", type=['mp4', 'mov', 'avi'])

    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            tmp_file.write(uploaded_file.read())
            video_path = tmp_file.name
        
        st.video(video_path)
        
        user_prompt = st.text_area(
            "您想了解什么？",
            placeholder="询问关于视频的任何问题 - AI智能体将分析它并在需要时搜索网络",
            help="您可以询问视频内容相关的问题，并从网络获取相关信息"
        )
        
        if st.button("分析与研究"):
            if not user_prompt:
                st.warning("请输入您的问题。")
            else:
                try:
                    with st.spinner("正在处理视频并搜索中..."):
                        video = Video(filepath=video_path)
                        
                        prompt = f"""
                        First analyze this video and then answer the following question using both 
                        the video analysis and web research: {user_prompt}
                        
                        Provide a comprehensive response focusing on practical, actionable information.
                        """
                        
                        result: RunOutput = agent.run(prompt, videos=[video])
                        
                    st.subheader("Result")
                    st.markdown(result.content)

                except Exception as e:
                    st.error(f"发生错误: {str(e)}")
                finally:
                    Path(video_path).unlink(missing_ok=True)
    else:
        st.info("请上传视频开始分析")
else:
    st.warning("请输入您的 Gemini API 密钥以继续。")

st.markdown("""
    <style>
    .stTextArea textarea {
        height: 100px;
    }
    </style>
    """, unsafe_allow_html=True)