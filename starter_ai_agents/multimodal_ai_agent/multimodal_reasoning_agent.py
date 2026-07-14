import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.media import Image
from agno.models.google import Gemini
import tempfile
import os

def main():
    # Streamlit app title
    st.title("多模态推理AI智能体 🧠")

    # Get Gemini API key from user in sidebar
    with st.sidebar:
        st.header("🔑 配置")
        gemini_api_key = st.text_input("输入您的 Gemini API 密钥", type="password")
        st.caption(
            "从 [Google AI Studio] 获取您的 API 密钥"
            "(https://aistudio.google.com/apikey) 🔑"
        )

    # Instruction
    st.write(
        "上传图像并为AI智能体提供基于推理的任务。\"\"AI智能体将根据您的输入分析图像并作出回应。"
    )

    if not gemini_api_key:
        st.warning("请在侧边栏中输入您的 Gemini API 密钥以继续。")
        return

    # Set up the reasoning agent
    agent = Agent(
        model=Gemini(id="gemini-2.5-pro", api_key=gemini_api_key), 
        markdown=True
    )

    # File uploader for image
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        try:
            # Save uploaded file to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                temp_path = tmp_file.name

            # Display the uploaded image
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

            # Input for dynamic task
            task_input = st.text_area(
                "输入您对 AI 智能体的任务/问题："
            )

            # Button to process the image and task
            if st.button("分析图像") and task_input:
                with st.spinner("AI 正在思考... 🤖"):
                    try:
                        # Call the agent with the dynamic task and image path
                        response: RunOutput = agent.run(task_input, images=[Image(filepath=temp_path)])
                        
                        # Display the response from the model
                        st.markdown("### AI 回复：")
                        st.markdown(response.content)
                    except Exception as e:
                        st.error(f"分析过程中发生错误：{str(e)}")
                    finally:
                        # Clean up temp file
                        if os.path.exists(temp_path):
                            os.unlink(temp_path)

        except Exception as e:
            st.error(f"处理图像时发生错误: {str(e)}")

if __name__ == "__main__":
    main()