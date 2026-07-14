"""
Toonify Interactive Streamlit App
Visualize token savings and test TOON format with your own data
"""

import streamlit as st
import json
from toon import encode, decode
import tiktoken
import pandas as pd


def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Count tokens in text."""
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))


def calculate_cost(tokens: int, model: str = "gpt-4") -> float:
    """Calculate API cost based on token count."""
    pricing = {
        "gpt-4": 0.03 / 1000,  # $0.03 per 1K tokens
        "gpt-4-turbo": 0.01 / 1000,
        "gpt-3.5-turbo": 0.0015 / 1000,
        "claude-3-opus": 0.015 / 1000,
        "claude-3-sonnet": 0.003 / 1000,
    }
    return tokens * pricing.get(model, 0.03 / 1000)


def main():
    st.set_page_config(
        page_title="卡通化令牌优化器",
        page_icon="🎯",
        layout="wide"
    )
    
    st.title("🎯 Toonify令牌优化")
    st.markdown("""
    使用 TOON 格式处理结构化数据可将您的 LLM API 费用降低 **30-60%**！
    
    [GitHub](https://github.com/ScrapeGraphAI/toonify) | 
    [文档](https://docs.scrapegraphai.com/services/toonify)
    """)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ 设置")
        
        model = st.selectbox(
            "大语言模型",
            ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo", "claude-3-opus", "claude-3-sonnet"],
            help="Select model for token counting and cost calculation"
        )
        
        delimiter = st.selectbox(
            "TOON 分隔符",
            ["comma", "tab", "pipe"],
            help="选择数组元素的分隔符"
        )
        
        key_folding = st.selectbox(
            "关键折叠",
            ["off", "safe"],
            help="将嵌套的单键链合并为点式路径"
        )
        
        st.markdown("---")
        st.markdown("### 💡 快速提示")
        st.info("""
        **最适合：**
        - 表格数据
        - 产品目录
        - 调查回复
        - 分析数据
        
        **不适合：**
        - 高度嵌套的数据
        - 不规则结构
        """)
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["📊 对比", "✍️ 自定义数据", "📈 基准测试"])
    
    with tab1:
        st.header("JSON 与 TOON 对比")
        
        # Example data selector
        example = st.selectbox(
            "选择示例数据集",
            [
                "E-commerce Products",
                "Customer Orders",
                "Survey Responses",
                "Analytics Data"
            ]
        )
        
        # Load example data
        examples = {
            "E-commerce Products": {
                "products": [
                    {"id": 1, "name": "Laptop Pro", "price": 1299, "stock": 45, "rating": 4.5},
                    {"id": 2, "name": "Magic Mouse", "price": 79, "stock": 120, "rating": 4.2},
                    {"id": 3, "name": "USB-C Cable", "price": 19, "stock": 350, "rating": 4.8},
                    {"id": 4, "name": "Keyboard", "price": 89, "stock": 85, "rating": 4.6},
                    {"id": 5, "name": "Monitor Stand", "price": 45, "stock": 60, "rating": 4.3}
                ]
            },
            "Customer Orders": {
                "orders": [
                    {"order_id": "ORD001", "customer": "Alice", "total": 299.99, "status": "shipped"},
                    {"order_id": "ORD002", "customer": "Bob", "total": 149.50, "status": "processing"},
                    {"order_id": "ORD003", "customer": "Charlie", "total": 449.99, "status": "delivered"}
                ]
            },
            "Survey Responses": {
                "responses": [
                    {"id": 1, "age": 25, "satisfaction": 4, "recommend": True, "comment": "Great service!"},
                    {"id": 2, "age": 34, "satisfaction": 5, "recommend": True, "comment": "Excellent!"},
                    {"id": 3, "age": 42, "satisfaction": 3, "recommend": False, "comment": "Could be better"}
                ]
            },
            "Analytics Data": {
                "pageviews": [
                    {"page": "/home", "views": 1523, "avg_time": 45, "bounce_rate": 0.32},
                    {"page": "/products", "views": 892, "avg_time": 120, "bounce_rate": 0.45},
                    {"page": "/about", "views": 234, "avg_time": 60, "bounce_rate": 0.28}
                ]
            }
        }
        
        data = examples[example]
        
        # Convert formats
        json_str = json.dumps(data, indent=2)
        toon_options = {
            'delimiter': delimiter,
            'key_folding': key_folding
        }
        toon_str = encode(data, toon_options)
        
        # Calculate metrics
        json_size = len(json_str.encode('utf-8'))
        toon_size = len(toon_str.encode('utf-8'))
        json_tokens = count_tokens(json_str, model)
        toon_tokens = count_tokens(toon_str, model)
        
        size_reduction = ((json_size - toon_size) / json_size) * 100
        token_reduction = ((json_tokens - toon_tokens) / json_tokens) * 100
        
        json_cost = calculate_cost(json_tokens, model)
        toon_cost = calculate_cost(toon_tokens, model)
        cost_savings = json_cost - toon_cost
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("大小缩减", f"{size_reduction:.1f}%")
        with col2:
            st.metric("令牌减少", f"{token_reduction:.1f}%")
        with col3:
            st.metric("每次调用费用", f"${toon_cost:.6f}", f"-${cost_savings:.6f}")
        with col4:
            savings_1k = cost_savings * 1000
            st.metric("每 1000 次调用的节省金额", f"${savings_1k:.2f}")
        
        # Side-by-side comparison
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📄 JSON 格式")
            st.code(json_str, language="json")
            st.caption(f"大小: {json_size} 字节 | 标记: {json_tokens}")
        
        with col2:
            st.subheader("🎯 TOON格式")
            st.code(toon_str, language="text")
            st.caption(f"大小: {toon_size} 字节 | 标记: {toon_tokens}")
        
        # Cost projection
        st.subheader("💰 成本节省预测")
        
        calls = [100, 1_000, 10_000, 100_000, 1_000_000]
        json_costs = [json_cost * n for n in calls]
        toon_costs = [toon_cost * n for n in calls]
        savings = [json_costs[i] - toon_costs[i] for i in range(len(calls))]
        
        df = pd.DataFrame({
            "API Calls": [f"{n:,}" for n in calls],
            "JSON Cost": [f"${c:.2f}" for c in json_costs],
            "TOON Cost": [f"${c:.2f}" for c in toon_costs],
            "Savings": [f"${s:.2f}" for s in savings],
            "Savings %": [f"{token_reduction:.1f}%" for _ in calls]
        })
        
        st.dataframe(df, use_container_width=True)
    
    with tab2:
        st.header("测试你自己的数据")
        
        st.markdown("粘贴您的 JSON 数据到下方，查看您能节省多少：")
        
        user_json = st.text_area(
            "JSON 数据",
            value='{\n  "items": [\n    {"id": 1, "name": "Example", "value": 100}\n  ]\n}',
            height=300
        )
        
        if st.button("🎯 转换为TOON"):
            try:
                # Parse JSON
                data = json.loads(user_json)
                
                # Convert to TOON
                toon_options = {
                    'delimiter': delimiter,
                    'key_folding': key_folding
                }
                toon_str = encode(data, toon_options)
                
                # Calculate savings
                json_size = len(user_json.encode('utf-8'))
                toon_size = len(toon_str.encode('utf-8'))
                json_tokens = count_tokens(user_json, model)
                toon_tokens = count_tokens(toon_str, model)
                
                size_reduction = ((json_size - toon_size) / json_size) * 100
                token_reduction = ((json_tokens - toon_tokens) / json_tokens) * 100
                
                # Display results
                st.success("✅ 转换成功！")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("大小缩减", f"{size_reduction:.1f}%")
                with col2:
                    st.metric("令牌减少", f"{token_reduction:.1f}%")
                with col3:
                    cost_savings = calculate_cost(json_tokens - toon_tokens, model)
                    st.metric("每次调用的节省金额", f"${cost_savings:.6f}")
                
                st.subheader("🎯 TOON输出")
                st.code(toon_str, language="text")
                
                # Verify roundtrip
                decoded = decode(toon_str)
                if decoded == data:
                    st.success("✅ 循环验证通过！")
                else:
                    st.warning("⚠️ 回程验证失败")
                
            except json.JSONDecodeError as e:
                st.error(f"❌ 无效的 JSON: {e}")
            except Exception as e:
                st.error(f"❌ 错误: {e}")
    
    with tab3:
        st.header("📈 格式基准测试")
        
        st.markdown("""
        基于50个真实数据集的基准测试：
        """)
        
        # Benchmark stats
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("平均大小缩减", "63.9%")
        with col2:
            st.metric("平均标记缩减", "54.1%")
        with col3:
            st.metric("最佳情况", "73.4%")
        
        # Data type performance
        st.subheader("按数据类型划分的性能")
        
        performance_data = {
            "Data Type": ["Tabular", "E-commerce", "Analytics", "Surveys", "Mixed"],
            "Token Reduction": [73.4, 68.2, 65.1, 61.5, 48.3],
            "Use Case": ["✅ Excellent", "✅ Excellent", "✅ Great", "✅ Great", "✅ Good"]
        }
        
        df = pd.DataFrame(performance_data)
        st.dataframe(df, use_container_width=True)
        
        st.info("""
        **💡 优化提示:**
        - 使用 TOON 处理统一、结构化数据
        - 为深度嵌套对象启用键折叠
        - 根据数据特点选择合适的分隔符
        - 使用实际数据测试以获得最佳效果
        """)
        
        st.markdown("---")
        st.markdown("""
        ### 🔗 了解更多
        - [GitHub仓库](https://github.com/ScrapeGraphAI/toonify)
        - [文档](https://docs.scrapegraphai.com/services/toonify)
        - [格式规范](https://github.com/toon-format/toon)
        """)


if __name__ == "__main__":
    main()

