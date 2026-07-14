import asyncio
import os
import streamlit as st
from textwrap import dedent

from mcp_agent.app import MCPApp
from mcp_agent.agents.agent import Agent
from mcp_agent.workflows.llm.augmented_llm_openai import OpenAIAugmentedLLM
from mcp_agent.workflows.llm.augmented_llm import RequestParams

# Page config
st.set_page_config(page_title="浏览器 MCP 智能体", page_icon="🌐", layout="wide")

# Title and description
st.markdown("<h1 class='main-header'>🌐 浏览器 MCP 代理</h1>", unsafe_allow_html=True)
st.markdown("与强大的网页浏览智能体交互，能够导航和与网站交互")

# Setup sidebar with example commands
with st.sidebar:
    st.markdown("### 示例命令")
    
    st.markdown("**Navigation**")
    st.markdown("- 前往 github.com/Shubhamsaboo/awesome-llm-apps")
    
    st.markdown("**Interactions**")
    st.markdown("- 点击 mcp_ai_agents")
    st.markdown("- 向下滚动查看更多信息")
    
    st.markdown("**多步骤任务**")
    st.markdown("- 导航至 github.com/Shubhamsaboo/awesome-llm-apps，向下滚动并报告详情")
    st.markdown("- 向下滚动并总结 github 说明文档")
    
    st.markdown("---")
    st.caption("注意：该智能体使用 Playwright 来控制真实浏览器。")

# Query input
query = st.text_area("您的命令", 
                   placeholder="要求智能体访问网站并与之交互")

# Initialize app and agent
if 'initialized' not in st.session_state:
    st.session_state.initialized = False
    st.session_state.mcp_app = MCPApp(name="streamlit_mcp_agent")
    st.session_state.mcp_context = None
    st.session_state.mcp_agent_app = None
    st.session_state.browser_agent = None
    st.session_state.llm = None
    st.session_state.loop = asyncio.new_event_loop()
    asyncio.set_event_loop(st.session_state.loop)
    st.session_state.is_processing = False

# Setup function that runs only once
async def setup_agent():
    if not st.session_state.initialized:
        try:
            # Create context manager and store it in session state
            st.session_state.mcp_context = st.session_state.mcp_app.run()
            st.session_state.mcp_agent_app = await st.session_state.mcp_context.__aenter__()
            
            # Create and initialize agent
            st.session_state.browser_agent = Agent(
                name="browser",
                instruction="""You are a helpful web browsing assistant that can interact with websites using playwright.
                    - Navigate to websites and perform browser actions (click, scroll, type)
                    - Extract information from web pages 
                    - Take screenshots of page elements when useful
                    - Provide concise summaries of web content using markdown
                    - Follow multi-step browsing sequences to complete tasks
                    
                Respond back with a status update on completing the commands.""",
                server_names=["playwright"],
            )
            
            # Initialize agent and attach LLM
            await st.session_state.browser_agent.initialize()
            st.session_state.llm = await st.session_state.browser_agent.attach_llm(OpenAIAugmentedLLM)
            
            # List tools once
            logger = st.session_state.mcp_agent_app.logger
            tools = await st.session_state.browser_agent.list_tools()
            logger.info("可用工具：", data=tools)
            
            # Mark as initialized
            st.session_state.initialized = True
        except Exception as e:
            return f"Error during initialization: {str(e)}"
    return None

# Main function to run agent
async def run_mcp_agent(message):
    # Credentials come from mcp_agent.secrets.yaml (api_key) and
    # mcp_agent.config.yaml (base_url, default_model). Both OpenAI and any
    # OpenAI-compatible server (e.g. Ollama at http://localhost:11434/v1)
    # are supported via the same `openai:` config section — see README.
    if not os.getenv("OPENAI_API_KEY") and not os.path.exists(
        os.path.join(os.path.dirname(__file__), "mcp_agent.secrets.yaml")
    ):
        return (
            "Error: no LLM credentials found. Either set OPENAI_API_KEY in "
            "your environment, or create mcp_agent.secrets.yaml from the "
            "provided example (works for OpenAI and local Ollama)."
        )

    try:
        # Make sure agent is initialized
        error = await setup_agent()
        if error:
            return error
        
        # Generate response without recreating agents
        # Switch use_history to False to reduce the passed context
        result = await st.session_state.llm.generate_str(
            message=message, 
            request_params=RequestParams(use_history=True, maxTokens=10000)
            )
        return result
    except Exception as e:
        return f"Error: {str(e)}"

# Defaults
if 'is_processing' not in st.session_state:
    st.session_state.is_processing = False
if 'last_result' not in st.session_state:
    st.session_state.last_result = None

def start_run():
    st.session_state.is_processing = True

# Button (use a callback so the click just flips state)
st.button(
    "🚀 运行命令",
    type="primary",
    use_container_width=True,
    disabled=st.session_state.is_processing,
    on_click=start_run,
)

# If we’re in a processing run, do the work now
if st.session_state.is_processing:
    with st.spinner("正在处理您的请求..."):
        result = st.session_state.loop.run_until_complete(run_mcp_agent(query))
    # persist result across the next rerun
    st.session_state.last_result = result
    # unlock the button and refresh UI
    st.session_state.is_processing = False
    st.rerun()

# Render the most recent result (after the rerun)
if st.session_state.last_result:
    st.markdown("### Response")
    st.markdown(st.session_state.last_result)
else:
    # (your existing help text here)
    pass

# Display help text for first-time users
if 'result' not in locals():
    st.markdown(
        """<div style='padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
        <h4>如何使用此应用程序：</h4>
        <ol>
            <li>在您的 mcp_agent.secrets.yaml 文件中输入您的 OpenAI API 密钥</li>
            <li>为智能体输入一个用于导航和与网站交互的命令</li>
            <li>点击“运行命令”查看结果</li>
        </ol>
        <p><strong>功能：</strong></p>
        <ul>
            <li>使用 Playwright 导航到网站</li>
            <li>点击元素、滚动和输入文本</li>
            <li>对特定元素进行截图</li>
            <li>从网页中提取信息</li>
            <li>执行多步骤浏览任务</li>
        </ul>
        </div>""", 
        unsafe_allow_html=True
    )

# Footer
st.markdown("---")
st.write("使用 Streamlit、Playwright 和 [MCP-Agent](https://www.github.com/lastmile-ai/mcp-agent) 框架 ❤️")
