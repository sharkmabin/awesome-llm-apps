import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

# Streamlit app title
st.title("AI网络爬虫")

# Input fields for user prompt and source URL
prompt = st.text_input("输入您想要提取的信息：")
source_url = st.text_input("输入源 URL：")

# Input field for OpenAI API key
api_key = st.text_input("输入您的 OpenAI API 密钥：", type="password")

# Configuration for the scraping pipeline
graph_config = {
    "llm": {
        "api_key": api_key,
        "model": "openai/gpt-4o-mini",
    },
    "verbose": True,
    "headless": False,
}

# Button to start the scraping process
if st.button("Scrape"):
    if prompt and source_url and api_key:
        # Create the SmartScraperGraph instance
        smart_scraper_graph = SmartScraperGraph(
            prompt=prompt,
            source=source_url,
            config=graph_config
        )

        # Run the pipeline
        result = smart_scraper_graph.run()

        # Display the result
        st.write(result)
    else:
        st.error("请提供所有必需的输入。")

# Instructions for the user
st.markdown("""
### 操作说明
1. 在第一个输入框中输入您想要提取的信息。
2. 在第二个输入框中输入您想要提取信息的源网址。
3. 在第三个输入框中输入您的 OpenAI API 密钥。
4. 点击“抓取”按钮开始抓取过程。
""")