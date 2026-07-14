# Sidebar with About section
import streamlit as st

def render_sidebar():
    st.sidebar.header("About")
    st.sidebar.info(
        """
        **AI 语音训练师** 帮助用户通过以下方式提升公开演讲技能：\
        
        
        📽️ 视频分析\
        
        🗣️ 语音分析\
                
        📊 内容分析与反馈\
        

        - 上传您的视频以获得详细反馈。

        - 通过 AI 驱动的分析提升公开演讲技能。
        
        - 获得个性化建议以增强表现。
        """
    ) 