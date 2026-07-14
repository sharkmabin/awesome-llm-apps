import tempfile
import streamlit as st
from embedchain import App
from youtube_transcript_api import YouTubeTranscriptApi
from typing import Tuple

def embedchain_bot(db_path: str, api_key: str) -> App:
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

def extract_video_id(video_url: str) -> str:
    if "youtube.com/watch?v=" in video_url:
        return video_url.split("v=")[-1].split("&")[0]
    elif "youtube.com/shorts/" in video_url:
        return video_url.split("/shorts/")[-1].split("?")[0]
    else:
        raise ValueError("YouTube URL 无效")

def fetch_video_data(video_url: str) -> Tuple[str, str]:
    try:
        video_id = extract_video_id(video_url)
        
        # Create API instance (required for new version)
        api = YouTubeTranscriptApi()
        
        # First, check if transcripts are available
        try:
            transcript_list = api.list(video_id)
            available_languages = [t.language_code for t in transcript_list]
            st.info(f"可用转录：{available_languages}")
        except Exception as list_error:
            st.error(f"无法获取成绩单列表：{list_error}")
            return "Unknown", "No transcript available for this video."
        
        # Try to get transcript with multiple fallback languages
        languages_to_try = ['en', 'en-US', 'en-GB']  # Try English variants first
        transcript = None
        
        for lang in languages_to_try:
            if lang in available_languages:
                try:
                    fetched_transcript = api.fetch(video_id, languages=[lang])
                    transcript = list(fetched_transcript)  # Convert to list of snippets
                    st.success(f"成功获取语言字幕: {lang}")
                    break
                except Exception:
                    continue
        
        # If no English transcript, try any available language
        if transcript is None and available_languages:
            try:
                fetched_transcript = api.fetch(video_id, languages=[available_languages[0]])
                transcript = list(fetched_transcript)
                st.success(f"成功获取语言字幕: {available_languages[0]}")
            except Exception as final_error:
                st.error(f"无法获取任何语言的转录：{final_error}")
                return "Unknown", "No transcript available for this video."
        
        if transcript:
            # Extract text from FetchedTranscriptSnippet objects
            transcript_text = " ".join([snippet.text for snippet in transcript])
            return "Unknown", transcript_text  # Title is set to "Unknown" since we're not fetching it
        else:
            return "Unknown", "No transcript available for this video."
        
    except ValueError as ve:
        st.error(f"YouTube URL 无效：{ve}")
        return "Unknown", "Invalid YouTube URL provided."
    except Exception as e:
        error_type = type(e).__name__
        error_msg = str(e)
        
        if "VideoUnavailable" in error_type:
            st.error("❌ 视频不可用、私有或已被删除。")
        elif "TranscriptsDisabled" in error_type:
            st.error("❌ 此视频的字幕/转录已禁用。")
            st.info("💡 尝试一个启用了字幕的其他视频。")
        elif "NoTranscriptFound" in error_type:
            st.error("❌ 在请求的语言中未找到字幕/转录。")
            st.info("💡 尝试一个具有自动生成字幕或手动字幕的视频。")
        elif "ParseError" in error_type:
            st.error("❌ 无法解析视频数据。这可能是由于：")
            st.info("• 视频为私密或受限")
            st.info("• 视频已删除")
            st.info("• YouTube 更改了他们的格式")
            st.info("💡 尝试一个其他视频。")
        else:
            st.error(f"❌ 获取转录失败 ({error_type}): {error_msg}")
            
        return "Unknown", "No transcript available for this video."

# Create Streamlit app
st.title("与 YouTube 视频聊天 📺")
st.caption("此应用允许您使用OpenAI API与YouTube视频进行聊天")

# Add helpful instructions
with st.expander("ℹ️ 如何使用此应用", expanded=False):
    st.markdown("""
    1. **输入您的 OpenAI API 密钥**（用于 AI 回复）
    2. **粘贴 YouTube 视频链接**（必须有字幕/转录文本）
    3. **等待转录加载**（您会看到确认消息）
    4. **提问** 关于视频内容
    
    **📝 注意：** 此应用仅适用于具有以下内容的视频：
    - 自动字幕，或
    - 手动上传的字幕/转录文本
    
    **❌ 常见问题：**
    - "转录已禁用" = 视频没有字幕
    - "视频不可用" = 视频可能是私有的、受限的或已被删除
    - 尝试使用热门教育视频（TED 演讲、教程等）以获得最佳效果
    """)

with st.expander("🎯 尝试这些可用的示例视频", expanded=False):
    example_videos = [
        "https://www.youtube.com/watch?v=9bZkp7q19f0",  # Short working video
        "https://www.youtube.com/watch?v=UF8uR6Z6KLc",  # Simon Sinek TED Talk
        "https://www.youtube.com/watch?v=_uQrJ0TkZlc",  # Programming tutorial
    ]
    
    st.markdown("**工作测试视频（复制并粘贴这些 URL）:**")
    for i, video in enumerate(example_videos, 1):
        st.code(video, language=None)
    
    st.info("💡 这些视频已确认具有可访问的字幕。")

st.divider()

# Initialize session state variables
if 'app' not in st.session_state:
    st.session_state.app = None
if 'current_video_url' not in st.session_state:
    st.session_state.current_video_url = None
if 'transcript_loaded' not in st.session_state:
    st.session_state.transcript_loaded = False
if 'transcript_text' not in st.session_state:
    st.session_state.transcript_text = None
if 'word_count' not in st.session_state:
    st.session_state.word_count = 0
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API 密钥", type="password")

# If OpenAI API key is provided, create an instance of App
if openai_access_token:
    # Create/update the embedchain app only if needed
    if st.session_state.app is None:
        # Create a temporary directory to store the database
        db_path = tempfile.mkdtemp()
        # Create an instance of Embedchain App
        st.session_state.app = embedchain_bot(db_path, openai_access_token)
    
    # Get the YouTube video URL from the user
    video_url = st.text_input("请输入 YouTube 视频 URL", type="default")
    
    # Check if we have a new video URL or no transcript loaded yet
    if video_url and (video_url != st.session_state.current_video_url or not st.session_state.transcript_loaded):
        with st.spinner("🔍 正在检查视频并获取字幕..."):
            try:
                title, transcript = fetch_video_data(video_url)
                if transcript != "No transcript available for this video." and transcript != "Invalid YouTube URL provided.":
                    with st.spinner("🧠 正在添加到知识库..."):
                        # Clear previous video data if it exists
                        if st.session_state.transcript_loaded:
                            # Create a new app instance for the new video
                            db_path = tempfile.mkdtemp()
                            st.session_state.app = embedchain_bot(db_path, openai_access_token)
                            # Clear chat history for new video
                            st.session_state.chat_history = []
                        
                        st.session_state.app.add(transcript, data_type="text", metadata={"title": title, "url": video_url})
                        
                        # Store in session state
                        st.session_state.current_video_url = video_url
                        st.session_state.transcript_loaded = True
                        st.session_state.transcript_text = transcript
                        st.session_state.word_count = len(transcript.split())
                        
                        st.success(f"✅ 已将视频添加到知识库！现在您可以询问关于它的内容。")
                        st.info(f"📊 文本包含 {st.session_state.word_count} 个单词")
                else:
                    st.warning(f"❌ 无法将视频添加到知识库：{transcript}")
                    st.session_state.transcript_loaded = False
                    st.session_state.current_video_url = None
            except Exception as e:
                st.error(f"❌ 处理视频时出错: {e}")
                st.session_state.transcript_loaded = False
                st.session_state.current_video_url = None
    
    # Show current video status
    if st.session_state.transcript_loaded and st.session_state.current_video_url:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.success(f"📹 当前视频: {st.session_state.current_video_url}")
            st.info(f"📊 文本：{st.session_state.word_count} 个单词已加载到内存中")
        with col2:
            if st.button("🗑️ 清除视频", help="移除当前视频并加载新视频"):
                st.session_state.transcript_loaded = False
                st.session_state.current_video_url = None
                st.session_state.transcript_text = None
                st.session_state.word_count = 0
                st.session_state.app = None
                st.session_state.chat_history = []
                st.rerun()
        
        # Display chat history
        if st.session_state.chat_history:
            with st.expander("💬 聊天记录", expanded=True):
                for i, (question, answer) in enumerate(st.session_state.chat_history):
                    st.markdown(f"**Q{i+1}:** {question}")
                    st.markdown(f"**A{i+1}:** {answer}")
                    st.divider()
        
    # Ask a question about the video
    prompt = st.text_input("询问关于YouTube视频的任何问题")
    
    # Chat with the video
    if prompt:
        if st.session_state.transcript_loaded and st.session_state.app:
            try:
                with st.spinner("🤔 正在思考..."):
                    answer = st.session_state.app.chat(prompt)
                    
                    # Add to chat history
                    st.session_state.chat_history.append((prompt, answer))
                    
                    # Display the current answer
                    st.write("**答案:**")
                    st.write(answer)
                    
                    # Clear the input by refreshing (optional)
                    # st.rerun()
            except Exception as e:
                st.error(f"❌ 与视频聊天时出错：{e}")
        else:
            st.warning("⚠️ 请先添加有效的带字幕的视频再提问。")