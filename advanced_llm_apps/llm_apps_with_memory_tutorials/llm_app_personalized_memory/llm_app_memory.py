import os
import streamlit as st
from mem0 import Memory
from openai import OpenAI

st.title("带记忆的LLM应用 🧠")
st.caption("带个性化记忆层的LLM应用，记住每个用户的偏好和兴趣")

openai_api_key = st.text_input("输入 OpenAI API 密钥", type="password")
os.environ["OPENAI_API_KEY"] = openai_api_key

if openai_api_key:
    # Initialize OpenAI client
    client = OpenAI(api_key=openai_api_key)

    # Initialize Mem0 with Qdrant
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "collection_name": "llm_app_memory",
                "host": "localhost",
                "port": 6333,
            }
        },
    }

    memory = Memory.from_config(config)

    user_id = st.text_input("输入您的用户名")

    prompt = st.text_input("询问 ChatGPT")

    if st.button('与大语言模型聊天'):
        with st.spinner('Searching...'):
            relevant_memories = memory.search(query=prompt, user_id=user_id)
            # Prepare context with relevant memories
            context = "Relevant past information:\n"

            for mem in relevant_memories:
                context += f"- {mem['text']}\n"
                
            # Prepare the full prompt
            full_prompt = f"{context}\nHuman: {prompt}\nAI:"

            # Get response from GPT-4
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant with access to past conversations."},
                    {"role": "user", "content": full_prompt}
                ]
            )
            
            answer = response.choices[0].message.content

            st.write("答案： ", answer)

            # Add AI response to memory
            memory.add(answer, user_id=user_id)


    # Sidebar option to show memory
    st.sidebar.title("内存信息")
    if st.button("查看我的记忆"):
            memories = memory.get_all(user_id=user_id)
            if memories and "results" in memories:
                st.write(f"**{user_id}** 的记忆历史：")
                for mem in memories["results"]:
                    if "memory" in mem:
                        st.write(f"- {mem['memory']}")
            else:
                st.sidebar.info("未找到此用户ID的学习历史记录。")