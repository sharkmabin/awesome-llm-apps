import os
from typing import Literal

from agency_swarm import Agent, Agency, BaseTool, ModelSettings
from pydantic import Field
import streamlit as st

class AnalyzeProjectRequirements(BaseTool):
    """Analyze project requirements and feasibility."""

    project_name: str = Field(..., description="Name of the project")
    project_description: str = Field(..., description="Project description and goals")
    project_type: Literal["Web Application", "Mobile App", "API Development", 
                         "Data Analytics", "AI/ML Solution", "Other"] = Field(..., 
                         description="Type of project")
    budget_range: Literal["$10k-$25k", "$25k-$50k", "$50k-$100k", "$100k+"] = Field(..., 
                         description="Budget range for the project")

    class ToolConfig:
        name = "analyze_project"
        description = "Analyzes project requirements and feasibility"
        one_call_at_a_time = True

    def run(self) -> str:
        """Analyzes project and stores results in shared state"""
        if self.context.get("project_analysis", None) is not None:
            raise ValueError("项目分析已存在。请继续进行技术规范。")
        
        analysis = {
            "name": self.project_name,
            "type": self.project_type,
            "complexity": "high",
            "timeline": "6 months",
            "budget_feasibility": "within range",
            "requirements": ["Scalable architecture", "Security", "API integration"]
        }
        
        self.context.set("project_analysis", analysis)
        return "Project analysis completed. Please proceed with technical specification."

class CreateTechnicalSpecification(BaseTool):
    """Create a technical specification based on project analysis."""

    architecture_type: Literal["monolithic", "microservices", "serverless", "hybrid"] = Field(
        ..., 
        description="Proposed architecture type"
    )
    core_technologies: str = Field(
        ..., 
        description="Comma-separated list of main technologies and frameworks"
    )
    scalability_requirements: Literal["high", "medium", "low"] = Field(
        ..., 
        description="Scalability needs"
    )

    class ToolConfig:
        name = "create_technical_spec"
        description = "Creates technical specifications based on project analysis"
        one_call_at_a_time = True

    def run(self) -> str:
        """Creates technical specification based on analysis"""
        project_analysis = self.context.get("project_analysis", None)
        if project_analysis is None:
            raise ValueError("请先使用 AnalyzeProjectRequirements 工具分析项目需求")
        
        spec = {
            "project_name": project_analysis["name"],
            "architecture": self.architecture_type,
            "technologies": self.core_technologies.split(","),
            "scalability": self.scalability_requirements
        }
        
        self.context.set("technical_specification", spec)
        return f"Technical specification created for {project_analysis['name']}."

def init_session_state() -> None:
    """Initialize session state variables"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'api_key' not in st.session_state:
        st.session_state.api_key = None

def main() -> None:
    st.set_page_config(page_title="AI服务代理机构", layout="wide")
    init_session_state()
    
    st.title("🚀 AI服务代理机构")
    
    # API Configuration
    with st.sidebar:
        st.header("🔑 API 配置")
        openai_api_key = st.text_input(
            "OpenAI API 密钥",
            type="password",
            help="输入您的 OpenAI API 密钥以继续"
        )

        if openai_api_key:
            st.session_state.api_key = openai_api_key
            st.success("API 密钥已接受！")
        else:
            st.warning("⚠️ 请输入您的 OpenAI API 密钥以继续")
            st.markdown("[在此获取您的 API 密钥](https://platform.openai.com/api-keys)")
            return
        
    # Agency Swarm v1 uses standard OPENAI_API_KEY resolution.
    os.environ["OPENAI_API_KEY"] = st.session_state.api_key
    
    # Project Input Form
    with st.form("project_form"):
        st.subheader("项目详情")
        
        project_name = st.text_input("项目名称")
        project_description = st.text_area(
            "项目描述",
            help="描述项目、目标和任何特定要求"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            project_type = st.selectbox(
                "项目类型",
                ["Web Application", "Mobile App", "API Development", 
                 "Data Analytics", "AI/ML Solution", "Other"]
            )
            timeline = st.selectbox(
                "预期时间线",
                ["1-2 months", "3-4 months", "5-6 months", "6+ months"]
            )
        
        with col2:
            budget_range = st.selectbox(
                "预算范围",
                ["$10k-$25k", "$25k-$50k", "$50k-$100k", "$100k+"]
            )
            priority = st.selectbox(
                "项目优先级",
                ["High", "Medium", "Low"]
            )
        
        tech_requirements = st.text_area(
            "技术要求（可选）",
            help="是否有特定的技术要求或偏好"
        )
        
        special_considerations = st.text_area(
            "特殊考虑事项（可选）",
            help="是否有额外的信息或特殊要求"
        )
        
        submitted = st.form_submit_button("Analyze Project")
        
        if submitted and project_name and project_description:
            try:
                # Create agents
                ceo = Agent(
                    name="Project Director",
                    description="You are a CEO of multiple companies in the past and have a lot of experience in evaluating projects and making strategic decisions.",
                    instructions="""
                    You are an experienced CEO who evaluates projects. Follow these steps strictly:

                    1. FIRST, use the AnalyzeProjectRequirements tool with:
                       - project_name: The name from the project details
                       - project_description: The full project description
                       - project_type: The type of project (Web Application, Mobile App, etc)
                       - budget_range: The specified budget range

                    2. WAIT for the analysis to complete before proceeding.
                    
                    3. Review the analysis results and provide strategic recommendations.
                    """,
                    tools=[AnalyzeProjectRequirements],
                    model_settings=ModelSettings(temperature=0.7, max_tokens=25000),
                )

                cto = Agent(
                    name="Technical Architect",
                    description="Senior technical architect with deep expertise in system design.",
                    instructions="""
                    You are a technical architect. Follow these steps strictly:

                    1. WAIT for the project analysis to be completed by the CEO.
                    
                    2. Use the CreateTechnicalSpecification tool with:
                       - architecture_type: Choose from monolithic/microservices/serverless/hybrid
                       - core_technologies: List main technologies as comma-separated values
                       - scalability_requirements: Choose high/medium/low based on project needs

                    3. Review the technical specification and provide additional recommendations.
                    """,
                    tools=[CreateTechnicalSpecification],
                    model_settings=ModelSettings(temperature=0.5, max_tokens=25000),
                )

                product_manager = Agent(
                    name="Product Manager",
                    description="Experienced product manager focused on delivery excellence.",
                    instructions="""
                    - Manage project scope and timeline giving the roadmap of the project
                    - Define product requirements and you should give potential products and features that can be built for the startup
                    """,
                    model_settings=ModelSettings(temperature=0.4, max_tokens=25000),
                )

                developer = Agent(
                    name="Lead Developer",
                    description="Senior developer with full-stack expertise.",
                    instructions="""
                    - Plan technical implementation
                    - Provide effort estimates
                    - Review technical feasibility
                    """,
                    model_settings=ModelSettings(temperature=0.3, max_tokens=25000),
                )

                client_manager = Agent(
                    name="Client Success Manager",
                    description="Experienced client manager focused on project delivery.",
                    instructions="""
                    - Ensure client satisfaction
                    - Manage expectations
                    - Handle feedback
                    """,
                    model_settings=ModelSettings(temperature=0.6, max_tokens=25000),
                )

                # Create agency
                agency = Agency(
                    ceo,
                    cto,
                    product_manager,
                    developer,
                    client_manager,
                    communication_flows=[
                        (ceo, cto),
                        (ceo, product_manager),
                        (ceo, developer),
                        (ceo, client_manager),
                        (cto, developer),
                        (product_manager, developer),
                        (product_manager, client_manager),
                    ],
                )
                
                # Prepare project info
                project_info = {
                    "name": project_name,
                    "description": project_description,
                    "type": project_type,
                    "timeline": timeline,
                    "budget": budget_range,
                    "priority": priority,
                    "technical_requirements": tech_requirements,
                    "special_considerations": special_considerations
                }

                st.session_state.messages.append({"role": "user", "content": str(project_info)})
                # Create tabs and run analysis
                with st.spinner("AI服务代理机构正在分析您的项目..."):
                    try:
                        # Get analysis from each agent using get_response_sync.
                        ceo_response = str(
                            agency.get_response_sync(
                            message=f"""Analyze this project using the AnalyzeProjectRequirements tool:
                            Project Name: {project_name}
                            Project Description: {project_description}
                            Project Type: {project_type}
                            Budget Range: {budget_range}
                            
                            Use these exact values with the tool and wait for the analysis results.""",
                            recipient_agent=ceo
                            ).final_output
                        )
                        
                        cto_response = str(
                            agency.get_response_sync(
                            message=f"""Review the project analysis and create technical specifications using the CreateTechnicalSpecification tool.
                            Choose the most appropriate:
                            - architecture_type (monolithic/microservices/serverless/hybrid)
                            - core_technologies (comma-separated list)
                            - scalability_requirements (high/medium/low)
                            
                            Base your choices on the project requirements and analysis.""",
                            recipient_agent=cto
                            ).final_output
                        )
                        
                        pm_response = str(
                            agency.get_response_sync(
                            message=f"Analyze project management aspects: {str(project_info)}",
                            recipient_agent=product_manager,
                            additional_instructions="Focus on product-market fit and roadmap development, and coordinate with technical and marketing teams."
                            ).final_output
                        )

                        developer_response = str(
                            agency.get_response_sync(
                            message=f"Analyze technical implementation based on CTO's specifications: {str(project_info)}",
                            recipient_agent=developer,
                            additional_instructions="Provide technical implementation details, optimal tech stack you would be using including the costs of cloud services (if any) and feasibility feedback, and coordinate with product manager and CTO to build the required products for the startup."
                            ).final_output
                        )
                        
                        client_response = str(
                            agency.get_response_sync(
                            message=f"Analyze client success aspects: {str(project_info)}",
                            recipient_agent=client_manager,
                            additional_instructions="Provide detailed go-to-market strategy and customer acquisition plan, and coordinate with product manager."
                            ).final_output
                        )
                        
                        # Create tabs for different analyses
                        tabs = st.tabs([
                            "CEO 项目分析",
                            "CTO的技术规范",
                            "产品经理计划",
                            "开发者实现",
                            "客户成功策略"
                        ])
                        
                        with tabs[0]:
                            st.markdown("## CEO 战略分析")
                            st.markdown(ceo_response)
                            st.session_state.messages.append({"role": "assistant", "content": ceo_response})
                        
                        with tabs[1]:
                            st.markdown("## CTO 技术规范")
                            st.markdown(cto_response)
                            st.session_state.messages.append({"role": "assistant", "content": cto_response})
                        
                        with tabs[2]:
                            st.markdown("## 产品经理的计划")
                            st.markdown(pm_response)
                            st.session_state.messages.append({"role": "assistant", "content": pm_response})
                        
                        with tabs[3]:
                            st.markdown("## 首席开发者的开发计划")
                            st.markdown(developer_response)
                            st.session_state.messages.append({"role": "assistant", "content": developer_response})
                        
                        with tabs[4]:
                            st.markdown("## 客户成功策略")
                            st.markdown(client_response)
                            st.session_state.messages.append({"role": "assistant", "content": client_response})

                    except Exception as e:
                        st.error(f"分析过程中出现错误: {str(e)}")
                        st.error("请检查您的输入和 API 密钥并重试")

            except Exception as e:
                st.error(f"分析过程中出现错误: {str(e)}")
                st.error("请检查您的 API 密钥并重试")

    # Add history management in sidebar
    with st.sidebar:
        st.subheader("Options")
        if st.checkbox("显示分析历史"):
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
        
        if st.button("清除历史记录"):
            st.session_state.messages = []
            st.rerun()

if __name__ == "__main__":
    main()
