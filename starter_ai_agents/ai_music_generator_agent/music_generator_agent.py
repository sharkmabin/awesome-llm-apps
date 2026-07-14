import os
from uuid import uuid4
import requests
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.openai import OpenAIChat
from agno.tools.models_labs import FileType, ModelsLabTools
from agno.utils.log import logger
import streamlit as st

# Sidebar: User enters the API keys
st.sidebar.title("API 密钥配置")

openai_api_key = st.sidebar.text_input("输入您的 OpenAI API 密钥", type="password")
models_lab_api_key = st.sidebar.text_input("输入您的 ModelsLab API 密钥", type="password")

# Streamlit App UI
st.title("🎶 ModelsLab 音乐生成器")
prompt = st.text_area("输入音乐生成提示：", "Generate a 30 second classical music piece", height=100)

# Initialize agent only if both API keys are provided
if openai_api_key and models_lab_api_key:
    agent = Agent(
        name="ModelsLab Music Agent",
        agent_id="ml_music_agent",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        show_tool_calls=True,
        tools=[ModelsLabTools(api_key=models_lab_api_key, wait_for_completion=True, file_type=FileType.MP3)],
        description="You are an AI agent that can generate music using the ModelsLabs API.",
        instructions=[
            "When generating music, use the `generate_media` tool with detailed prompts that specify:",
            "- The genre and style of music (e.g., classical, jazz, electronic)",
            "- The instruments and sounds to include",
            "- The tempo, mood and emotional qualities",
            "- The structure (intro, verses, chorus, bridge, etc.)",
            "Create rich, descriptive prompts that capture the desired musical elements.",
            "Focus on generating high-quality, complete instrumental pieces.",
        ],
        markdown=True,
        debug_mode=True,
    )

    if st.button("生成音乐"):
        if prompt.strip() == "":
            st.warning("请先输入提示词。")
        else:
            with st.spinner("正在生成音乐... 🎵"):
                try:
                    music: RunOutput = agent.run(prompt)

                    if music.audio and len(music.audio) > 0:
                        save_dir = "audio_generations"
                        os.makedirs(save_dir, exist_ok=True)

                        url = music.audio[0].url
                        response = requests.get(url)

                        # 🛡️ Validate response
                        if not response.ok:
                            st.error(f"下载音频失败。状态码: {response.status_code}")
                            st.stop()

                        content_type = response.headers.get("Content-Type", "")
                        if "audio" not in content_type:
                            st.error(f"返回的文件类型无效：{content_type}")
                            st.write("🔍 调试：下载的内容不是音频文件。")
                            st.write("🔗 URL:", url)
                            st.stop()

                        # ✅ Save audio
                        filename = f"{save_dir}/music_{uuid4()}.mp3"
                        with open(filename, "wb") as f:
                            f.write(response.content)

                        # 🎧 Play audio
                        st.success("音乐生成成功！🎶")
                        audio_bytes = open(filename, "rb").read()
                        st.audio(audio_bytes, format="audio/mp3")

                        st.download_button(
                            label="下载音乐",
                            data=audio_bytes,
                            file_name="generated_music.mp3",
                            mime="audio/mp3"
                        )
                    else:
                        st.error("未生成音频。请重试。")

                except Exception as e:
                    st.error(f"发生错误: {e}")
                    logger.error(f"Streamlit 应用错误: {e}")

else:
    st.sidebar.warning("请在侧边栏中输入 OpenAI 和 ModelsLab API 密钥以使用此应用。")
