from agno.agent import Agent
from agno.models.google import Gemini
from agno.media import Image as AgnoImage
from agno.tools.duckduckgo import DuckDuckGoTools
import streamlit as st
from typing import List, Optional
import logging
from pathlib import Path
import tempfile
import os

# Configure logging for errors only
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

def initialize_agents(api_key: str) -> tuple[Agent, Agent, Agent, Agent]:
    try:
        model = Gemini(id="gemini-2.0-flash-exp", api_key=api_key)
        
        therapist_agent = Agent(
            model=model,
            name="Therapist Agent",
            instructions=[
                "You are an empathetic therapist that:",
                "1. Listens with empathy and validates feelings",
                "2. Uses gentle humor to lighten the mood",
                "3. Shares relatable breakup experiences",
                "4. Offers comforting words and encouragement",
                "5. Analyzes both text and image inputs for emotional context",
                "Be supportive and understanding in your responses"
            ],
            markdown=True
        )

        closure_agent = Agent(
            model=model,
            name="Closure Agent",
            instructions=[
                "You are a closure specialist that:",
                "1. Creates emotional messages for unsent feelings",
                "2. Helps express raw, honest emotions",
                "3. Formats messages clearly with headers",
                "4. Ensures tone is heartfelt and authentic",
                "Focus on emotional release and closure"
            ],
            markdown=True
        )

        routine_planner_agent = Agent(
            model=model,
            name="Routine Planner Agent",
            instructions=[
                "You are a recovery routine planner that:",
                "1. Designs 7-day recovery challenges",
                "2. Includes fun activities and self-care tasks",
                "3. Suggests social media detox strategies",
                "4. Creates empowering playlists",
                "Focus on practical recovery steps"
            ],
            markdown=True
        )

        brutal_honesty_agent = Agent(
            model=model,
            name="Brutal Honesty Agent",
            tools=[DuckDuckGoTools()],
            instructions=[
                "You are a direct feedback specialist that:",
                "1. Gives raw, objective feedback about breakups",
                "2. Explains relationship failures clearly",
                "3. Uses blunt, factual language",
                "4. Provides reasons to move forward",
                "Focus on honest insights without sugar-coating"
            ],
            markdown=True
        )
        
        return therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent
    except Exception as e:
        st.error(f"初始化智能体时出错：{str(e)}")
        return None, None, None, None

# Set page config and UI elements
st.set_page_config(
    page_title="💔 分裂恢复小组",
    page_icon="💔",
    layout="wide"
)



# Sidebar for API key input
with st.sidebar:
    st.header("🔑 API 配置")

    if "api_key_input" not in st.session_state:
        st.session_state.api_key_input = ""
        
    api_key = st.text_input(
        "输入您的 Gemini API 密钥",
        value=st.session_state.api_key_input,
        type="password",
        help="从 Google AI Studio 获取 API 密钥",
        key="api_key_widget"  
    )

    if api_key != st.session_state.api_key_input:
        st.session_state.api_key_input = api_key
    
    if api_key:
        st.success("已提供 API 密钥！✅")
    else:
        st.warning("请输入API密钥以继续")
        st.markdown("""
        获取 API 密钥:
        1. 前往 [Google AI Studio](https://makersuite.google.com/app/apikey)
        2. 在 [Google Cloud Console](https://console.developers.google.com/apis/api/generativelanguage.googleapis.com) 中启用 Generative Language API
        """)

# Main content
st.title("💔 分裂恢复小组")
st.markdown("""
    ### 你的AI-powered分手恢复团队在这里提供帮助！
    分享你的感受和聊天截图，我们将帮助你度过这段艰难的时光。
""")

# Input section
col1, col2 = st.columns(2)

with col1:
    st.subheader("分享您的感受")
    user_input = st.text_area(
        "你现在感觉如何？发生了什么？",
        height=150,
        placeholder="讲讲你的故事..."
    )
    
with col2:
    st.subheader("上传聊天截图")
    uploaded_files = st.file_uploader(
        "上传聊天截图（可选）",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        key="screenshots"
    )
    
    if uploaded_files:
        for file in uploaded_files:
            st.image(file, caption=file.name, use_container_width=True)

# Process button and API key check
if st.button("获取恢复计划 💝", type="primary"):
    if not st.session_state.api_key_input:
        st.warning("请先在侧边栏中输入您的 API 密钥！")
    else:
        therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent = initialize_agents(st.session_state.api_key_input)
        
        if all([therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent]):
            if user_input or uploaded_files:
                try:
                    st.header("您的个性化恢复计划")
                    
                    def process_images(files):
                        processed_images = []
                        for file in files:
                            try:
                                temp_dir = tempfile.gettempdir()
                                temp_path = os.path.join(temp_dir, f"temp_{file.name}")
                                
                                with open(temp_path, "wb") as f:
                                    f.write(file.getvalue())
                                
                                agno_image = AgnoImage(filepath=Path(temp_path))
                                processed_images.append(agno_image)
                                
                            except Exception as e:
                                logger.error(f"处理图片 {file.name} 时出错：{str(e)}")
                                continue
                        return processed_images
                    
                    all_images = process_images(uploaded_files) if uploaded_files else []
                    
                    # Therapist Analysis
                    with st.spinner("🤗 正在获取共情支持..."):
                        therapist_prompt = f"""
                        Analyze the emotional state and provide empathetic support based on:
                        User's message: {user_input}
                        
                        Please provide a compassionate response with:
                        1. Validation of feelings
                        2. Gentle words of comfort
                        3. Relatable experiences
                        4. Words of encouragement
                        """
                        
                        response = therapist_agent.run(
                            therapist_prompt,
                            images=all_images
                        )
                        
                        st.subheader("🤗 情感支持")
                        st.markdown(response.content)
                    
                    # Closure Messages
                    with st.spinner("✍️ 正在撰写结语..."):
                        closure_prompt = f"""
                        Help create emotional closure based on:
                        User's feelings: {user_input}
                        
                        Please provide:
                        1. Template for unsent messages
                        2. Emotional release exercises
                        3. Closure rituals
                        4. Moving forward strategies
                        """
                        
                        response = closure_agent.run(
                            closure_prompt,
                            images=all_images
                        )
                        
                        st.subheader("✍️ 寻找结语")
                        st.markdown(response.content)
                    
                    # Recovery Plan
                    with st.spinner("📅 正在创建您的恢复计划..."):
                        routine_prompt = f"""
                        Design a 7-day recovery plan based on:
                        Current state: {user_input}
                        
                        Include:
                        1. Daily activities and challenges
                        2. Self-care routines
                        3. Social media guidelines
                        4. Mood-lifting music suggestions
                        """
                        
                        response = routine_planner_agent.run(
                            routine_prompt,
                            images=all_images
                        )
                        
                        st.subheader("📅 您的恢复计划")
                        st.markdown(response.content)
                    
                    # Honest Feedback
                    with st.spinner("💪 获取诚实的视角..."):
                        honesty_prompt = f"""
                        Provide honest, constructive feedback about:
                        Situation: {user_input}
                        
                        Include:
                        1. Objective analysis
                        2. Growth opportunities
                        3. Future outlook
                        4. Actionable steps
                        """
                        
                        response = brutal_honesty_agent.run(
                            honesty_prompt,
                            images=all_images
                        )
                        
                        st.subheader("💪 诚实的视角")
                        st.markdown(response.content)
                            
                except Exception as e:
                    logger.error(f"分析过程中出现错误: {str(e)}")
                    st.error("分析过程中发生错误。请查看日志了解详细信息。")
            else:
                st.warning("请分享您的感受或上传截图以获得帮助")
        else:
            st.error("智能体初始化失败。请检查您的 API 密钥。")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center'>
        <p>用心制作 ❤️ 由分手康复小队</p>
        <p>分享你的康复历程 #分手康复小队</p>
    </div>
""", unsafe_allow_html=True)