import streamlit as st
import asyncio
from agent import business_intelligence_team, analyze_business_intelligence

# Page configuration
st.set_page_config(
    page_title="顺序智能体演示",
    page_icon=":arrow_right:",
    layout="wide"
)

# Title and description
st.title("🚀 商业实施计划生成智能体")
st.markdown("""
这个 **商业实施计划生成智能体** 通过全面的 4 步流程分析商业机会：

1. **🔍 市场分析** - 使用网络搜索研究市场、竞争对手和趋势
2. **📊 SWOT 分析** - 识别优势、劣势、机会和威胁  
3. **🎯 战略制定** - 制定战略目标和行动计划
4. **📋 实施规划** - 生成详细的商业实施路线图

**结果**：一份完整的商业实施计划，可直接执行。
""")

# This is a placeholder user_id for demo purposes.
# In a real app, you might use authentication or session state to set this.
user_id = "demo_user"

# Sample business topics
sample_topics = [
    "Electric vehicle charging stations in urban areas",
    "AI-powered healthcare diagnostics",
    "Sustainable food delivery services",
    "Remote work collaboration tools",
    "Renewable energy storage solutions"
]

# Main content
st.header("生成您的商业实施计划")

# Topic input
business_topic = st.text_area(
    "输入要分析的商业机会：",
    value=sample_topics[0],
    height=100,
    placeholder="描述一个您想要分析的商业机会、行业或市场，以便制定实施计划..."
)

# Sample topics
st.subheader("或从示例商业机会中选择：")
cols = st.columns(len(sample_topics))
for i, topic in enumerate(sample_topics):
    if cols[i].button(topic, key=f"topic_{i}"):
        business_topic = topic
        st.rerun()

# Analysis button
if st.button("🚀 生成商业实施计划", type="primary"):
    if business_topic.strip():
        st.info("🚀 正在进行商业分析... 这将研究市场，执行SWOT分析，制定策略，并创建实施计划。")
        
        # Display the workflow
        st.subheader("商业分析工作流")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("**1. 市场分析**")
            st.markdown("🔍 网络搜索 + 竞品研究")
        
        with col2:
            st.markdown("**2. SWOT 分析**")
            st.markdown("📊 优势、劣势、机会、威胁")
        
        with col3:
            st.markdown("**3. 策略制定**")
            st.markdown("🎯 战略目标和行动计划")
        
        with col4:
            st.markdown("**4. 实施规划**")
            st.markdown("📋 详细路线图和执行计划")
        
        # Run the actual analysis
        with st.spinner("正在生成全面的商业实施计划..."):
            try:
                result = asyncio.run(analyze_business_intelligence(user_id, business_topic))
                
                st.success("✅ 业务实施计划已生成！")
                st.subheader("您的商业实施计划")
                st.markdown(result)
                
            except Exception as e:
                st.error(f"❌ 分析期间发生错误：{str(e)}")
                st.info("确保您已在 .env 文件中设置 GOOGLE_API_KEY")
        
    else:
        st.error("请输入要分析的商业机会")

# How it works (in sidebar)
with st.sidebar:
    st.header("工作原理")
    st.markdown("""
    **商业实施计划生成智能体**使用复杂的顺序工作流来创建全面的商业计划：

    1. **🔍 市场分析智能体**：使用网络搜索研究当前市场状况、竞争对手和趋势
    2. **📊 SWOT 分析智能体**：分析市场研究以识别战略见解  
    3. **🎯 战略发展智能体**：基于 SWOT 分析创建战略目标和行动计划
    4. **📋 实施规划智能体**：制定详细的执行路线图和资源需求

    **关键创新**：市场分析智能体可以访问一个专门的搜索智能体（作为 AgentTool 封装），能够进行实时网络搜索以获取当前市场情报。

    每个智能体都基于前一个智能体的输出进行构建，从而创建一个全面的商业实施计划，随时可以执行。
    """)
