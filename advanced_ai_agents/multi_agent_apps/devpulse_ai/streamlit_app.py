import streamlit as st
import os
from typing import List, Dict, Any

# Import pipeline components from main.py and agents
from main import collect_signals, DEFAULT_SIGNAL_LIMIT
from agents import (
    SignalCollectorAgent,
    RelevanceAgent,
    RiskAgent,
    SynthesisAgent
)

# Page Config
st.set_page_config(
    page_title="DevPulseAI – 信号智能演示",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS for glassmorphism and premium feel
st.markdown("""
<style>
    .main {
        background: #0f172a;
        color: #f1f5f9;
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    }
    .signal-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: transform 0.2s ease;
    }
    .signal-card:hover {
        transform: translateY(-5px);
        border-color: #3b82f6;
    }
    .badge {
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    .risk-low { background: #059669; color: white; }
    .risk-medium { background: #d97706; color: white; }
    .risk-high { background: #dc2626; color: white; }
    .risk-critical { background: #7f1d1d; color: white; }
    
    .relevance-score {
        font-size: 1.5rem;
        font-weight: 700;
        color: #3b82f6;
    }
</style>
""", unsafe_allow_html=True)

# Title and Description
st.title("🧠 DevPulseAI – 信号智能演示")
st.markdown("""
此演示展示了**多智能体系统**，该系统从各种开发者来源聚合技术信号，
对其进行相关性评分，识别潜在风险，并综合生成最终的情报摘要。
""")

# Sidebar Configuration
st.sidebar.header("⚙️ 流水线配置")

# API Key
api_key = st.sidebar.text_input("Gemini API 密钥（可选）", type="password", help="提供 Google Gemini API 密钥。如未提供，智能体将使用备用启发式逻辑。")
if api_key:
    # Agno's GoogleGemini looks for GOOGLE_API_KEY
    os.environ["GOOGLE_API_KEY"] = api_key

# Source Selection
sources = st.sidebar.multiselect(
    "信号源",
    ["GitHub", "ArXiv", "HackerNews", "Medium", "HuggingFace"],
    default=["GitHub", "ArXiv", "HackerNews", "Medium", "HuggingFace"]
)

# Signal Count Slider
signal_count = st.sidebar.slider(
    "每个来源的信号数",
    min_value=4,
    max_value=32,
    value=DEFAULT_SIGNAL_LIMIT,
    step=4
)

run_button = st.sidebar.button("🚀 运行智能管道", use_container_width=True)

# Main Area Logic
if run_button:
    if not sources:
        st.warning("请至少选择一个信号源。")
    else:
        # Initialize Agents
        collector = SignalCollectorAgent()
        relevance = RelevanceAgent()
        risk = RiskAgent()
        synthesis = SynthesisAgent()
        
        # Step 1: Collection
        with st.status("📡 正在收集和标准化信号...", expanded=True) as status:
            st.write("正在从源获取原始数据...")
            
            # Map selected sources to fetch calls (simplified reuse)
            # We use the collect_signals logic but filter by selected sources
            raw_signals = []
            from adapters.github import fetch_github_trending
            from adapters.arxiv import fetch_arxiv_papers
            from adapters.hackernews import fetch_hackernews_stories
            from adapters.medium import fetch_medium_blogs
            from adapters.huggingface import fetch_huggingface_models
            
            if "GitHub" in sources:
                st.write("正在获取 GitHub 热门项目...")
                raw_signals.extend(fetch_github_trending(limit=signal_count))
            if "ArXiv" in sources:
                st.write("正在获取 ArXiv 论文...")
                raw_signals.extend(fetch_arxiv_papers(limit=signal_count))
            if "HackerNews" in sources:
                st.write("正在获取 HackerNews 文章...")
                raw_signals.extend(fetch_hackernews_stories(limit=signal_count))
            if "Medium" in sources:
                st.write("正在获取 Medium 博客...")
                raw_signals.extend(fetch_medium_blogs(limit=min(signal_count, 3)))
            if "HuggingFace" in sources:
                st.write("正在获取 HuggingFace 模型...")
                raw_signals.extend(fetch_huggingface_models(limit=signal_count))
            
            st.write(f"正在标准化 {len(raw_signals)} 原始信号...")
            normalized = collector.collect(raw_signals)
            status.update(label=f"✅ {len(normalized)} unique signals collected", state="complete")
        
        # Step 2: Analysis
        col1, col2 = st.columns(2)
        
        with col1:
            with st.status("📊 评分相关性...") as status:
                scored = relevance.score_batch(normalized)
                status.update(label="✅ Relevance scoring complete", state="complete")
        
        with col2:
            with st.status("⚠️ 正在评估安全风险...") as status:
                assessed = risk.assess_batch(scored)
                status.update(label="✅ Risk assessment complete", state="complete")
        
        # Step 3: Synthesis
        with st.status("📋 正在生成智能摘要...") as status:
            digest = synthesis.synthesize(assessed)
            status.update(label="✅ Final synthesis complete", state="complete")
            
        # Display Results
        st.divider()
        st.header("📄 智能摘要")
        
        # Executive Summary
        st.info(f"**执行摘要:** {digest['executive_summary']}")
        
        # Recommendations
        st.subheader("💡 建议")
        for rec in digest['recommendations']:
            st.write(f"• {rec}")
            
        st.divider()
        st.subheader("🎯 优先信号")
        
        # Display signals in expandable sections
        for signal in assessed:
            rel = signal.get("relevance", {})
            risk_info = signal.get("risk", {})
            risk_level = risk_info.get("risk_level", "UNKNOWN")
            
            with st.expander(f"[{signal['source'].upper()}] {signal['title']}"):
                col_a, col_b = st.columns([3, 1])
                
                with col_a:
                    st.write(f"**描述:** {signal['description']}")
                    st.write(f"**网址:** [{signal['url']}]({signal['url']})")
                    if risk_info.get("concerns"):
                        st.markdown("**安全问题:**")
                        for concern in risk_info["concerns"]:
                            st.write(f"- {concern}")
                
                with col_b:
                    st.markdown("<div style='text-align: center'>", unsafe_allow_html=True)
                    st.markdown(f"<div class='relevance-score'>{rel.get('score', 0)}</div>", unsafe_allow_html=True)
                    st.markdown("<small>RELEVANCE</small>", unsafe_allow_html=True)
                    
                    risk_class = f"risk-{risk_level.lower()}"
                    st.markdown(f"<div class='badge {risk_class}' style='margin-top:10px'>{risk_level} RISK</div>", unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    if rel.get("reasoning"):
                        st.caption(f"原因：{rel['reasoning']}")

else:
    # Landing state
    st.image("https://raw.githubusercontent.com/Shubhamsaboo/awesome-llm-apps/main/advanced_ai_agents/multi_agent_apps/devpulse_ai/assets/logo.png", width=200) # Placeholder for logo logic
    st.info("👈 使用侧边栏配置管道并点击'运行'以开始。")
    
    # Educational Section
    with st.expander("🛠️ 工作原理", expanded=True):
        st.markdown("""
        1. **收集智能体**: 从 GitHub、ArXiv、HN、Medium 和 HuggingFace 收集数据。
        2. **相关性智能体**: LLM 分析为每个信号评分以评估对开发人员的影响。
        3. **风险智能体**: 扫描破坏性变更、漏洞或弃用。
        4. **合成智能体**: 将所有发现整合成可操作的报告。
        """)
