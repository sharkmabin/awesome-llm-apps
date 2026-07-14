# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.hackernews import HackerNewsTools
from agno.tools.newspaper4k import Newspaper4kTools
from agno.models.ollama import Ollama

# Set up the Streamlit app
st.title("使用Llama-3的多智能体AI研究员 🔍🤖")
st.caption("此应用程序允许您研究 HackerNews 上的热门故事和用户，并撰写博客、报告和社会帖子。")

# Create the specialized agents
hn_researcher = Agent(
    name="HackerNews Researcher",
    model=Ollama(id="llama3.2", max_tokens=1024),
    role="Gets top stories from hackernews.",
    tools=[HackerNewsTools()],
)

web_searcher = Agent(
    name="Web Searcher",
    model=Ollama(id="llama3.2", max_tokens=1024),
    role="Searches the web for information on a topic",
    tools=[DuckDuckGoTools()],
    add_datetime_to_context=True,
)

article_reader = Agent(
    name="Article Reader",
    model=Ollama(id="llama3.2", max_tokens=1024),
    role="Reads articles from URLs.",
    tools=[Newspaper4kTools()],
)

hackernews_team = Team(
    name="HackerNews Team",
    model=Ollama(id="llama3.2", max_tokens=1024),
    members=[hn_researcher, web_searcher, article_reader],
    instructions=[
        "First, search hackernews for what the user is asking about.",
        "Then, ask the article reader to read the links for the stories to get more information.",
        "Important: you must provide the article reader with the links to read.",
        "Then, ask the web searcher to search for each story to get more information.",
        "Finally, provide a thoughtful and engaging summary.",
    ],
    markdown=True,
    debug_mode=True,
    show_members_responses=True,
)

# Input field for the report query
query = st.text_input("输入您的报告查询")

if query:
    # Get the response from the assistant
    response: RunOutput = hackernews_team.run(query, stream=False)
    st.write(response.content)