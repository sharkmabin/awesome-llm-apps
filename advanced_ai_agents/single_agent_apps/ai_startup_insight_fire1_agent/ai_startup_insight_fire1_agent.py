from firecrawl import FirecrawlApp
import streamlit as st
import os
import json
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.openai import OpenAIChat

st.set_page_config(
    page_title="启动信息提取",
    page_icon="🔍",
    layout="wide"
)

st.title("AI初创企业洞察与Firecrawl的FIRE-1智能体")

# Sidebar for API key
with st.sidebar:
    st.header("API 配置")
    firecrawl_api_key = st.text_input("Firecrawl API 密钥", type="password")
    openai_api_key = st.text_input("OpenAI API 密钥", type="password")
    st.caption("您的 API 密钥被安全存储且不会共享。")
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("此工具使用 Firecrawl 的 FIRE-1 智能体从网站提取公司信息，并提供人工智能驱动的商业分析。")
    
    st.markdown("### 工作原理")
    st.markdown("1. 🔍 **FIRE - 1 Agent** 从网站提取结构化数据")
    st.markdown("2. 🧠 **Agno Agent** 分析数据以获取商业洞察")
    st.markdown("3. 📊 **结果** 以组织格式呈现")
    

# Main content
# Add information about Firecrawl's capabilities
st.markdown("## 🔥 Firecrawl FIRE 1 智能体能力")

col1, col2 = st.columns(2)

with col1:
    st.info("**高级网络提取**\n\nFirecrawl 的 FIRE 1 智能体结合提取端点可以智能导航网站以提取结构化数据，即使是从复杂布局和动态内容中提取。")
    
    st.success("**交互式导航**\n\n智能体可以与按钮、链接、输入字段和其他动态元素交互以访问隐藏信息。")

with col2:
    st.warning("**多页处理**\n\nFIRE 可以处理分页和多步骤流程，从而能够跨整个网站收集全面的数据。")
    
    st.error("**智能数据结构化**\n\n智能体会根据您指定的模式自动结构化提取的信息，使其立即可用。")

st.markdown("---")

st.markdown("### 🌐 输入网站地址")
st.markdown("提供一个或多个公司网站 URL（每行一个）以提取信息。")

website_urls = st.text_area("网站 URL（每行一个）", placeholder="https://example.com\nhttps://another-company.com")

# Define a JSON schema directly without Pydantic
extraction_schema = {
    "type": "object",
    "properties": {
        "company_name": {
            "type": "string",
            "description": "The official name of the company or startup"
        },
        "company_description": {
            "type": "string",
            "description": "A description of what the company does and its value proposition"
        },
        "company_mission": {
            "type": "string",
            "description": "The company's mission statement or purpose"
        },
        "product_features": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "Key features or capabilities of the company's products/services"
        },
        "contact_phone": {
            "type": "string",
            "description": "Company's contact phone number if available"
        }
    },
    "required": ["company_name", "company_description", "product_features"]
}



# Custom CSS for better UI
st.markdown("""
<style>
.stButton button {
    background-color: #FF4B4B;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    border: none;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}
.stButton button:hover {
    background-color: #FF2B2B;
    box-shadow: 0 6px 8px rgba(0, 0, 0, 0.15);
    transform: translateY(-2px);
}
.css-1r6slb0 {
    border-radius: 10px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
</style>
""", unsafe_allow_html=True)

# Start extraction when button is clicked
if st.button("🚀 开始分析", type="primary"):
    if not website_urls.strip():
        st.error("请至少输入一个网站 URL")
    else:
        try:
            with st.spinner("正在从网站提取信息..."):
                # Initialize the FirecrawlApp with the API key
                app = FirecrawlApp(api_key=firecrawl_api_key)
                
                # Parse the input URLs more robustly
                # Split by newline, strip whitespace from each line, and filter out empty lines
                urls = [url.strip() for url in website_urls.split('\n') if url.strip()]
                
                # Debug: Show the parsed URLs
                st.info(f"正在尝试处理这些URL: {urls}")
                
                if not urls:
                    st.error("解析后未找到有效的 URL。请检查您的输入。")
                elif not openai_api_key:
                    st.warning("请在侧边栏提供 OpenAI API 密钥以获得 AI 分析。")
                else:
                    # Create tabs for each URL
                    tabs = st.tabs([f"Website {i+1}: {url}" for i, url in enumerate(urls)])
                    
                    # Initialize the Agno agent once (outside the loop)
                    if openai_api_key:
                        agno_agent = Agent(
                            model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
                            instructions="""You are an expert business analyst who provides concise, insightful summaries of companies.
                            You will be given structured data about a company including its name, description, mission, and product features.
                            Your task is to analyze this information and provide a brief, compelling summary that highlights:
                            1. What makes this company unique or innovative
                            2. The core value proposition for customers
                            3. The potential market impact or growth opportunities
                            
                            Keep your response under 150 words, be specific, and focus on actionable insights.
                            """,
                            markdown=True
                        )
                    
                    # Process each URL one at a time
                    for i, (url, tab) in enumerate(zip(urls, tabs)):
                        with tab:
                            st.markdown(f"### 🔍 正在分析: {url}")
                            st.markdown("<hr style='border: 2px solid #FF4B4B; border-radius: 5px;'>", unsafe_allow_html=True)
                            
                            with st.spinner(f"FIRE 智能体正在从 {url} 提取信息..."):
                                try:
                                    # Extract data for this single URL
                                    data = app.extract(
                                        [url],  # Pass as a list with a single URL
                                        params={
                                            'prompt': '''
Analyze this company website thoroughly and extract comprehensive information.

1. Company Information:
   - Identify the official company name
     Explain: This is the legal name the company operates under.
   - Extract a detailed yet concise description of what the company does
   - Find the company's mission statement or purpose
     Explain: What problem is the company trying to solve? How do they aim to make a difference?

2. Product/Service Information:
   - Identify 3-5 specific product features or service offerings
     Explain: What are the key things their product or service can do? Describe as if explaining to a non-expert.
   - Focus on concrete capabilities rather than marketing claims
     Explain: What does the product actually do, in simple terms, rather than how it's advertised?
   - Be specific about what the product/service actually does
     Explain: Give examples of how a customer might use this product or service in their daily life.

3. Contact Information:
   - Find direct contact methods (phone numbers)
     Explain: How can a potential customer reach out to speak with someone at the company?
   - Only extract contact information that is explicitly provided
     Explain: We're looking for official contact details, not inferring or guessing.

Important guidelines:
- Be thorough but concise in your descriptions
- Extract factual information, not marketing language
- If information is not available, do not make assumptions
- For each piece of information, provide a brief, simple explanation of what it means and why it's important
- Include a layman's explanation of what the company does, as if explaining to someone with no prior knowledge of the industry or technology involved
''',
                                            'schema': extraction_schema,
                                            'agent': {"model": "FIRE-1"}
                                        }
                                    )
                                    
                                    # Check if extraction was successful
                                    if data and data.get('data'):
                                        # Display extracted data
                                        st.subheader("📊 提取的信息")
                                        company_data = data.get('data')
                                        
                                        # Display company name prominently
                                        if 'company_name' in company_data:
                                            st.markdown(f"{company_data['company_name']}")
                                            
                                        
                                        # Display other extracted fields
                                        for key, value in company_data.items():
                                            if key == 'company_name':
                                                continue  # Already displayed above
                                                
                                            display_key = key.replace('_', ' ').capitalize()
                                            
                                            if value:  # Only display if there's a value
                                                if isinstance(value, list):
                                                    st.markdown(f"**{display_key}:**")
                                                    for item in value:
                                                        st.markdown(f"- {item}")
                                                elif isinstance(value, str):
                                                    st.markdown(f"**{display_key}:** {value}")
                                                elif isinstance(value, bool):
                                                    st.markdown(f"**{display_key}:** {str(value)}")
                                                else:
                                                    st.write(f"**{display_key}:**", value)
                                        
                                        # Process with Agno agent
                                        if openai_api_key:
                                            with st.spinner("正在生成 AI 分析..."):
                                                # Run the agent with the extracted data
                                                agent_response: RunOutput = agno_agent.run(f"Analyze this company data and provide insights: {json.dumps(company_data)}")
                                                
                                                # Display the agent's analysis in a highlighted box
                                                st.subheader("🧠 AI 商业分析")
                                                st.markdown(agent_response.content)
                                        
                                        # Show raw data in expander
                                        with st.expander("🔍 查看原始 API 响应"):
                                            st.json(data)
                                            
                                        # Add processing details
                                        with st.expander("ℹ️ 处理详情"):
                                            st.markdown("**FIRE 智能体操作:**")
                                            st.markdown("- 🔍 扫描网站内容和结构")
                                            st.markdown("- 🖱️ 与必要的页面元素交互")
                                            st.markdown("- 📊 按照模式提取并结构化数据")
                                            st.markdown("- 🧠 应用 AI 推理以识别相关信息")
                                            
                                            if 'status' in data:
                                                st.markdown(f"**状态:** {data['status']}")
                                            if 'expiresAt' in data:
                                                st.markdown(f"**数据过期时间:** {data['expiresAt']}")
                                    else:
                                        st.error(f"未从 {url} 提取数据。网站可能无法访问，或内容结构与预期格式不匹配")
                                        
                                except Exception as e:
                                    st.error(f"处理 {url} 时出错：{str(e)}")
        except Exception as e:
            st.error(f"提取时出错: {str(e)}")

