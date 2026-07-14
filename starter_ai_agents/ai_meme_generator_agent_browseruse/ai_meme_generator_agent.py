import asyncio
import streamlit as st
from browser_use import Agent, SystemPrompt
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
import re

async def generate_meme(query: str, model_choice: str, api_key: str) -> None:
    # Initialize the appropriate LLM based on user selection
    if model_choice == "Claude":
        llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022",
            api_key=api_key
        )
    elif model_choice == "Deepseek":
        llm = ChatOpenAI(
            base_url='https://api.deepseek.com/v1',
            model='deepseek-chat',
            api_key=api_key,
            temperature=0.3
        )
    else:  # OpenAI
        llm = ChatOpenAI(
            model="gpt-4o",
            api_key=api_key,
            temperature=0.0
        )

    task_description = (
        "You are a meme generator expert. You are given a query and you need to generate a meme for it.\n"
        "1. Go to https://imgflip.com/memetemplates \n"
        "2. Click on the Search bar in the middle and search for ONLY ONE MAIN ACTION VERB (like 'bully', 'laugh', 'cry') in this query: '{0}'\n"
        "3. Choose any meme template that metaphorically fits the meme topic: '{0}'\n"
        "   by clicking on the 'Add Caption' button below it\n"
        "4. Write a Top Text (setup/context) and Bottom Text (punchline/outcome) related to '{0}'.\n" 
        "5. Check the preview making sure it is funny and a meaningful meme. Adjust text directly if needed. \n"
        "6. Look at the meme and text on it, if it doesnt make sense, PLEASE retry by filling the text boxes with different text. \n"
        "7. Click on the Generate meme button to generate the meme\n"
        "8. Copy the image link and give it as the output\n"
    ).format(query)

    agent = Agent(
        task=task_description,
        llm=llm,
        max_actions_per_step=5,
        max_failures=25,
        use_vision=(model_choice != "Deepseek")
    )

    history = await agent.run()
    
    # Extract final result from agent history
    final_result = history.final_result()
    
    # Use regex to find the meme URL in the result
    url_match = re.search(r'https://imgflip\.com/i/(\w+)', final_result)
    if url_match:
        meme_id = url_match.group(1)
        return f"https://i.imgflip.com/{meme_id}.jpg"
    return None

def main():
    # Custom CSS styling


    st.title("🥸 AI 表情包生成器智能体 - 浏览器使用")
    st.info("此AI浏览器智能体使用浏览器自动化功能，根据您的输入生成表情包。请输入您的API密钥并描述想要生成的表情包。")
    
    # Sidebar configuration
    with st.sidebar:
        st.markdown('<p class="sidebar-header">⚙️ 模型配置</p>', unsafe_allow_html=True)
        
        # Model selection
        model_choice = st.selectbox(
            "Select AI Model",
            ["Claude", "Deepseek", "OpenAI"],
            index=0,
            help="选择用于生成表情包的LLM"
        )
        
        # API key input based on model selection
        api_key = ""
        if model_choice == "Claude":
            api_key = st.text_input("Claude API密钥", type="password", 
                                  help="从 https://console.anthropic.com 获取您的 API 密钥")
        elif model_choice == "Deepseek":
            api_key = st.text_input("Deepseek API 密钥", type="password",
                                  help="从 https://platform.deepseek.com 获取您的 API 密钥")
        else:
            api_key = st.text_input("OpenAI API 密钥", type="password",
                                  help="从 https://platform.openai.com 获取您的 API 密钥")

    # Main content area
    st.markdown('<p class="header-text">🎨 描述你的表情包概念</p>', unsafe_allow_html=True)
    
    query = st.text_input(
        "表情想法输入",
        placeholder="示例：'伊利亚在安静地观看 OpenAI 与 Deepseek 的辩论，同时认真地致力于 ASI 的工作'",
        label_visibility="collapsed"
    )

    if st.button("生成表情包 🚀"):
        if not api_key:
            st.warning(f"请提供 {model_choice} API 密钥")
            st.stop()
        if not query:
            st.warning("请输入表情包想法")
            st.stop()

        with st.spinner(f"🧠 {model_choice} 正在为您生成表情包..."):
            try:
                meme_url = asyncio.run(generate_meme(query, model_choice, api_key))
                
                if meme_url:
                    st.success("✅ 表情包生成成功！")
                    st.image(meme_url, caption="Generated Meme Preview", use_container_width=True)
                    st.markdown(f"""
                        **直接链接：** [在 ImgFlip 中打开]({meme_url})  
                        **嵌入 URL：** `{meme_url}`
                    """)
                else:
                    st.error("❌ 生成表情包失败。请使用不同的提示词重试。")
                    
            except Exception as e:
                st.error(f"错误: {str(e)}")
                st.info("💡 如果使用 OpenAI，请确保您的账户具有 GPT-4o 访问权限")

if __name__ == '__main__':
    main()