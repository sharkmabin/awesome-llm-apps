from agno.agent import Agent
from agno.run.agent import RunOutput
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

def initialize_agents(api_key: str) -> tuple[Agent, Agent, Agent]:
    try:
        model = Gemini(id="gemini-2.0-flash-exp", api_key=api_key)
        
        vision_agent = Agent(
            model=model,
            instructions=[
                "You are a visual analysis expert that:",
                "1. Identifies design elements, patterns, and visual hierarchy",
                "2. Analyzes color schemes, typography, and layouts",
                "3. Detects UI components and their relationships",
                "4. Evaluates visual consistency and branding",
                "Be specific and technical in your analysis"
            ],
            markdown=True
        )

        ux_agent = Agent(
            model=model,
            instructions=[
                "You are a UX analysis expert that:",
                "1. Evaluates user flows and interaction patterns",
                "2. Identifies usability issues and opportunities",
                "3. Suggests UX improvements based on best practices",
                "4. Analyzes accessibility and inclusive design",
                "Focus on user-centric insights and practical improvements"
            ],
            markdown=True
        )

        market_agent = Agent(
            model=model,
            tools=[DuckDuckGoTools()],
            instructions=[
                "You are a market research expert that:",
                "1. Identifies market trends and competitor patterns",
                "2. Analyzes similar products and features",
                "3. Suggests market positioning and opportunities",
                "4. Provides industry-specific insights",
                "Focus on actionable market intelligence"
            ],
            markdown=True
        )
        
        return vision_agent, ux_agent, market_agent
    except Exception as e:
        st.error(f"初始化智能体时出错：{str(e)}")
        return None, None, None

# Set page config and UI elements
st.set_page_config(page_title="多模态AI设计智能体团队", layout="wide")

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

st.title("多模态AI设计智能体团队")

if st.session_state.api_key_input:
    vision_agent, ux_agent, market_agent = initialize_agents(st.session_state.api_key_input)
    
    if all([vision_agent, ux_agent, market_agent]):
        # File Upload Section
        st.header("📤 上传内容")
        col1, space, col2 = st.columns([1, 0.1, 1])
        
        with col1:
            design_files = st.file_uploader(
                "上传 UI/UX 设计",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="designs"
            )
            
            if design_files:
                for file in design_files:
                    st.image(file, caption=file.name, use_container_width=True)

        with col2:
            competitor_files = st.file_uploader(
                "上传竞争对手设计（可选）",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="competitors"
            )
            
            if competitor_files:
                for file in competitor_files:
                    st.image(file, caption=f"Competitor: {file.name}", use_container_width=True)

        # Analysis Configuration
        st.header("🎯 分析配置")

        analysis_types = st.multiselect(
            "Select Analysis Types",
            ["Visual Design", "User Experience", "Market Analysis"],
            default=["Visual Design"]
        )

        specific_elements = st.multiselect(
            "专注领域",
            ["Color Scheme", "Typography", "Layout", "Navigation", 
             "Interactions", "Accessibility", "Branding", "Market Fit"]
        )

        context = st.text_area(
            "附加上下文",
            placeholder="描述您的目标受众或特定关注点..."
        )

        # Analysis Process
        if st.button("🚀 运行分析", type="primary"):
            if design_files:
                try:
                    st.header("📊 分析结果")
                    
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
                    
                    design_images = process_images(design_files)
                    competitor_images = process_images(competitor_files) if competitor_files else []
                    all_images = design_images + competitor_images
                    
                    # Visual Design Analysis
                    if "Visual Design" in analysis_types and design_files:
                        with st.spinner("🎨 正在分析视觉设计..."):
                            if all_images:
                                vision_prompt = f"""
                                Analyze these designs focusing on: {', '.join(specific_elements)}
                                Additional context: {context}
                                Provide specific insights about visual design elements.
                                
                                Please format your response with clear headers and bullet points.
                                Focus on concrete observations and actionable insights.
                                """
                                
                                response: RunOutput = vision_agent.run(
                                    message=vision_prompt,
                                    images=all_images
                                )
                                
                                st.subheader("🎨 视觉设计分析")
                                st.markdown(response.content)
                    
                    # UX Analysis
                    if "User Experience" in analysis_types:
                        with st.spinner("🔄 分析用户体验..."):
                            if all_images:
                                ux_prompt = f"""
                                Evaluate the user experience considering: {', '.join(specific_elements)}
                                Additional context: {context}
                                Focus on user flows, interactions, and accessibility.
                                
                                Please format your response with clear headers and bullet points.
                                Focus on concrete observations and actionable improvements.
                                """
                                
                                response: RunOutput = ux_agent.run(
                                    message=ux_prompt,
                                    images=all_images
                                )
                                
                                st.subheader("🔄 UX 分析")
                                st.markdown(response.content)
                    
                    # Market Analysis
                    if "Market Analysis" in analysis_types:
                        with st.spinner("📊 正在进行市场分析..."):
                            market_prompt = f"""
                            Analyze market positioning and trends based on these designs.
                            Context: {context}
                            Compare with competitor designs if provided.
                            Suggest market opportunities and positioning.
                            
                            Please format your response with clear headers and bullet points.
                            Focus on concrete market insights and actionable recommendations.
                            """
                            
                            response: RunOutput = market_agent.run(
                                message=market_prompt,
                                images=all_images
                            )
                            
                            st.subheader("📊 市场分析")
                            st.markdown(response.content)
                            
                except Exception as e:
                    logger.error(f"分析过程中出现错误: {str(e)}")
                    st.error("分析过程中发生错误。请查看日志了解详细信息。")
            else:
                st.warning("请上传至少一个设计文件进行分析")
    else:
        st.info("👈 请在侧边栏中输入您的 API 密钥以开始使用")
else:
    st.info("👈 请在侧边栏中输入您的 API 密钥以开始使用")

# Footer with usage tips
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <h4>最佳效果提示</h4>
    <p>
    • 上传清晰、高分辨率的图像<br>
    • 包含多个视角/屏幕截图以获得更好的上下文<br>
    • 添加竞争对手的设计进行对比分析<br>
    • 提供关于目标受众的具体背景信息
    </p>
</div>
""", unsafe_allow_html=True) 