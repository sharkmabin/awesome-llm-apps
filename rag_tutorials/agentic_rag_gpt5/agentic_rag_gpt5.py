import streamlit as st
import os
from agno.agent import Agent
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.models.openai import OpenAIChat
from agno.vectordb.lancedb import LanceDb, SearchType

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="使用 GPT-5 的智能代理 RAG",
    page_icon="🧠",
    layout="wide"
)

# Main title and description
st.title("🧠 带 GPT-5 的代理 RAG")
st.markdown("""
此应用演示了一个智能 AI 智能体：
1. **检索** 来自知识源的相关信息，使用 LanceDB
2. **回答** 你的问题，清晰简洁

在侧边栏输入你的 OpenAI API 密钥即可开始！
""")

# Sidebar for API key and settings
with st.sidebar:
    st.header("🔧 配置")
    
    # OpenAI API Key
    openai_key = st.text_input(
        "OpenAI API 密钥",
        type="password",
        value=os.getenv("OPENAI_API_KEY", ""),
        help="从 https://platform.openai.com/ 获取您的密钥"
    )

    # Add URLs to knowledge base
    st.subheader("🌐 添加知识源")
    new_url = st.text_input(
        "添加网址",
        placeholder="https://www.theunwindai.com/p/mcp-vs-a2a-complementing-or-supplementing",
        help="输入要添加到知识库的 URL"
    )
    
    if st.button("➕ 添加网址", type="primary"):
        if new_url:
            st.session_state.urls_to_add = new_url
            st.success(f"URL 已添加到队列：{new_url}")
        else:
            st.error("请输入URL")

# Check if API key is provided
if openai_key:
    # Initialize URLs in session state
    if 'knowledge_urls' not in st.session_state:
        st.session_state.knowledge_urls = ["https://www.theunwindai.com/p/mcp-vs-a2a-complementing-or-supplementing"]  # Default URL
    if 'urls_loaded' not in st.session_state:
        st.session_state.urls_loaded = set()

    # Initialize knowledge base (cached to avoid reloading)
    @st.cache_resource(show_spinner="📚 Loading knowledge base...")
    def load_knowledge() -> Knowledge:
        """Load and initialize the knowledge base with LanceDB"""
        kb = Knowledge(
            vector_db=LanceDb(
                uri="tmp/lancedb",
                table_name="agentic_rag_docs",
                search_type=SearchType.vector,  # Use vector search
                embedder=OpenAIEmbedder(
                    api_key=openai_key
                ),
            ),
        )
        return kb

    # Initialize agent (cached to avoid reloading)
    @st.cache_resource(show_spinner="🤖 Loading agent...")
    def load_agent(_kb: Knowledge) -> Agent:
        """Create an agent with reasoning capabilities"""
        return Agent(
            model=OpenAIChat(
                id="gpt-5",
                api_key=openai_key
            ),
            knowledge=_kb,
            search_knowledge=True,  # Enable knowledge search
            instructions=[
                "Always search your knowledge before answering the question.",
                "Provide clear, well-structured answers in markdown format.",
                "Use proper markdown formatting with headers, lists, and emphasis where appropriate.",
                "Structure your response with clear sections and bullet points when helpful.",
            ],
            markdown=True,  # Enable markdown formatting
        )

    # Load knowledge and agent
    knowledge = load_knowledge()
    
    # Load initial URLs if any (only load once per URL)
    for url in st.session_state.knowledge_urls:
        if url not in st.session_state.urls_loaded:
            knowledge.add_content(url=url)
            st.session_state.urls_loaded.add(url)
    
    agent = load_agent(knowledge)
    
    # Display current URLs in knowledge base
    if st.session_state.knowledge_urls:
        st.sidebar.subheader("📚 当前知识来源")
        for i, url in enumerate(st.session_state.knowledge_urls, 1):
            st.sidebar.markdown(f"{i}. {url}")
    
    # Handle URL additions
    if hasattr(st.session_state, 'urls_to_add') and st.session_state.urls_to_add:
        new_url = st.session_state.urls_to_add
        if new_url not in st.session_state.knowledge_urls:
            st.session_state.knowledge_urls.append(new_url)
        with st.spinner("📥 正在加载新文档..."):
            if new_url not in st.session_state.urls_loaded:
                knowledge.add_content(url=new_url)
                st.session_state.urls_loaded.add(new_url)
        st.success(f"✅ 已添加: {new_url}")
        del st.session_state.urls_to_add
        st.rerun()

    # Main query section
    st.divider()
    st.subheader("🤔 提问")
    
    # Suggested prompts
    st.markdown("**尝试这些提示：**")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("什么是 MCP？", use_container_width=True):
            st.session_state.query = "What is MCP (Model Context Protocol) and how does it work?"
    with col2:
        if st.button("MCP 对 A2A", use_container_width=True):
            st.session_state.query = "How do MCP and A2A protocols differ, and are they complementary or competing?"
    with col3:
        if st.button("智能体通信", use_container_width=True):
            st.session_state.query = "How do MCP and A2A work together in AI agent systems for communication and tool access?"
    
    # Query input
    query = st.text_area(
        "您的问题：",
        value=st.session_state.get("query", "What is the difference between MCP and A2A protocols?"),
        height=100,
        help="询问关于加载的知识源的任何问题"
    )
    
    # Run button
    if st.button("🚀 获取答案", type="primary"):
        if query:
            # Create container for answer
            st.markdown("### 💡 答案")
            answer_container = st.container()
            answer_placeholder = answer_container.empty()
            
            # Variables to accumulate content
            answer_text = ""
            
            # Stream the agent's response
            with st.spinner("🔍 搜索并生成答案..."):
                for chunk in agent.run(
                    query,
                    stream=True,  # Enable streaming
                ):
                    # Update answer display - show content from streaming chunks
                    if hasattr(chunk, 'content') and chunk.content and isinstance(chunk.content, str):
                        answer_text += chunk.content
                        answer_placeholder.markdown(
                            answer_text, 
                            unsafe_allow_html=True
                        )
        else:
            st.error("请输入问题")

else:
    # Show instructions if API key is missing
    st.info("""
    👋 **欢迎使用！要使用此应用，您需要：**
    
    - **OpenAI API密钥**（在侧边栏中设置）
      - 在 [platform.openai.com](https://platform.openai.com/) 注册
      - 生成新的API密钥
    
    输入密钥后，应用将加载知识库和智能体。
    """)

# Footer with explanation
st.divider()
with st.expander("📖 这是如何工作的"):
    st.markdown("""
    **该应用使用 Agno 框架创建智能问答系统：**
    
    1. **知识加载**：URL 被处理并存储到 LanceDB 向量数据库中
    2. **向量搜索**：使用 OpenAI 的嵌入模型进行语义搜索以找到相关信息
    3. **GPT-5**：OpenAI 的 GPT-5 模型处理信息并生成答案
    
    **关键组件：**
    - `Knowledge`：从 URL 加载文档的管理器
    - `LanceDb`：用于高效相似性搜索的向量数据库
    - `OpenAIEmbedder`：使用 OpenAI 嵌入模型将文本转换为嵌入向量
    - `Agent`：协调所有流程以回答问题
    
    **为什么选择 LanceDB？**
    - 轻量级且易于设置
    - 无需外部数据库
    - 快速的向量搜索功能
    - 适合原型设计和中小型应用
    """)
