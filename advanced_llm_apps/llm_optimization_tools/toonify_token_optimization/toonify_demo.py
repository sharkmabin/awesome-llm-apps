"""
Toonify Token Optimization Demo
Demonstrates how to reduce LLM API costs by 30-60% using TOON format
"""

import json
from toon import encode, decode
import tiktoken
from openai import OpenAI
from anthropic import Anthropic
import os


def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Count the number of tokens in a text string."""
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))


def format_comparison_demo():
    """Compare JSON vs TOON format sizes and token counts."""
    
    print("=" * 80)
    print("🎯 TOONIFY令牌优化演示")
    print("=" * 80)
    
    # Example: E-commerce product catalog
    products_data = {
        "products": [
            {
                "id": 101,
                "name": "Laptop Pro 15",
                "category": "Electronics",
                "price": 1299.99,
                "stock": 45,
                "rating": 4.5
            },
            {
                "id": 102,
                "name": "Magic Mouse",
                "category": "Electronics",
                "price": 79.99,
                "stock": 120,
                "rating": 4.2
            },
            {
                "id": 103,
                "name": "USB-C Cable",
                "category": "Accessories",
                "price": 19.99,
                "stock": 350,
                "rating": 4.8
            },
            {
                "id": 104,
                "name": "Wireless Keyboard",
                "category": "Electronics",
                "price": 89.99,
                "stock": 85,
                "rating": 4.6
            },
            {
                "id": 105,
                "name": "Monitor Stand",
                "category": "Accessories",
                "price": 45.99,
                "stock": 60,
                "rating": 4.3
            }
        ]
    }
    
    # Convert to JSON
    json_str = json.dumps(products_data, indent=2)
    json_size = len(json_str.encode('utf-8'))
    json_tokens = count_tokens(json_str)
    
    # Convert to TOON
    toon_str = encode(products_data)
    toon_size = len(toon_str.encode('utf-8'))
    toon_tokens = count_tokens(toon_str)
    
    # Calculate savings
    size_reduction = ((json_size - toon_size) / json_size) * 100
    token_reduction = ((json_tokens - toon_tokens) / json_tokens) * 100
    
    print("\n📊 格式对比")
    print("-" * 80)
    
    print("\n📄 JSON 格式：")
    print(json_str)
    print(f"\n大小: {json_size} 字节")
    print(f"令牌数: {json_tokens}")
    
    print("\n" + "=" * 80)
    
    print("\n🎯 TOON 格式:")
    print(toon_str)
    print(f"\n大小: {toon_size} 字节")
    print(f"令牌数: {toon_tokens}")
    
    print("\n" + "=" * 80)
    print("\n💰 节省费用")
    print("-" * 80)
    print(f"尺寸缩减: {size_reduction:.1f}%")
    print(f"令牌减少：{token_reduction:.1f}%")
    
    # Calculate cost savings
    # GPT-4 pricing: $0.03 per 1K tokens (input)
    cost_per_token = 0.03 / 1000
    json_cost = json_tokens * cost_per_token
    toon_cost = toon_tokens * cost_per_token
    savings_per_call = json_cost - toon_cost
    
    print(f"\n💵 每次 API 调用成本：")
    print(f"  JSON: ${json_cost:.6f}")
    print(f"  TOON: ${toon_cost:.6f}")
    print(f"  节省: ${savings_per_call:.6f} ({token_reduction:.1f}%)")
    
    print(f"\n📈 预计节省：")
    print(f"  每 1,000 次调用：${savings_per_call * 1000:.2f}")
    print(f"  每 100 万次调用：${savings_per_call * 1_000_000:.2f}")
    
    print("\n" + "=" * 80)
    
    return toon_str, products_data


def llm_integration_demo():
    """Demonstrate using TOON format with LLM APIs."""
    
    print("\n🤖 大语言模型集成演示")
    print("=" * 80)
    
    # Create sample data
    customer_orders = {
        "orders": [
            {"order_id": "ORD001", "customer": "Alice", "total": 299.99, "status": "shipped"},
            {"order_id": "ORD002", "customer": "Bob", "total": 149.50, "status": "processing"},
            {"order_id": "ORD003", "customer": "Charlie", "total": 449.99, "status": "delivered"},
            {"order_id": "ORD004", "customer": "Diana", "total": 89.99, "status": "pending"},
        ]
    }
    
    # Convert to TOON
    toon_data = encode(customer_orders)
    json_data = json.dumps(customer_orders, indent=2)
    
    print("\n📦 待分析数据：")
    print(toon_data)
    
    # Check if API keys are available
    openai_key = os.getenv("OPENAI_API_KEY")
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    
    if openai_key:
        try:
            print("\n🔵 正在使用 OpenAI GPT-4 测试...")
            client = OpenAI(api_key=openai_key)
            
            prompt = f"""Analyze these customer orders and provide a brief summary:

{toon_data}

Provide: 1) Total revenue, 2) Orders by status, 3) Average order value"""
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200
            )
            
            print("\n✅ GPT-4 响应：")
            print(response.choices[0].message.content)
            
            # Show token usage
            print(f"\n📊 令牌使用情况：")
            print(f"  输入token数: {response.usage.prompt_tokens}")
            print(f"  输出token数: {response.usage.completion_tokens}")
            print(f"  总令牌数: {response.usage.total_tokens}")
            
            # Compare with JSON
            json_tokens = count_tokens(prompt.replace(toon_data, json_data))
            toon_tokens = response.usage.prompt_tokens
            savings = ((json_tokens - toon_tokens) / json_tokens) * 100
            print(f"\n💰 令牌节省：{savings:.1f}%（相对于 JSON）")
            
        except Exception as e:
            print(f"❌ OpenAI 错误: {e}")
    else:
        print("\n⚠️ 设置 OPENAI_API_KEY 以使用 GPT-4 进行测试")
    
    if anthropic_key:
        try:
            print("\n🟣 正在使用 Anthropic Claude 测试...")
            client = Anthropic(api_key=anthropic_key)
            
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=200,
                messages=[{
                    "role": "user",
                    "content": f"""Analyze these customer orders and provide a brief summary:

{toon_data}

Provide: 1) Total revenue, 2) Orders by status, 3) Average order value"""
                }]
            )
            
            print("\n✅ Claude 响应：")
            print(response.content[0].text)
            
            # Show token usage
            print(f"\n📊 令牌使用情况：")
            print(f"  输入token数: {response.usage.input_tokens}")
            print(f"  输出token数: {response.usage.output_tokens}")
            
        except Exception as e:
            print(f"❌ Anthropic 错误：{e}")
    else:
        print("\n⚠️ 设置 ANTHROPIC_API_KEY 以使用 Claude 进行测试")


def advanced_features_demo():
    """Demonstrate advanced TOON features."""
    
    print("\n⚙️  高级功能")
    print("=" * 80)
    
    # Key folding example
    nested_data = {
        'api': {
            'response': {
                'product': {
                    'title': 'Wireless Keyboard',
                    'specs': {
                        'battery': '6 months',
                        'connectivity': 'Bluetooth 5.0'
                    }
                }
            }
        }
    }
    
    print("\n1️⃣  键折叠（合并嵌套路径）")
    print("-" * 80)
    
    # Without key folding
    normal_toon = encode(nested_data)
    print("无键折叠：")
    print(normal_toon)
    
    # With key folding
    folded_toon = encode(nested_data, {'key_folding': 'safe'})
    print("\n使用密钥折叠：")
    print(folded_toon)
    
    print(f"\n节省：{len(normal_toon)} → {len(folded_toon)} 字节")
    
    # Custom delimiters
    print("\n2️⃣  自定义分隔符")
    print("-" * 80)
    
    data = {
        "items": [
            ["Product A", "Description with, commas", 29.99],
            ["Product B", "Another, description", 39.99]
        ]
    }
    
    print("制表符分隔符（用于包含逗号的数据）：")
    tab_toon = encode(data, {'delimiter': 'tab'})
    print(tab_toon)
    
    print("\n管道分隔符：")
    pipe_toon = encode(data, {'delimiter': 'pipe'})
    print(pipe_toon)


def main():
    """Run all demos."""
    
    # Basic comparison
    toon_str, original_data = format_comparison_demo()
    
    # Verify roundtrip
    decoded_data = decode(toon_str)
    assert decoded_data == original_data, "Roundtrip failed!"
    print("\n✅ 往返验证：通过")
    
    # LLM integration (optional, requires API keys)
    llm_integration_demo()
    
    # Advanced features
    advanced_features_demo()
    
    print("\n" + "=" * 80)
    print("🎉 演示已完成！")
    print("💡 设置 OPENAI_API_KEY 或 ANTHROPIC_API_KEY 来测试 LLM 集成")
    print("🔗 了解更多：https://github.com/ScrapeGraphAI/toonify")
    print("=" * 80)


if __name__ == "__main__":
    main()

