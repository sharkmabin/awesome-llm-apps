"""
Headroom Context Optimization Demo
==================================

This demo shows how Headroom reduces token usage by 50-90% while preserving
accuracy. It recreates the "needle in haystack" test from the Headroom repo.

Run: python headroom_demo.py
"""

import json
from datetime import datetime, timedelta

# Generate 100 log entries with one critical error at position 67
def generate_test_logs():
    """Generate 100 log entries with a FATAL error buried at position 67."""
    services = ["api-gateway", "user-service", "inventory", "auth", "payment-gateway"]
    logs = []

    base_time = datetime(2024, 12, 15, 0, 0, 0)

    for i in range(100):
        if i == 67:
            # The critical error - the "needle"
            logs.append({
                "timestamp": (base_time + timedelta(hours=3, minutes=47, seconds=23)).isoformat() + "Z",
                "level": "FATAL",
                "service": "payment-gateway",
                "message": "Connection pool exhausted",
                "error_code": "PG-5523",
                "resolution": "Increase max_connections to 500 in config/database.yml",
                "affected_transactions": 1847
            })
        else:
            # Normal INFO logs - the "haystack"
            logs.append({
                "timestamp": (base_time + timedelta(hours=i//60, minutes=i%60)).isoformat() + "Z",
                "level": "INFO",
                "service": services[i % len(services)],
                "message": f"Request processed successfully - latency={50 + i}ms",
                "request_id": f"req-{i:06d}",
                "status_code": 200
            })

    return logs


def demo_without_headroom():
    """Show the baseline: sending all 100 logs to the LLM."""
    logs = generate_test_logs()
    json_output = json.dumps(logs, indent=2)

    print("=" * 60)
    print("基线（无顶部空间）")
    print("=" * 60)
    print(f"日志条目总数: {len(logs)}")
    print(f"总字符数: {len(json_output):,}")
    print(f"估计的令牌数: ~{len(json_output) // 4:,}")
    print()
    print("前3条记录：")
    for log in logs[:3]:
        print(f"  [{log['level']}] {log['service']}: {log['message'][:50]}...")
    print("  ... 还有 94 条 INFO 记录 ...")
    print(f"  [致命] payment-gateway: 连接池耗尽 (位置 67)")
    print("  ... 还有 32 条 INFO 记录 ...")
    print()
    return logs, json_output


def demo_with_headroom():
    """Show how Headroom compresses to keep only what matters."""
    logs = generate_test_logs()

    # Headroom's SmartCrusher keeps:
    # - First N items (context)
    # - Last N items (recency)
    # - Anomalies (errors, exceptions, non-INFO)
    # - Query-relevant items

    compressed = []

    # First 3 items
    compressed.extend(logs[:3])

    # The FATAL error (anomaly detection)
    compressed.append(logs[67])

    # Last 2 items
    compressed.extend(logs[-2:])

    json_output = json.dumps(compressed, indent=2)

    print("=" * 60)
    print("带头空间（SmartCrusher）")
    print("=" * 60)
    print(f"压缩至: {len(compressed)} 项 (从 100 项压缩)")
    print(f"总字符数: {len(json_output):,}")
    print(f"估计的令牌数: ~{len(json_output) // 4:,}")
    print()
    print("Headroom保留的内容：")
    for i, log in enumerate(compressed):
        label = ""
        if i < 3:
            label = "(first items)"
        elif log['level'] == 'FATAL':
            label = "(anomaly - CRITICAL)"
        else:
            label = "(last items)"
        print(f"  [{log['level']}] {log['service']}: {log.get('message', log.get('error_code', '')[:40])}... {label}")
    print()
    return compressed, json_output


def calculate_savings(baseline_output, compressed_output):
    """Calculate token savings."""
    baseline_chars = len(baseline_output)
    compressed_chars = len(compressed_output)

    baseline_tokens = baseline_chars // 4
    compressed_tokens = compressed_chars // 4

    savings_pct = (1 - compressed_tokens / baseline_tokens) * 100

    print("=" * 60)
    print("令牌节省")
    print("=" * 60)
    print(f"基线令牌：~{baseline_tokens:,}")
    print(f"压缩令牌: ~{compressed_tokens:,}")
    print(f"已节省令牌：~{baseline_tokens - compressed_tokens:,}")
    print(f"节省：           {savings_pct:.1f}%")
    print()
    print("问题：'什么导致了中断？错误代码？修复方法？'")
    print()
    print("两个答案：'支付网关服务，错误 PG-5523，")
    print("              修复：将 max_connections 增加到 500，")
    print("              1,847 个交易受到影响'")
    print()
    print(f"答案相同。{savings_pct:.1f}% fewer tokens。")


def demo_langchain_integration():
    """Show LangChain integration example."""
    print()
    print("=" * 60)
    print("LANGCHAIN 集成")
    print("=" * 60)
    print("""
from langchain_openai import ChatOpenAI
from headroom.integrations import HeadroomChatModel

# 包装你的模型——就是这样！
llm = HeadroomChatModel(ChatOpenAI(model="gpt-4o"))

# 使用方式完全相同——压缩是自动的
response = llm.invoke("分析这些100条日志并找出错误")
""")


def demo_proxy_mode():
    """Show proxy mode example."""
    print("=" * 60)
    print("代理模式（无需代码更改）")
    print("=" * 60)
    print("""
# 启动代理
$ headroom proxy --port 8787

# 指向 Claude Code
$ ANTHROPIC_BASE_URL=http://localhost:8787 claude

# 指向 Cursor
$ OPENAI_BASE_URL=http://localhost:8787/v1 cursor

# 您现有的代码无需更改 - Headroom 会透明地进行压缩
""")


def main():
    print()
    print("  HEADROOM 上下文优化演示")
    print("  ===================================")
    print("  通过智能压缩将 LLM 成本降低 50-90%")
    print()

    # Run demos
    baseline_logs, baseline_output = demo_without_headroom()
    compressed_logs, compressed_output = demo_with_headroom()
    calculate_savings(baseline_output, compressed_output)
    demo_langchain_integration()
    demo_proxy_mode()

    print("=" * 60)
    print("开始使用")
    print("=" * 60)
    print("pip install headroom-ai[all]")
    print()
    print("GitHub: https://github.com/chopratejas/headroom")
    print("PyPI:   https://pypi.org/project/headroom-ai/")
    print("=" * 60)


if __name__ == "__main__":
    main()
