import streamlit as st
import asyncio
import time
import json
from datetime import datetime
from agents import Agent, Runner, RunConfig, SQLiteSession
from agents.exceptions import (
    AgentsException,
    MaxTurnsExceeded,
    ModelBehaviorError,
    UserError
)
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="智能体运行器演示",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize agents
@st.cache_resource
def initialize_agents():
    """Initialize agents for different demonstrations"""
    
    execution_agent = Agent(
        name="Execution Demo Agent",
        instructions="""
        You are a helpful assistant demonstrating different execution patterns.
        
        Provide clear, informative responses that help users understand:
        - Synchronous execution (blocking)
        - Asynchronous execution (non-blocking)
        - Streaming execution (real-time)
        
        Keep responses appropriate for the execution method being demonstrated.
        """
    )
    
    conversation_agent = Agent(
        name="Conversation Agent",
        instructions="You are a helpful assistant that remembers conversation context. Reply concisely but reference previous context when relevant."
    )
    
    config_agent = Agent(
        name="Configuration Demo Agent",
        instructions="You are a helpful assistant that demonstrates run configuration options. Be precise and informative."
    )
    
    streaming_agent = Agent(
        name="Streaming Demo Agent",
        instructions="""
        You are a helpful assistant that demonstrates streaming capabilities.
        
        When asked to write long content, be comprehensive and detailed.
        When asked technical questions, provide thorough explanations.
        """
    )
    
    return execution_agent, conversation_agent, config_agent, streaming_agent

# Session management
class StreamingCapture:
    def __init__(self):
        self.events = []
        self.content = ""
        self.start_time = None
        self.end_time = None
    
    def reset(self):
        self.events = []
        self.content = ""
        self.start_time = None
        self.end_time = None

# Initialize session state
if 'session_manager' not in st.session_state:
    st.session_state.session_manager = {}
if 'streaming_capture' not in st.session_state:
    st.session_state.streaming_capture = StreamingCapture()

# Main UI
def main():
    st.title("🚀 智能体运行器演示")
    st.markdown("**演示 OpenAI Agents SDK 执行能力**")
    
    # Initialize agents
    execution_agent, conversation_agent, config_agent, streaming_agent = initialize_agents()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ 执行配置")
        
        demo_type = st.selectbox(
            "Select Demo Type",
            ["Execution Methods", "Conversation Management", "Run Configuration", "Streaming Events", "Exception Handling"]
        )
        
        st.divider()
        
        # Global settings
        st.subheader("全局设置")
        
        # Model configuration
        model_choice = st.selectbox(
            "Model",
            ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"],
            index=0
        )
        
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1
        )
        
        max_turns = st.number_input(
            "最大回合数",
            min_value=1,
            max_value=20,
            value=10
        )
    
    # Main content area
    if demo_type == "Execution Methods":
        render_execution_methods(execution_agent, model_choice, temperature, max_turns)
    elif demo_type == "Conversation Management":
        render_conversation_management(conversation_agent, model_choice, temperature, max_turns)
    elif demo_type == "Run Configuration":
        render_run_configuration(config_agent, model_choice, temperature, max_turns)
    elif demo_type == "Streaming Events":
        render_streaming_events(streaming_agent, model_choice, temperature, max_turns)
    elif demo_type == "Exception Handling":
        render_exception_handling(execution_agent, model_choice, temperature, max_turns)

def render_execution_methods(agent, model_choice, temperature, max_turns):
    """Render the execution methods demo"""
    st.header("⚡ 执行方法演示")
    st.markdown("比较同步、异步和流式执行模式")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("🔄 同步（阻塞）")
        st.caption("Runner.run_sync() - 阻塞直到完成")
        
        with st.form("sync_form"):
            sync_input = st.text_area("您的消息:", key="sync_input", value="Explain synchronous execution in simple terms")
            sync_submitted = st.form_submit_button("Run Sync")
            
            if sync_submitted and sync_input:
                with st.spinner("正在同步处理..."):
                    start_time = time.time()
                    
                    try:
                        result = Runner.run_sync(agent, sync_input)
                        execution_time = time.time() - start_time
                        
                        st.success(f"✅ 完成耗时 {execution_time:.2f}s")
                        st.write("**回复:**")
                        st.write(result.final_output)
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")
    
    with col2:
        st.subheader("⚡ 异步（非阻塞）")
        st.caption("Runner.run() - 返回可等待对象")
        
        with st.form("async_form"):
            async_input = st.text_area("您的消息:", key="async_input", value="Explain asynchronous execution benefits")
            async_submitted = st.form_submit_button("Run Async")
            
            if async_submitted and async_input:
                with st.spinner("正在异步处理..."):
                    start_time = time.time()
                    
                    try:
                        result = asyncio.run(Runner.run(agent, async_input))
                        execution_time = time.time() - start_time
                        
                        st.success(f"✅ 完成耗时 {execution_time:.2f}s")
                        st.write("**回复:**")
                        st.write(result.final_output)
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")
    
    with col3:
        st.subheader("🌊 流式传输（实时）")
        st.caption("Runner.run_streamed() - 实时更新")
        
        with st.form("streaming_form"):
            streaming_input = st.text_area("您的消息:", key="streaming_input", value="Write a detailed explanation of streaming execution")
            streaming_submitted = st.form_submit_button("Run Streaming")
            
            if streaming_submitted and streaming_input:
                st.info("🔄 流式响应...")
                
                # Create containers for streaming output
                response_container = st.empty()
                progress_container = st.empty()
                
                try:
                    full_response = ""
                    start_time = time.time()
                    
                    async def stream_response():
                        nonlocal full_response
                        async for event in Runner.run_streamed(agent, streaming_input):
                            if hasattr(event, 'content') and event.content:
                                full_response += event.content
                                response_container.write(f"**Response:**\n{full_response}")
                        
                        execution_time = time.time() - start_time
                        progress_container.success(f"✅ Streaming completed in {execution_time:.2f}s")
                    
                    asyncio.run(stream_response())
                    
                except Exception as e:
                    st.error(f"❌ 流式传输错误：{e}")

def render_conversation_management(agent, model_choice, temperature, max_turns):
    """Render the conversation management demo"""
    st.header("💬 会话管理演示")
    st.markdown("比较手动对话线程与自动会话管理")
    
    tab1, tab2 = st.tabs(["手动线程", "会话管理"])
    
    with tab1:
        st.subheader("🔧 手动对话线程")
        st.caption("使用result.to_input_list()处理对话历史")
        
        # Initialize conversation history in session state
        if 'manual_conversation' not in st.session_state:
            st.session_state.manual_conversation = []
        
        with st.form("manual_form"):
            manual_input = st.text_input("您的消息:")
            manual_submitted = st.form_submit_button("Send Message")
            
            if manual_submitted and manual_input:
                with st.spinner("Processing..."):
                    try:
                        # Build input list manually
                        input_list = st.session_state.manual_conversation.copy()
                        input_list.append({"role": "user", "content": manual_input})
                        
                        result = asyncio.run(Runner.run(agent, input_list))
                        
                        # Update conversation history
                        st.session_state.manual_conversation = result.to_input_list()
                        
                        st.success("消息已发送！")
                        st.write(f"**助手:** {result.final_output}")
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")
        
        # Show conversation history
        if st.button("📋 显示手动历史"):
            if st.session_state.manual_conversation:
                st.write("**对话历史:**")
                for i, item in enumerate(st.session_state.manual_conversation, 1):
                    role_emoji = "👤" if item['role'] == 'user' else "🤖"
                    st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {item['content']}")
            else:
                st.info("暂无对话历史。")
        
        if st.button("🗑️ 清除手动历史记录"):
            st.session_state.manual_conversation = []
            st.success("手动清除对话历史！")
    
    with tab2:
        st.subheader("🔄 自动会话管理")
        st.caption("使用 SQLiteSession 进行自动对话记忆")
        
        session_id = "demo_conversation"
        
        with st.form("session_form"):
            session_input = st.text_input("您的消息:")
            session_submitted = st.form_submit_button("Send Message")
            
            if session_submitted and session_input:
                with st.spinner("Processing..."):
                    try:
                        # Get or create session
                        if session_id not in st.session_state.session_manager:
                            st.session_state.session_manager[session_id] = SQLiteSession(session_id)
                        
                        session = st.session_state.session_manager[session_id]
                        result = asyncio.run(Runner.run(agent, session_input, session=session))
                        
                        st.success("消息已发送！")
                        st.write(f"**助手:** {result.final_output}")
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")
        
        # Show session history
        if st.button("📋 显示会话历史"):
            if session_id in st.session_state.session_manager:
                session = st.session_state.session_manager[session_id]
                try:
                    items = asyncio.run(session.get_items())
                    if items:
                        st.write("**会话历史:**")
                        for i, item in enumerate(items, 1):
                            role_emoji = "👤" if item['role'] == 'user' else "🤖"
                            st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {item['content']}")
                    else:
                        st.info("暂无会话历史。")
                except Exception as e:
                    st.error(f"❌ 检索历史记录时出错: {e}")
            else:
                st.info("尚未创建会话。")
        
        if st.button("🗑️ 清除会话历史记录"):
            if session_id in st.session_state.session_manager:
                try:
                    session = st.session_state.session_manager[session_id]
                    asyncio.run(session.clear_session())
                    del st.session_state.session_manager[session_id]
                    st.success("会话历史已清除！")
                except Exception as e:
                    st.error(f"❌ 清除会话时出错：{e}")

def render_run_configuration(agent, model_choice, temperature, max_turns):
    """Render the run configuration demo"""
    st.header("⚙️ 运行配置演示")
    st.markdown("演示高级运行配置选项与 RunConfig。")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎛️ 基础配置")
        
        with st.form("basic_config_form"):
            st.write("**模型设置:**")
            config_temperature = st.slider("Temperature", 0.0, 2.0, 0.1, 0.1, key="config_temp")
            config_top_p = st.slider("Top P", 0.0, 1.0, 0.9, 0.1, key="config_top_p")
            config_max_turns = st.number_input("最大回合数", 1, 20, 5, key="config_turns")
            
            config_input = st.text_area("您的消息:", value="Explain the weather in exactly 3 sentences.")
            config_submitted = st.form_submit_button("Run with Config")
            
            if config_submitted and config_input:
                with st.spinner("正在使用配置处理..."):
                    try:
                        run_config = RunConfig(
                            model=model_choice,
                            model_settings={
                                "temperature": config_temperature,
                                "top_p": config_top_p
                            },
                            max_turns=config_max_turns,
                            workflow_name="basic_config_demo"
                        )
                        
                        start_time = time.time()
                        result = asyncio.run(Runner.run(agent, config_input, run_config=run_config))
                        execution_time = time.time() - start_time
                        
                        st.success(f"✅ 完成耗时 {execution_time:.2f}s")
                        st.write("**回复:**")
                        st.write(result.final_output)
                        
                        # Show configuration used
                        st.write("**使用配置:**")
                        st.json({
                            "model": model_choice,
                            "temperature": config_temperature,
                            "top_p": config_top_p,
                            "max_turns": config_max_turns
                        })
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")
    
    with col2:
        st.subheader("📊 跟踪配置")
        
        with st.form("tracing_config_form"):
            st.write("**追踪设置:**")
            workflow_name = st.text_input("工作流程名称", value="production_workflow")
            group_id = st.text_input("群组 ID", value="user_session_456")
            user_id = st.text_input("用户ID", value="user_123")
            feature_name = st.text_input("Feature", value="chat_assistance")
            
            tracing_input = st.text_area("您的消息:", value="What are the benefits of structured logging?")
            tracing_submitted = st.form_submit_button("Run with Tracing")
            
            if tracing_submitted and tracing_input:
                with st.spinner("正在使用跟踪处理..."):
                    try:
                        run_config = RunConfig(
                            model=model_choice,
                            tracing_disabled=False,
                            trace_include_sensitive_data=False,
                            workflow_name=workflow_name,
                            group_id=group_id,
                            trace_metadata={
                                "user_id": user_id,
                                "feature": feature_name,
                                "timestamp": datetime.now().isoformat()
                            }
                        )
                        
                        start_time = time.time()
                        result = asyncio.run(Runner.run(agent, tracing_input, run_config=run_config))
                        execution_time = time.time() - start_time
                        
                        st.success(f"✅ 带追踪功能完成，耗时 {execution_time:.2f} 秒")
                        st.write("**回复:**")
                        st.write(result.final_output)
                        
                        # Show tracing configuration
                        st.write("**追踪配置:**")
                        st.json({
                            "workflow_name": workflow_name,
                            "group_id": group_id,
                            "metadata": {
                                "user_id": user_id,
                                "feature": feature_name
                            }
                        })
                        
                    except Exception as e:
                        st.error(f"❌ 错误: {e}")

def render_streaming_events(agent, model_choice, temperature, max_turns):
    """Render the streaming events demo"""
    st.header("🌊 流式传输事件演示")
    st.markdown("演示高级流事件处理和实时分析。")
    
    tab1, tab2 = st.tabs(["基础流式传输", "高级分析"])
    
    with tab1:
        st.subheader("🎯 基础流式处理与事件处理")
        
        with st.form("streaming_basic_form"):
            streaming_input = st.text_area(
                "您的消息:", 
                value="Write a comprehensive explanation of how machine learning works, including examples."
            )
            streaming_submitted = st.form_submit_button("Start Streaming")
            
            if streaming_submitted and streaming_input:
                st.info("🔄 流式传输进行中...")
                
                # Create containers
                response_container = st.empty()
                stats_container = st.empty()
                
                try:
                    full_response = ""
                    events_count = 0
                    start_time = time.time()
                    
                    async def process_streaming():
                        nonlocal full_response, events_count
                        
                        async for event in Runner.run_streamed(agent, streaming_input):
                            events_count += 1
                            
                            if hasattr(event, 'content') and event.content:
                                full_response += event.content
                                
                                # Update display
                                response_container.write(f"**Response:**\n{full_response}")
                                
                                # Update stats
                                elapsed = time.time() - start_time
                                char_count = len(full_response)
                                word_count = len(full_response.split())
                                
                                stats_container.metric(
                                    label="Streaming Progress",
                                    value=f"{char_count} chars, {word_count} words",
                                    delta=f"{elapsed:.1f}s elapsed"
                                )
                    
                    asyncio.run(process_streaming())
                    
                    final_time = time.time() - start_time
                    st.success(f"✅ 流式处理完成！{events_count} 个事件在 {final_time:.2f}s 内")
                    
                except Exception as e:
                    st.error(f"❌ 流式传输错误：{e}")
    
    with tab2:
        st.subheader("📈 高级流式分析")
        
        with st.form("streaming_analytics_form"):
            analytics_input = st.text_area(
                "您的消息:", 
                value="Explain the benefits and challenges of renewable energy in detail."
            )
            analytics_submitted = st.form_submit_button("Stream with Analytics")
            
            if analytics_submitted and analytics_input:
                st.info("🔄 带分析的流式传输...")
                
                # Create analytics containers
                response_container = st.empty()
                metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
                
                try:
                    analytics = {
                        "chunks": [],
                        "chunk_sizes": [],
                        "timestamps": [],
                        "content": ""
                    }
                    
                    start_time = time.time()
                    
                    async def process_analytics_streaming():
                        async for event in Runner.run_streamed(agent, analytics_input):
                            current_time = time.time()
                            
                            if hasattr(event, 'content') and event.content:
                                # Collect analytics
                                analytics["chunks"].append(event.content)
                                analytics["chunk_sizes"].append(len(event.content))
                                analytics["timestamps"].append(current_time - start_time)
                                analytics["content"] += event.content
                                
                                # Update display
                                response_container.write(f"**Response:**\n{analytics['content']}")
                                
                                # Update metrics
                                with metrics_col1:
                                    st.metric("Chunks", len(analytics["chunks"]))
                                
                                with metrics_col2:
                                    avg_chunk_size = sum(analytics["chunk_sizes"]) / len(analytics["chunk_sizes"])
                                    st.metric("平均块大小", f"{avg_chunk_size:.1f} chars")
                                
                                with metrics_col3:
                                    elapsed = current_time - start_time
                                    if elapsed > 0:
                                        chars_per_sec = len(analytics["content"]) / elapsed
                                        st.metric("Speed", f"{chars_per_sec:.1f} chars/s")
                    
                    asyncio.run(process_analytics_streaming())
                    
                    # Final analytics
                    total_time = time.time() - start_time
                    total_words = len(analytics["content"].split())
                    
                    st.success(f"✅ 分析完成！")
                    
                    # Display final analytics
                    st.write("**最终分析:**")
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("总时间", f"{total_time:.2f}s")
                    
                    with col2:
                        st.metric("字数总计", total_words)
                    
                    with col3:
                        st.metric("总块数", len(analytics["chunks"]))
                    
                    with col4:
                        if total_time > 0:
                            st.metric("Words/Second", f"{total_words/total_time:.1f}")
                    
                except Exception as e:
                    st.error(f"❌ 分析流错误：{e}")

def render_exception_handling(agent, model_choice, temperature, max_turns):
    """Render the exception handling demo"""
    st.header("⚠️ 异常处理演示")
    st.markdown("演示针对不同 SDK 错误场景的正确异常处理。")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚫 达到最大轮次异常")
        st.caption("触发 MaxTurnsExceeded 异常")
        
        with st.form("maxturns_form"):
            max_turns_test = st.number_input("最大回合数（设小以触发）", 1, 5, 2)
            maxturns_input = st.text_area(
                "您的消息:", 
                value="Keep asking me questions and I'll keep responding. Let's have a long conversation."
            )
            maxturns_submitted = st.form_submit_button("Test MaxTurns")
            
            if maxturns_submitted and maxturns_input:
                try:
                    run_config = RunConfig(max_turns=max_turns_test)
                    result = asyncio.run(Runner.run(agent, maxturns_input, run_config=run_config))
                    st.success("✅ 未达到最大轮数限制已完成")
                    st.write(f"**响应：** {result.final_output}")
                    
                except MaxTurnsExceeded as e:
                    st.warning(f"⚠️ 超过最大轮数：{e}")
                    st.info("在 max_turns 设置过低的情况下，复杂对话时这是预期的行为。")
                    
                except Exception as e:
                    st.error(f"❌ 意外错误：{e}")
    
    with col2:
        st.subheader("🔧 通用异常处理")
        st.caption("全面的异常处理")
        
        with st.form("exception_form"):
            exception_input = st.text_area("您的消息:", value="Tell me about artificial intelligence")
            exception_submitted = st.form_submit_button("Test Exception Handling")
            
            if exception_submitted and exception_input:
                try:
                    with st.spinner("正在使用完整异常处理处理..."):
                        result = asyncio.run(Runner.run(agent, exception_input))
                        st.success("✅ 处理成功")
                        st.write(f"**响应：** {result.final_output}")
                        
                except MaxTurnsExceeded as e:
                    st.warning(f"⚠️ 达到最大轮数限制：{e}")
                    st.info("考虑增加 max_turns 或简化请求。")
                    
                except ModelBehaviorError as e:
                    st.error(f"🤖 模型行为错误：{e}")
                    st.info("该模型产生了意外输出。请尝试重新表述您的请求。")
                    
                except UserError as e:
                    st.error(f"👤 用户错误: {e}")
                    st.info("请求存在问题。请检查您的输入。")
                    
                except AgentsException as e:
                    st.error(f"🔧 SDK 错误：{e}")
                    st.info("Agents SDK 内发生错误。")
                    
                except Exception as e:
                    st.error(f"❌ 意外错误：{e}")
                    st.info("发生未预期的错误。请重试。")
    
    # Exception handling reference
    st.divider()
    st.subheader("📚 异常处理参考")
    
    exception_info = {
        "MaxTurnsExceeded": "Agent hit the maximum conversation turns limit",
        "ModelBehaviorError": "LLM produced malformed or unexpected output",
        "UserError": "Invalid SDK usage or request parameters", 
        "AgentsException": "Base exception for all SDK-related errors",
        "InputGuardrailTripwireTriggered": "Input validation failed",
        "OutputGuardrailTripwireTriggered": "Output validation failed"
    }
    
    for exception, description in exception_info.items():
        st.write(f"**{exception}**: {description}")

# Footer
def render_footer():
    st.divider()
    st.markdown("""
    ### 🎯 智能体运行器功能演示
    
    1. **执行方式**：同步、异步和流式执行模式
    2. **对话管理**：手动线程 vs 自动会话
    3. **运行配置**：模型设置、追踪和工作流管理
    4. **流式事件**：实时处理和分析
    5. **异常处理**：全面的错误处理模式
    
    **主要优势：**
    - 针对不同用例的灵活执行模式
    - 带会话的自动对话记忆
    - 针对生产部署的高级配置
    - 更好的用户体验的实时流式处理
    - 生产可靠性的强大错误处理
    """)

if __name__ == "__main__":
    main()
    render_footer()
