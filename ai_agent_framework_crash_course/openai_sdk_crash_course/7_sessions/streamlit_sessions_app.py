import streamlit as st
import asyncio
import os
from datetime import datetime
from agents import Agent, Runner, SQLiteSession
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="会话管理演示",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize agents
@st.cache_resource
def initialize_agents():
    """Initialize AI agents for different use cases"""
    
    main_agent = Agent(
        name="Session Demo Assistant",
        instructions="""
        You are a helpful assistant demonstrating session memory capabilities.
        
        Remember previous conversation context and reference it when relevant.
        Reply concisely but show that you remember previous interactions.
        Be friendly and professional.
        """
    )
    
    support_agent = Agent(
        name="Support Agent",
        instructions="You are a customer support representative. Help with account and technical issues. Be helpful and solution-oriented."
    )
    
    sales_agent = Agent(
        name="Sales Agent", 
        instructions="You are a sales representative. Help with product information and purchases. Be enthusiastic and informative."
    )
    
    return main_agent, support_agent, sales_agent

# Session management functions
class SessionManager:
    def __init__(self):
        self.sessions = {}
    
    def get_session(self, session_id: str, db_file: str = "demo_sessions.db"):
        """Get or create a session"""
        if session_id not in self.sessions:
            self.sessions[session_id] = SQLiteSession(session_id, db_file)
        return self.sessions[session_id]
    
    async def clear_session(self, session_id: str):
        """Clear a specific session"""
        if session_id in self.sessions:
            await self.sessions[session_id].clear_session()
            del self.sessions[session_id]
    
    async def get_session_items(self, session_id: str, limit: int = None):
        """Get conversation items from a session"""
        if session_id in self.sessions:
            return await self.sessions[session_id].get_items(limit=limit)
        return []
    
    async def add_custom_items(self, session_id: str, items: list):
        """Add custom items to a session"""
        if session_id in self.sessions:
            await self.sessions[session_id].add_items(items)
    
    async def pop_last_item(self, session_id: str):
        """Remove the last item from a session"""
        if session_id in self.sessions:
            return await self.sessions[session_id].pop_item()
        return None

# Initialize session manager
if 'session_manager' not in st.session_state:
    st.session_state.session_manager = SessionManager()

# Main UI
def main():
    st.title("🔄 会话管理演示")
    st.markdown("**演示 OpenAI Agents SDK 会话能力**")
    
    # Initialize agents
    main_agent, support_agent, sales_agent = initialize_agents()
    
    # Sidebar for session configuration
    with st.sidebar:
        st.header("⚙️ 会话配置")
        
        demo_type = st.selectbox(
            "Select Demo Type",
            ["Basic Sessions", "Memory Operations", "Multi Sessions"]
        )
        
        if demo_type == "Basic Sessions":
            session_type = st.radio(
                "会话类型",
                ["In-Memory", "Persistent"]
            )
        
        st.divider()
        
        # Session controls
        st.subheader("会话控制")
        
        if st.button("🗑️ 清除所有会话"):
            with st.spinner("正在清除会话..."):
                for session_id in list(st.session_state.session_manager.sessions.keys()):
                    asyncio.run(st.session_state.session_manager.clear_session(session_id))
                st.success("所有会话已清除！")
                st.rerun()
    
    # Main content area
    if demo_type == "Basic Sessions":
        render_basic_sessions(main_agent)
    elif demo_type == "Memory Operations":
        render_memory_operations(main_agent)
    elif demo_type == "Multi Sessions":
        render_multi_sessions(support_agent, sales_agent)

def render_basic_sessions(agent):
    """Render the basic sessions demo"""
    st.header("📝 基础会话演示")
    st.markdown("演示基本的会话内存与自动对话历史记录。")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💾 内存会话")
        st.caption("临时会话存储（应用重启时丢失）")
        
        session_id = "in_memory_demo"
        
        with st.form("in_memory_form"):
            user_input = st.text_input("您的消息:", key="in_memory_input")
            submitted = st.form_submit_button("Send Message")
            
            if submitted and user_input:
                with st.spinner("Processing..."):
                    session = st.session_state.session_manager.get_session(session_id)
                    result = asyncio.run(Runner.run(agent, user_input, session=session))
                    
                    st.success("消息已发送！")
                    st.write(f"**助手:** {result.final_output}")
        
        # Show conversation history
        if st.button("📋 显示对话", key="show_in_memory"):
            items = asyncio.run(st.session_state.session_manager.get_session_items(session_id))
            if items:
                st.write("**对话历史:**")
                for i, item in enumerate(items, 1):
                    role_emoji = "👤" if item['role'] == 'user' else "🤖"
                    st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {item['content']}")
            else:
                st.info("暂无对话历史。")
    
    with col2:
        st.subheader("💽 持久会话")
        st.caption("基于文件的存储（应用程序重启后仍保留）")
        
        session_id = "persistent_demo"
        
        with st.form("persistent_form"):
            user_input = st.text_input("您的消息:", key="persistent_input")
            submitted = st.form_submit_button("Send Message")
            
            if submitted and user_input:
                with st.spinner("Processing..."):
                    session = st.session_state.session_manager.get_session(session_id, "persistent_demo.db")
                    result = asyncio.run(Runner.run(agent, user_input, session=session))
                    
                    st.success("消息已发送！")
                    st.write(f"**助手:** {result.final_output}")
        
        # Show conversation history
        if st.button("📋 显示对话", key="show_persistent"):
            items = asyncio.run(st.session_state.session_manager.get_session_items(session_id))
            if items:
                st.write("**对话历史:**")
                for i, item in enumerate(items, 1):
                    role_emoji = "👤" if item['role'] == 'user' else "🤖"
                    st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {item['content']}")
            else:
                st.info("暂无对话历史。")

def render_memory_operations(agent):
    """Render the memory operations demo"""
    st.header("🧠 内存操作演示")
    st.markdown("演示高级会话内存操作，包括项目操作和修正。")
    
    session_id = "memory_operations_demo"
    
    # Main conversation area
    st.subheader("💬 会话")
    with st.form("memory_conversation"):
        user_input = st.text_input("您的消息:")
        submitted = st.form_submit_button("Send Message")
        
        if submitted and user_input:
            with st.spinner("Processing..."):
                session = st.session_state.session_manager.get_session(session_id)
                result = asyncio.run(Runner.run(agent, user_input, session=session))
                
                st.success("消息已发送！")
                st.write(f"**助手:** {result.final_output}")
    
    # Memory operations
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 内存检查")
        
        if st.button("🔍 获取所有项目"):
            items = asyncio.run(st.session_state.session_manager.get_session_items(session_id))
            if items:
                st.write(f"**总计项目:** {len(items)}")
                for i, item in enumerate(items, 1):
                    role_emoji = "👤" if item['role'] == 'user' else "🤖"
                    content_preview = item['content'][:100] + "..." if len(item['content']) > 100 else item['content']
                    st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {content_preview}")
            else:
                st.info("会话中暂无项目。")
        
        # Get limited items
        limit = st.number_input("获取最后N个项目：", min_value=1, max_value=20, value=3)
        if st.button("📋 获取最近项目"):
            items = asyncio.run(st.session_state.session_manager.get_session_items(session_id, limit=limit))
            if items:
                st.write(f"**最后 {len(items)} 项:**")
                for i, item in enumerate(items, 1):
                    role_emoji = "👤" if item['role'] == 'user' else "🤖"
                    st.write(f"{i}. {role_emoji} **{item['role'].title()}:** {item['content']}")
            else:
                st.info("无项目可显示。")
    
    with col2:
        st.subheader("✏️ 内存操作")
        
        # Add custom items
        st.write("**添加自定义项目:**")
        with st.form("add_items_form"):
            user_content = st.text_area("要添加的用户消息：")
            assistant_content = st.text_area("助手回复添加:")
            add_submitted = st.form_submit_button("➕ Add Items")
            
            if add_submitted and user_content and assistant_content:
                custom_items = [
                    {"role": "user", "content": user_content},
                    {"role": "assistant", "content": assistant_content}
                ]
                asyncio.run(st.session_state.session_manager.add_custom_items(session_id, custom_items))
                st.success("已添加自定义项目！")
        
        # Pop last item (correction)
        if st.button("↶ 撤销上次响应"):
            popped_item = asyncio.run(st.session_state.session_manager.pop_last_item(session_id))
            if popped_item:
                st.success(f"Removed: {popped_item['role']} - {popped_item['content'][:50]}...")
            else:
                st.warning("无项目可删除。")
        
        # Clear session
        if st.button("🗑️ 清除会话"):
            asyncio.run(st.session_state.session_manager.clear_session(session_id))
            st.success("会话已清除！")

def render_multi_sessions(support_agent, sales_agent):
    """Render the multi-sessions demo"""
    st.header("👥 多会话演示")
    st.markdown("演示管理多个对话和不同智能体上下文。")
    
    tab1, tab2, tab3 = st.tabs(["👤 多用户", "🏢 基于上下文", "🔄 智能体交接"])
    
    with tab1:
        st.subheader("不同用户，独立会话")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**👩 Alice 的会话**")
            alice_session_id = "user_alice"
            
            with st.form("alice_form"):
                alice_input = st.text_input("爱丽丝的消息：", key="alice_input")
                alice_submitted = st.form_submit_button("Send as Alice")
                
                if alice_submitted and alice_input:
                    with st.spinner("正在处理 Alice 的消息..."):
                        session = st.session_state.session_manager.get_session(alice_session_id, "multi_user.db")
                        result = asyncio.run(Runner.run(support_agent, alice_input, session=session))
                        st.write(f"**支持:** {result.final_output}")
            
            if st.button("📋 爱丽丝的历史记录", key="alice_history"):
                items = asyncio.run(st.session_state.session_manager.get_session_items(alice_session_id))
                for item in items:
                    role_emoji = "👩" if item['role'] == 'user' else "🛠️"
                    st.write(f"{role_emoji} **{item['role'].title()}:** {item['content']}")
        
        with col2:
            st.write("**👨 Bob 的会话**")
            bob_session_id = "user_bob"
            
            with st.form("bob_form"):
                bob_input = st.text_input("鲍勃的消息：", key="bob_input")
                bob_submitted = st.form_submit_button("Send as Bob")
                
                if bob_submitted and bob_input:
                    with st.spinner("正在处理 Bob 的消息..."):
                        session = st.session_state.session_manager.get_session(bob_session_id, "multi_user.db")
                        result = asyncio.run(Runner.run(support_agent, bob_input, session=session))
                        st.write(f"**支持:** {result.final_output}")
            
            if st.button("📋 鲍勃的历史记录", key="bob_history"):
                items = asyncio.run(st.session_state.session_manager.get_session_items(bob_session_id))
                for item in items:
                    role_emoji = "👨" if item['role'] == 'user' else "🛠️"
                    st.write(f"{role_emoji} **{item['role'].title()}:** {item['content']}")
    
    with tab2:
        st.subheader("不同上下文，不同会话")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🛠️ 支持上下文**")
            support_session_id = "support_context"
            
            with st.form("support_context_form"):
                support_input = st.text_input("支持问题:", key="support_context_input")
                support_submitted = st.form_submit_button("Ask Support")
                
                if support_submitted and support_input:
                    with st.spinner("正在处理支持问题..."):
                        session = st.session_state.session_manager.get_session(support_session_id, "contexts.db")
                        result = asyncio.run(Runner.run(support_agent, support_input, session=session))
                        st.write(f"**支持:** {result.final_output}")
        
        with col2:
            st.write("**💰 销售上下文**")
            sales_session_id = "sales_context"
            
            with st.form("sales_context_form"):
                sales_input = st.text_input("销售查询：", key="sales_context_input")
                sales_submitted = st.form_submit_button("Ask Sales")
                
                if sales_submitted and sales_input:
                    with st.spinner("正在处理销售咨询..."):
                        session = st.session_state.session_manager.get_session(sales_session_id, "contexts.db")
                        result = asyncio.run(Runner.run(sales_agent, sales_input, session=session))
                        st.write(f"**销售:** {result.final_output}")
    
    with tab3:
        st.subheader("跨不同智能体共享会话")
        st.caption("客户交接场景 - 相同对话，不同客服")
        
        shared_session_id = "customer_handoff"
        
        # Agent selector
        selected_agent = st.radio(
            "Select Agent:",
            ["Sales Agent", "Support Agent"],
            horizontal=True
        )
        
        agent = sales_agent if selected_agent == "Sales Agent" else support_agent
        
        with st.form("handoff_form"):
            handoff_input = st.text_input("客户消息：")
            handoff_submitted = st.form_submit_button(f"Send to {selected_agent}")
            
            if handoff_submitted and handoff_input:
                with st.spinner(f"正在使用 {selected_agent} 处理..."):
                    session = st.session_state.session_manager.get_session(shared_session_id, "shared.db")
                    result = asyncio.run(Runner.run(agent, handoff_input, session=session))
                    st.write(f"**{selected_agent}:** {result.final_output}")
        
        # Show shared conversation history
        if st.button("📋 显示共享对话"):
            items = asyncio.run(st.session_state.session_manager.get_session_items(shared_session_id))
            if items:
                st.write("**共享对话历史:**")
                for i, item in enumerate(items, 1):
                    if item['role'] == 'user':
                        st.write(f"{i}。 👤 **客户：** {item['content']}")
                    else:
                        # Try to determine which agent responded based on content
                        agent_emoji = "💰" if "sales" in item['content'].lower() or "price" in item['content'].lower() else "🛠️"
                        st.write(f"{i}。 {agent_emoji} **智能体：** {item['content']}")
            else:
                st.info("暂无对话历史。")

# Footer
def render_footer():
    st.divider()
    st.markdown("""
    ### 🎯 会话功能演示
    
    1. **基础会话**：内存存储 vs 持久化存储
    2. **内存操作**：get_items(), add_items(), pop_item(), clear_session()
    3. **多会话**：多用户、多上下文和智能体交接
    
    **主要优势：**
    - 自动对话历史管理
    - 灵活的会话组织策略
    - 内存操作用于修正和自定义流程
    - 多智能体对话支持
    """)

if __name__ == "__main__":
    main()
    render_footer()
