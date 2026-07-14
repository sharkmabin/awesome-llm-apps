import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from agno.agent import Agent
from agno.run.agent import RunOutput
from composio_agno import ComposioToolSet, Action
from agno.models.together import Together

# Load environment variables
load_dotenv()

# Set page config
st.set_page_config(
    page_title="AI 深度研究智能体",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar for API keys
st.sidebar.header("⚙️ 配置")

# API key inputs
together_api_key = st.sidebar.text_input(
    "Together AI API 密钥", 
    value=os.getenv("TOGETHER_API_KEY", ""),
    type="password",
    help="从 https://together.ai 获取您的 API 密钥"
)

composio_api_key = st.sidebar.text_input(
    "Composio API 密钥", 
    value=os.getenv("COMPOSIO_API_KEY", ""),
    type="password",
    help="从 https://composio.ai 获取您的 API 密钥"
)

# Sidebar info
st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "此AI深度研究智能体使用Together AI的Qwen模型和Composio工具对任何主题进行综合研究。"
    "它生成研究问题，寻找答案，并编制专业报告。"
)

st.sidebar.markdown("### 使用工具")
st.sidebar.markdown("- 🔍 Tavily 搜索")
st.sidebar.markdown("- 🧠 Perplexity AI")
st.sidebar.markdown("- 📄 Google Docs 集成")

# Initialize session state
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'question_answers' not in st.session_state:
    st.session_state.question_answers = []
if 'report_content' not in st.session_state:
    st.session_state.report_content = ""
if 'research_complete' not in st.session_state:
    st.session_state.research_complete = False

# Main content
st.title("🔍 AI 深度研究智能体，集成 Agno 和 Composio")

# Function to initialize the LLM and tools
def initialize_agents(together_key, composio_key):
    # Initialize Together AI LLM
    llm = Together(id="Qwen/Qwen3-235B-A22B-fp8-tput", api_key=together_key)
    
    # Set up Composio tools
    toolset = ComposioToolSet(api_key=composio_key)
    composio_tools = toolset.get_tools(actions=[
        Action.COMPOSIO_SEARCH_TAVILY_SEARCH, 
        Action.PERPLEXITYAI_PERPLEXITY_AI_SEARCH, 
        Action.GOOGLEDOCS_CREATE_DOCUMENT_MARKDOWN
    ])
    
    return llm, composio_tools

# Function to create agents
def create_agents(llm, composio_tools):
    # Create the question generator agent
    question_generator = Agent(
        name="Question Generator",
        model=llm,
        instructions="""
        You are an expert at breaking down research topics into specific questions.
        Generate exactly 5 specific yes/no research questions about the given topic in the specified domain.
        Respond ONLY with the text of the 5 questions formatted as a numbered list, and NOTHING ELSE.
        """
    )
    
    return question_generator

# Function to extract questions after think tag
def extract_questions_after_think(text):
    if "</think>" in text:
        return text.split("</think>", 1)[1].strip()
    return text.strip()

# Function to generate research questions
def generate_questions(llm, composio_tools, topic, domain):
    question_generator = create_agents(llm, composio_tools)
    
    with st.spinner("🤖 正在生成研究问题..."):
        questions_task: RunOutput = question_generator.run(
            f"Generate exactly 5 specific yes/no research questions about the topic '{topic}' in the domain '{domain}'."
        )
        questions_text = questions_task.content
        questions_only = extract_questions_after_think(questions_text)
        
        # Extract questions into a list
        questions_list = [q.strip() for q in questions_only.split('\n') if q.strip()]
        st.session_state.questions = questions_list
        return questions_list

# Function to research a specific question
def research_question(llm, composio_tools, topic, domain, question):
    research_task = Agent(
        model=llm,
        tools=[composio_tools],
        instructions=f"You are a sophisticated research assistant. Answer the following research question about the topic '{topic}' in the domain '{domain}':\n\n{question}\n\nUse the PERPLEXITYAI_PERPLEXITY_AI_SEARCH and COMPOSIO_SEARCH_TAVILY_SEARCH tools to provide a concise, well-sourced answer."
    )
    
    research_result: RunOutput = research_task.run()
    return research_result.content

# Function to compile final report
def compile_report(llm, composio_tools, topic, domain, question_answers):
    with st.spinner("📝 正在编译最终报告并创建 Google 文档..."):
        qa_sections = "\n".join(
            f"<h2>{idx+1}. {qa['question']}</h2>\n<p>{qa['answer']}</p>" 
            for idx, qa in enumerate(question_answers)
        )
        
        compile_report_task = Agent(
            name="Report Compiler",
            model=llm,
            tools=[composio_tools],
            instructions=f"""
            You are a sophisticated research assistant. Compile the following research findings into a professional, McKinsey-style report. The report should be structured as follows:

            1. Executive Summary/Introduction: Briefly introduce the topic and domain, and summarize the key findings.
            2. Research Analysis: For each research question, create a section with a clear heading and provide a detailed, analytical answer. Do NOT use a Q&A format; instead, weave the answer into a narrative and analytical style.
            3. Conclusion/Implications: Summarize the overall insights and implications of the research.

            Use clear, structured HTML for the report.

            Topic: {topic}
            Domain: {domain}

            Research Questions and Findings (for your reference):
            {qa_sections}

            Use the GOOGLEDOCS_CREATE_DOCUMENT_MARKDOWN tool to create a Google Doc with the report. The text should be in HTML format. You have to create the google document with all the compiled info. You have to do it.
            """
        )
        
        compile_result: RunOutput = compile_report_task.run()
        st.session_state.report_content = compile_result.content
        st.session_state.research_complete = True
        return compile_result.content

# Main application flow
if together_api_key and composio_api_key:
    # Initialize agents
    llm, composio_tools = initialize_agents(together_api_key, composio_api_key)
    
    # Main content area
    st.header("研究主题")
    
    # Input fields
    col1, col2 = st.columns(2)
    with col1:
        topic = st.text_input("您想研究什么话题？", placeholder="美国关税")
    with col2:
        domain = st.text_input("这个主题属于哪个领域？", placeholder="政治、经济、技术等")
    
    # Generate questions section
    if topic and domain and st.button("生成研究问题", key="generate_questions"):
        # Generate questions
        questions = generate_questions(llm, composio_tools, topic, domain)
        
        # Display the generated questions
        st.header("研究问题")
        for i, question in enumerate(questions):
            st.markdown(f"**{i+1}. {question}**")
    
    # Research section - only show if we have questions
    if st.session_state.questions and st.button("开始研究", key="start_research"):
        st.header("研究结果")
        
        # Reset answers
        question_answers = []
        
        # Research each question
        progress_bar = st.progress(0)
        
        for i, question in enumerate(st.session_state.questions):
            # Update progress
            progress_bar.progress((i) / len(st.session_state.questions))
            
            # Research the question
            with st.spinner(f"🔍 正在研究问题 {i+1}..."):
                answer = research_question(llm, composio_tools, topic, domain, question)
                question_answers.append({"question": question, "answer": answer})
            
            # Display the answer
            st.subheader(f"问题 {i+1}：")
            st.markdown(f"**{question}**")
            st.markdown(answer)
            
            # Update progress again
            progress_bar.progress((i + 1) / len(st.session_state.questions))
        
        # Store the answers
        st.session_state.question_answers = question_answers
        
        # Compile report button
        if st.button("编制最终报告", key="compile_report"):
            report_content = compile_report(llm, composio_tools, topic, domain, question_answers)
            
            # Display the report content
            st.header("最终报告")
            st.success("您的报告已生成，并已创建 Google 文档。")
            
            # Show the full report content
            with st.expander("查看完整报告内容", expanded=True):
                st.markdown(report_content)
    
    # Display previous results if available
    if len(st.session_state.question_answers) > 0 and not st.session_state.research_complete:
        st.header("先前研究结果")
        
        # Display research results
        for i, qa in enumerate(st.session_state.question_answers):
            with st.expander(f"问题 {i+1}：{qa['question']}"):
                st.markdown(qa['answer'])
    
    # Display final report if available
    if st.session_state.research_complete and st.session_state.report_content:
        st.header("最终报告")
        
        # Display the report content
        st.success("您的报告已生成，并已创建 Google 文档。")
        
        # Show the full report content
        with st.expander("查看完整报告内容", expanded=True):
            st.markdown(st.session_state.report_content)

else:
    # API keys not provided
    st.warning("⚠️ 请在侧边栏中输入 Together AI 和 Composio API 密钥以开始使用。")
    
    # Example UI
    st.header("工作原理")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("1️⃣ 定义主题")
        st.write("输入您的研究主题和领域以开始研究过程。")
    
    with col2:
        st.subheader("2️⃣ 生成问题")
        st.write("AI 生成具体的研究问题来深入探讨您的主题。")
        
    with col3:
        st.subheader("3️⃣ 编译报告")
        st.write("研究发现将整理成专业报告并保存至Google Docs。")
