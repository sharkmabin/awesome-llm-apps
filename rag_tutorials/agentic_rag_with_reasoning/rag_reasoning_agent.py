import streamlit as st
from agno.agent import Agent
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.models.google import Gemini
from agno.tools.reasoning import ReasoningTools
from agno.vectordb.lancedb import LanceDb, SearchType
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="带推理能力的智能代理 RAG", 
    page_icon="🧐", 
    layout="wide"
)

# Main title and description
st.title("🧐 带推理的代理 RAG")
st.markdown("""
此应用演示了一个 AI 智能体：
1. **检索** 来自知识源的相关信息
2. **推理** 逐步处理信息
3. **回答** 你的问题并提供引用

在下方输入你的 API 密钥即可开始！
""")

# API Keys Section
st.subheader("🔑 API 密钥")
col1, col2 = st.columns(2)
with col1:
    google_key = st.text_input(
        "Google API 密钥", 
        type="password",
        value=os.getenv("GOOGLE_API_KEY", ""),
        help="从 https://aistudio.google.com/apikey 获取您的密钥"
    )
with col2:
    openai_key = st.text_input(
        "OpenAI API 密钥", 
        type="password",
        value=os.getenv("OPENAI_API_KEY", ""),
        help="从 https://platform.openai.com/ 获取您的密钥"
    )

# Check if API keys are provided
if google_key and openai_key:
    
    # Initialize URLs in session state
    if 'knowledge_urls' not in st.session_state:
        st.session_state.knowledge_urls = ["https://www.theunwindai.com/p/mcp-vs-a2a-complementing-or-supplementing"]  # Default URL
    if 'urls_loaded' not in st.session_state:
        st.session_state.urls_loaded = set()

    # Initialize knowledge base (cached to avoid reloading)
    @st.cache_resource(show_spinner="📚 Loading knowledge base...")
    def load_knowledge() -> Knowledge:
        """Load and initialize the knowledge base with vector database"""
        kb = Knowledge(
            vector_db=LanceDb(
                uri="tmp/lancedb",
                table_name="agno_docs",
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
            model=Gemini(
                id="gemini-2.5-flash", 
                api_key=google_key
            ),
            knowledge=_kb,
            search_knowledge=True,  # Enable knowledge search
            tools=[ReasoningTools(add_instructions=True)],  # Add reasoning tools
            instructions=[
                "Include sources in your response.",
                "Always search your knowledge before answering the question.",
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

    # Sidebar for knowledge management
    with st.sidebar:
        st.header("📚 知识来源")
        st.markdown("添加URL以扩展知识库：")
        
        # Show current URLs
        st.write("**当前来源:**")
        for i, url in enumerate(st.session_state.knowledge_urls):
            st.text(f"{i+1}. {url}")
        
        # Add new URL
        st.divider()
        new_url = st.text_input(
            "添加新URL", 
            placeholder="https://www.theunwindai.com/p/mcp-vs-a2a-complementing-or-supplementing",
            help="输入要添加到知识库的 URL"
        )
        
        if st.button("➕ 添加网址", type="primary"):
            if new_url:
                if new_url not in st.session_state.knowledge_urls:
                    st.session_state.knowledge_urls.append(new_url)
                with st.spinner("📥 正在加载新文档..."):
                    if new_url not in st.session_state.urls_loaded:
                        knowledge.add_content(url=new_url)
                        st.session_state.urls_loaded.add(new_url)
                st.success(f"✅ 已添加: {new_url}")
                st.rerun()  # Refresh to show new URL
            else:
                st.error("请输入URL")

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
    if st.button("🚀 获取带推理的答案", type="primary"):
        if query:
            # Create containers for streaming updates
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("### 🧠 推理过程")
                reasoning_container = st.container()
                reasoning_placeholder = reasoning_container.empty()
            
            with col2:
                st.markdown("### 💡 答案")
                answer_container = st.container()
                answer_placeholder = answer_container.empty()
            
            # Variables to accumulate content
            citations = []
            answer_text = ""
            reasoning_text = ""
            
            # Stream the agent's response
            with st.spinner("🔍 搜索并推理中..."):
                for chunk in agent.run(
                    query,
                    stream=True,  # Enable streaming
                    stream_events=True,  # Stream all events including reasoning
                ):
                    # Update reasoning display
                    if hasattr(chunk, 'reasoning_content') and chunk.reasoning_content:
                        reasoning_text = chunk.reasoning_content
                        reasoning_placeholder.markdown(
                            reasoning_text, 
                            unsafe_allow_html=True
                        )
                    
                    # Update answer display
                    if hasattr(chunk, 'content') and chunk.content and isinstance(chunk.content, str):
                        answer_text += chunk.content
                        answer_placeholder.markdown(
                            answer_text, 
                            unsafe_allow_html=True
                        )
                    
                    # Collect citations
                    if hasattr(chunk, 'citations') and chunk.citations:
                        if hasattr(chunk.citations, 'urls') and chunk.citations.urls:
                            citations = chunk.citations.urls
            
            # Show citations if available
            if citations:
                st.divider()
                st.subheader("📚 来源")
                for cite in citations:
                    title = cite.title or cite.url
                    st.markdown(f"- [{title}]({cite.url})")
        else:
            st.error("请输入问题")

else:
    # Show instructions if API keys are missing
    st.info("""
    👋 **欢迎使用！要使用此应用，您需要：**
    
    1. **Google API密钥** - 用于Gemini AI模型
       - 在 [aistudio.google.com](https://aistudio.google.com/apikey) 注册
    
    2. **OpenAI API密钥** - 用于嵌入
       - 在 [platform.openai.com](https://platform.openai.com/) 注册
    
    拥有这两个密钥后，请在上方输入以开始使用！
    """)

# Footer with explanation
st.divider()
with st.expander("📖 这是如何工作的"):
    st.markdown("""
    **该应用使用 Agno 框架创建智能问答系统：**
    
    1. **知识加载**：处理并存储 URL 到向量数据库（LanceDB）
    2. **向量搜索**：使用 OpenAI 的嵌入模型进行语义搜索以查找相关信息
    3. **推理工具**：智能体使用特殊工具逐步思考问题
    4. **Gemini AI**：Google 的 Gemini 模型处理信息并生成答案
    
    **关键组件：**
    - `Knowledge`：管理从 URL 加载文档
    - `LanceDb`：向量数据库，用于高效相似性搜索
    - `OpenAIEmbedder`：使用 OpenAI 的嵌入模型将文本转换为嵌入向量
    - `ReasoningTools`：启用逐步推理
    - `Agent`：编排所有功能以回答问题
    """)