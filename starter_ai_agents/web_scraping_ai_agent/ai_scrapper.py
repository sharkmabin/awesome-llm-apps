# Import the required libraries
import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

# Set up the Streamlit app
st.title("网页抓取 AI 智能体 🕵️‍♂️")
st.caption("该应用程序允许您使用 OpenAI API 抓取网站")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API 密钥", type="password")

if openai_access_token:
    model = st.radio(
        "Select the model",
        ["gpt-4o", "gpt-5"],
        index=0,
    )    
    graph_config = {
        "llm": {
            "api_key": openai_access_token,
            "model": model,
        },
    }
    # Get the URL of the website to scrape
    url = st.text_input("输入要抓取的网站 URL")
    # Get the user prompt
    user_prompt = st.text_input("您希望AI智能体从网站上抓取什么内容？")
    
    # Create a SmartScraperGraph object
    smart_scraper_graph = SmartScraperGraph(
        prompt=user_prompt,
        source=url,
        config=graph_config
    )
    # Scrape the website
    if st.button("Scrape"):
        result = smart_scraper_graph.run()
        st.write(result)