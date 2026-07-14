"""
Quick test to verify Toonify installation and basic functionality
Run this to quickly see the token savings in action!
"""

import json
from toon import encode, decode


def quick_test():
    """Quick demonstration of Toonify savings."""
    
    print("🎯 TOONIFY快速测试")
    print("=" * 60)
    
    # Sample data: Product catalog
    products = {
        "products": [
            {"id": 1, "name": "Laptop", "price": 1299, "stock": 45},
            {"id": 2, "name": "Mouse", "price": 79, "stock": 120},
            {"id": 3, "name": "Keyboard", "price": 89, "stock": 85},
            {"id": 4, "name": "Monitor", "price": 399, "stock": 32},
            {"id": 5, "name": "Webcam", "price": 129, "stock": 67}
        ]
    }
    
    # Convert to JSON
    json_str = json.dumps(products, indent=2)
    json_size = len(json_str)
    
    # Convert to TOON
    toon_str = encode(products)
    toon_size = len(toon_str)
    
    # Calculate savings
    reduction = ((json_size - toon_size) / json_size) * 100
    
    # Display results
    print(f"\n📄 JSON（{json_size} 字节）：")
    print(json_str)
    
    print(f"\n🎯 TOON ({toon_size} 字节):")
    print(toon_str)
    
    print(f"\n💰 大小减少：{reduction:.1f}%")
    print(f"   已保存: {json_size - toon_size} 字节")
    
    # Verify roundtrip
    decoded = decode(toon_str)
    if decoded == products:
        print("\n✅ 往返验证：通过")
    else:
        print("\n❌ 往返验证：失败")
        return False
    
    print("\n" + "=" * 60)
    print("✨ 安装验证成功！运行 toonify_demo.py 查看完整演示。")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    try:
        success = quick_test()
        exit(0 if success else 1)
    except ImportError as e:
        print(f"\n❌ 错误：{e}")
        print("\n💡 使用以下命令安装依赖: pip install -r requirements.txt")
        exit(1)
    except Exception as e:
        print(f"\n❌ 意外错误：{e}")
        exit(1)

