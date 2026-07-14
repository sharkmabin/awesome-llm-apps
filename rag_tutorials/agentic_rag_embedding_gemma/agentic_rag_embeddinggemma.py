import streamlit as st
from agno.agent import Agent
from agno.knowledge.embedder.ollama import OllamaEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.models.ollama import Ollama
from agno.vectordb.lancedb import LanceDb, SearchType

# Page configuration
st.set_page_config(
    page_title="使用 Google EmbeddingGemma 的智能代理 RAG",
    page_icon="🔥",
    layout="wide"
)

@st.cache_resource
def load_knowledge_base():
    knowledge_base = Knowledge(
        vector_db=LanceDb(
            table_name="recipes",
            uri="tmp/lancedb",
            search_type=SearchType.vector,
            embedder=OllamaEmbedder(id="embeddinggemma:latest", dimensions=768),
        ),
    )
    return knowledge_base

# Initialize URLs in session state
if 'urls' not in st.session_state:
    st.session_state.urls = []
if 'urls_loaded' not in st.session_state:
    st.session_state.urls_loaded = set()

kb = load_knowledge_base()

# Load initial URLs if any (only load once per URL)
for url in st.session_state.urls:
    if url not in st.session_state.urls_loaded:
        kb.add_content(url=url)
        st.session_state.urls_loaded.add(url)

agent = Agent(
    model=Ollama(id="llama3.2:latest"),
    knowledge=kb,
    instructions=[
        "Search the knowledge base for relevant information and base your answers on it.",
        "Be clear, and generate well-structured answers.",
        "Use clear headings, bullet points, or numbered lists where appropriate.",
    ],
    search_knowledge=True,
    debug_mode=False,
    markdown=True,
)

# Sidebar for adding knowledge sources
with st.sidebar:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("google.png")
    with col2:
        st.image("ollama.png")
    with col3:
        st.image("agno.png")
    st.header("🌐 添加知识源")
    new_url = st.text_input(
        "添加网址",
        placeholder="https://example.com/sample.pdf",
        help="输入要添加到知识库的PDF URL",
    )
    if st.button("➕ 添加网址", type="primary"):
        if new_url:
            if new_url not in st.session_state.urls:
                st.session_state.urls.append(new_url)
                with st.spinner("📥 正在添加新 URL..."):
                    kb.add_content(url=new_url)
                    st.session_state.urls_loaded.add(new_url)
                st.success(f"✅ 已添加: {new_url}")
                st.rerun()
            else:
                st.warning("此 URL 已经被添加过了。")
        else:
            st.error("请输入URL")

    # Display current URLs
    if st.session_state.urls:
        st.subheader("📚 当前知识来源")
        for i, url in enumerate(st.session_state.urls, 1):
            st.markdown(f"{i}. {url}")

# Main title and description
st.title("🔥 使用 EmbeddingGemma 的智能代理 RAG（100% 本地）")
st.markdown(
    """
此应用演示了通过 [Ollama](https://ollama.com/) 使用本地模型的代理 RAG 系统：

- **EmbeddingGemma** 用于创建向量嵌入
- **LanceDB** 作为本地向量数据库

在侧边栏添加 PDF URL 开始，并询问内容相关问题。
    """
)
                
query = st.text_input("输入您的问题：")

# Simple answer generation
if st.button("🚀 获取答案", type="primary"):
    if not query:
        st.error("请输入问题")
    else:
        st.markdown("### 💡 答案")
        
        with st.spinner("🔍 搜索知识并生成答案..."):
            try:
                response = ""
                resp_container = st.empty()
                gen = agent.run(query, stream=True)
                for resp_chunk in gen:
                    # Display response
                    if resp_chunk.content is not None:
                        response += resp_chunk.content
                        resp_container.markdown(response)
            except Exception as e:
                st.error(f"错误: {e}")

with st.expander("📖 这是如何工作的"):
    st.markdown(
        """
**该应用程序使用 Agno 框架创建智能问答系统：**

1. **知识加载**：处理并存储 PDF URL 到 LanceDB 向量数据库
2. **EmbeddingGemma 作为嵌入器**：EmbeddingGemma 生成本地嵌入用于语义搜索
3. **Llama 3.2**：Llama 3.2 模型根据检索到的上下文生成答案

**关键组件：**
- `EmbeddingGemma` 作为嵌入器
- `LanceDB` 作为向量数据库
- `Knowledge`：管理从 PDF URL 加载文档
- `OllamaEmbedder`：使用 EmbeddingGemma 进行嵌入
- `Agno Agent`：协调一切以回答问题
        """
    )
