import streamlit as st
import asyncio
import os
from together import AsyncTogether, Together

# Set up the Streamlit app
st.title("混合智能体 LLM 应用")

# Get API key from the user
together_api_key = st.text_input("请输入您的 Together API 密钥：", type="password")

if together_api_key:
    os.environ["TOGETHER_API_KEY"] = together_api_key
    client = Together(api_key=together_api_key)
    async_client = AsyncTogether(api_key=together_api_key)

    # Define the models
    reference_models = [
        "Qwen/Qwen2-72B-Instruct",
        "Qwen/Qwen1.5-72B-Chat",
        "mistralai/Mixtral-8x22B-Instruct-v0.1",
        "databricks/dbrx-instruct",
    ]
    aggregator_model = "mistralai/Mixtral-8x22B-Instruct-v0.1"

    # Define the aggregator system prompt
    aggregator_system_prompt = """You have been provided with a set of responses from various open-source models to the latest user query. Your task is to synthesize these responses into a single, high-quality response. It is crucial to critically evaluate the information provided in these responses, recognizing that some of it may be biased or incorrect. Your response should not simply replicate the given answers but should offer a refined, accurate, and comprehensive reply to the instruction. Ensure your response is well-structured, coherent, and adheres to the highest standards of accuracy and reliability. Responses from models:"""

    # Get user input
    user_prompt = st.text_input("输入您的问题：")

    async def run_llm(model):
        """Run a single LLM call with a reference model."""
        response = await async_client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": user_prompt}],
            temperature=0.7,
            max_tokens=512,
        )
        return model, response.choices[0].message.content

    async def main():
        results = await asyncio.gather(*[run_llm(model) for model in reference_models])
        
        # Display individual model responses
        st.subheader("独立模型响应：")
        for model, response in results:
            with st.expander(f"来自{model}的响应"):
                st.write(response)
        
        # Aggregate responses
        st.subheader("汇总响应：")
        finalStream = client.chat.completions.create(
            model=aggregator_model,
            messages=[
                {"role": "system", "content": aggregator_system_prompt},
                {"role": "user", "content": ",".join(response for _, response in results)},
            ],
            stream=True,
        )
        
        # Display aggregated response
        response_container = st.empty()
        full_response = ""
        for chunk in finalStream:
            content = chunk.choices[0].delta.content or ""
            full_response += content
            response_container.markdown(full_response + "▌")
        response_container.markdown(full_response)

    if st.button("获取答案"):
        if user_prompt:
            asyncio.run(main())
        else:
            st.warning("请输入问题。")

else:
    st.warning("请输入您的 Together API 密钥以使用此应用。")

# Add some information about the app
st.sidebar.title("关于此应用")
st.sidebar.write(
    "该应用程序演示了使用多个语言模型 (LLMs) 的混合智能体方法 "
    "来回答单个问题。"
)

st.sidebar.subheader("工作原理：")
st.sidebar.markdown(
    """
    1. 应用将您的问题发送给多个 LLM：
        - Qwen/Qwen2-72B-Instruct
        - Qwen/Qwen1.5-72B-Chat
        - mistralai/Mixtral-8x22B-Instruct-v0.1
        - databricks/dbrx-instruct
    2. 每个模型提供自己的回复
    3. 所有回复随后使用 Mixtral-8x22B-Instruct-v0.1 进行聚合
    4. 显示最终聚合回复
    """
)

st.sidebar.write(
    "这种方法通过利用多个 AI 模型来提供更全面和平衡的答案。"
)