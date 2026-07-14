import asyncio
import os
import streamlit as st
from textwrap import dedent
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.tools.mcp import MCPTools
from mcp import StdioServerParameters

st.set_page_config(page_title="🐙 GitHub MCP智能体", page_icon="🐙", layout="wide")

st.markdown("<h1 class='main-header'>🐙 GitHub MCP 代理</h1>", unsafe_allow_html=True)
st.markdown("使用模型上下文协议通过自然语言探索 GitHub 仓库")

with st.sidebar:
    st.header("🔑 身份验证")
    
    openai_key = st.text_input("OpenAI API 密钥", type="password",
                              help="AI智能体解释查询和格式化结果所需")
    if openai_key:
        os.environ["OPENAI_API_KEY"] = openai_key
    
    github_token = st.text_input("GitHub令牌", type="password", 
                                help="Create a token with repo scope at github.com/settings/tokens")
    if github_token:
        os.environ["GITHUB_TOKEN"] = github_token
    
    st.markdown("---")
    st.markdown("### 示例查询")
    
    st.markdown("**Issues**")
    st.markdown("- 按标签显示问题")
    st.markdown("- 正在讨论哪些问题？")
    
    st.markdown("**拉取请求**")
    st.markdown("- 哪些 PR 需要评审？")
    st.markdown("- 显示最近合并的 PR")
    
    st.markdown("**Repository**")
    st.markdown("- 显示仓库健康指标")
    st.markdown("- 显示仓库活动模式")
    
    st.markdown("---")
    st.caption("注意：如果尚未在主输入中选择仓库，请在查询中始终指定仓库。")

col1, col2 = st.columns([3, 1])
with col1:
    repo = st.text_input("Repository", value="Shubhamsaboo/awesome-llm-apps", help="格式：所有者/仓库")
with col2:
    query_type = st.selectbox("查询类型", [
        "Issues", "Pull Requests", "Repository Activity", "Custom"
    ])

if query_type == "Issues":
    query_template = f"Find issues labeled as bugs in {repo}"
elif query_type == "Pull Requests":
    query_template = f"Show me recent merged PRs in {repo}"
elif query_type == "Repository Activity":
    query_template = f"Analyze code quality trends in {repo}"
else:
    query_template = ""

query = st.text_area("您的查询", value=query_template, 
                     placeholder="您想了解这个代码库的什么信息？")

async def run_github_agent(message):
    if not os.getenv("GITHUB_TOKEN"):
        return "Error: GitHub token not provided"
    
    if not os.getenv("OPENAI_API_KEY"):
        return "Error: OpenAI API key not provided"
    
    try:
        server_params = StdioServerParameters(
            command="docker",
            args=[
                "run", "-i", "--rm",
                "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
                "-e", "GITHUB_TOOLSETS",
                "ghcr.io/github/github-mcp-server"
            ],
            env={
                **os.environ,
                "GITHUB_PERSONAL_ACCESS_TOKEN": os.getenv('GITHUB_TOKEN'),
                "GITHUB_TOOLSETS": "repos,issues,pull_requests"
            }
        )
        
        async with MCPTools(server_params=server_params) as mcp_tools:
            agent = Agent(
                tools=[mcp_tools],
                instructions=dedent("""\
                    You are a GitHub assistant. Help users explore repositories and their activity.
                    - Provide organized, concise insights about the repository
                    - Focus on facts and data from the GitHub API
                    - Use markdown formatting for better readability
                    - Present numerical data in tables when appropriate
                    - Include links to relevant GitHub pages when helpful
                """),
                markdown=True,
            )
            
            response: RunOutput = await asyncio.wait_for(agent.arun(message), timeout=120.0)
            return response.content
                
    except asyncio.TimeoutError:
        return "Error: Request timed out after 120 seconds"
    except Exception as e:
        return f"Error: {str(e)}"

if st.button("🚀 运行查询", type="primary", use_container_width=True):
    if not openai_key:
        st.error("请在侧边栏中输入您的 OpenAI API 密钥")
    elif not github_token:
        st.error("请在侧边栏中输入您的 GitHub 令牌")
    elif not query:
        st.error("请输入查询")
    else:
        with st.spinner("正在分析 GitHub 仓库..."):
            if repo and repo not in query:
                full_query = f"{query} in {repo}"
            else:
                full_query = query
                
            result = asyncio.run(run_github_agent(full_query))
        
        st.markdown("### 结果")
        st.markdown(result)

if 'result' not in locals():
    st.markdown(
        """<div class='info-box'>
        <h4>如何使用此应用：</h4>
        <ol>
            <li>在侧边栏中输入您的 <strong>OpenAI API 密钥</strong>（用于驱动 AI 智能体）</li>
            <li>在侧边栏中输入您的 <strong>GitHub 令牌</strong></li>
            <li>指定一个仓库（例如，Shubhamsaboo/awesome-llm-apps）</li>
            <li>选择一个查询类型或编写您自己的查询</li>
            <li>点击“运行查询”以查看结果</li>
        </ol>
        <p><strong>工作原理：</strong></p>
        <ul>
            <li>通过 Docker 使用官方 GitHub MCP 服务器，实时访问 GitHub API</li>
            <li>AI 智能体（由 OpenAI 驱动）解释您的查询并调用相应的 GitHub API</li>
            <li>结果以可读的 markdown 格式呈现，包含见解和链接</li>
            <li>查询在聚焦于特定方面（如问题、拉取请求或仓库信息）时效果最佳</li>
        </ul>
        </div>""", 
        unsafe_allow_html=True
    )
