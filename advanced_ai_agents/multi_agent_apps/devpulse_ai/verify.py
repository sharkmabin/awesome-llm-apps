"""
DevPulseAI Verification Script

Verifies the complete pipeline using MOCK DATA ONLY.
No network calls, no API keys, no external dependencies required.

Usage:
    python verify.py

Expected output:
    [OK] DevPulseAI reference pipeline executed successfully

Runs in <1s on any machine.
"""

import sys
import time
from typing import List, Dict, Any

# ────────────────────────────────────────────────
# Mock signal data — representative of real adapter output
# ────────────────────────────────────────────────
MOCK_SIGNALS = [
    {
        "id": "mock-gh-001",
        "source": "github",
        "title": "awesome-llm-apps",
        "description": "A curated collection of awesome LLM apps built with RAG and AI agents.",
        "url": "https://github.com/Shubhamsaboo/awesome-llm-apps",
        "metadata": {"stars": 5000, "language": "Python", "topics": ["llm", "ai"]},
    },
    {
        "id": "mock-arxiv-001",
        "source": "arxiv",
        "title": "Attention Is All You Need: Revisited",
        "description": "A comprehensive analysis of transformer architectures.",
        "url": "https://arxiv.org/abs/2401.00001",
        "metadata": {"pdf": "https://arxiv.org/pdf/2401.00001", "published": "2024-01-15"},
    },
    {
        "id": "mock-hn-001",
        "source": "hackernews",
        "title": "GPT-5 Breaking Changes in API",
        "description": "OpenAI announces breaking changes to the Chat Completions API.",
        "url": "https://news.ycombinator.com/item?id=12345",
        "metadata": {"points": 500, "comments": 200, "author": "techwriter"},
    },
    {
        "id": "mock-medium-001",
        "source": "medium",
        "title": "Building Production RAG Systems",
        "description": "A deep dive into building scalable retrieval-augmented generation.",
        "url": "https://medium.com/@techblog/building-rag",
        "metadata": {"author": "TechBlog", "published": "2024-01-20"},
    },
    {
        "id": "mock-hf-001",
        "source": "huggingface",
        "title": "HF Model: meta-llama/Llama-3-8B",
        "description": "Pipeline: text-generation | Downloads: 1,000,000 | Likes: 5,000",
        "url": "https://huggingface.co/meta-llama/Llama-3-8B",
        "metadata": {"downloads": 1000000, "likes": 5000, "pipeline_tag": "text-generation"},
    },
]


# ────────────────────────────────────────────────
# Verification steps
# ────────────────────────────────────────────────

def verify_imports():
    """Verify all modules can be imported without errors."""
    print("[1/5] 正在验证导入...")

    from agents import SignalCollector, RelevanceAgent, RiskAgent, SynthesisAgent
    from adapters.github import fetch_github_trending
    from adapters.arxiv import fetch_arxiv_papers
    from adapters.hackernews import fetch_hackernews_stories
    from adapters.medium import fetch_medium_blogs
    from adapters.huggingface import fetch_huggingface_models

    # Verify SignalCollector is NOT an agent (no .agent attribute)
    collector = SignalCollector()
    assert not hasattr(collector, "agent"), (
        "SignalCollector should NOT have an .agent attribute — "
        "it's a utility, not an agent"
    )

    print("  ✓ 所有模块导入成功")
    print("  ✓ SignalCollector 确认为实用程序 (无 LLM)")
    return True


def verify_signal_collector():
    """Verify SignalCollector normalizes and deduplicates correctly."""
    print("[2/5] 正在验证信号收集器（工具）...")

    from agents import SignalCollector

    collector = SignalCollector()

    # Test normalization
    normalized = collector.collect(MOCK_SIGNALS)
    assert len(normalized) == len(MOCK_SIGNALS), "Signal count mismatch"
    assert all("collected_at" in s for s in normalized), "Missing timestamp"

    # Test deduplication — adding duplicates should not increase count
    duped = MOCK_SIGNALS + [MOCK_SIGNALS[0]]  # One duplicate
    deduped = collector.collect(duped)
    assert len(deduped) == len(MOCK_SIGNALS), "Deduplication failed"

    summary = collector.summarize_collection(normalized)
    print(f"  ✓ {summary}")
    print("  ✓ 去重功能正常工作")
    return normalized


def verify_relevance_agent(signals: List[Dict]):
    """Verify RelevanceAgent fallback scoring works without API key."""
    print("[3/5] 正在验证相关性智能体（备用模式）...")

    from agents import RelevanceAgent

    agent = RelevanceAgent()

    # Use fallback scoring directly (no API key needed)
    scored = []
    for signal in signals:
        result = agent._fallback_score(signal, "Mock mode")
        scored.append({**signal, "relevance": result})

    assert all("relevance" in s for s in scored), "Missing relevance scores"
    assert all(
        0 <= s["relevance"]["score"] <= 100 for s in scored
    ), "Scores out of range"

    print(f"  ✓ 评分了 {len(scored)} 个信号 (启发式回退)")
    return scored


def verify_risk_agent(signals: List[Dict]):
    """Verify RiskAgent fallback assessment works without API key."""
    print("[4/5] 正在验证风险智能体（备用模式）...")

    from agents import RiskAgent

    agent = RiskAgent()

    assessed = []
    for signal in signals:
        result = agent._fallback_assessment(signal, "Mock mode")
        assessed.append({**signal, "risk": result})

    assert all("risk" in s for s in assessed), "Missing risk assessments"

    # Verify keyword detection: "GPT-5 Breaking Changes" should flag
    breaking = [s for s in assessed if s.get("risk", {}).get("breaking_changes")]
    assert len(breaking) >= 1, "Breaking change detection failed"

    print(f"  ✓ 评估了 {len(assessed)} 个信号 ({len(breaking)} 个有重大变更)")
    return assessed


def verify_synthesis_agent(signals: List[Dict]):
    """Verify SynthesisAgent produces valid digest structure."""
    print("[5/5] 正在验证综合智能体...")

    from agents import SynthesisAgent

    agent = SynthesisAgent()
    digest = agent.synthesize(signals)

    assert "generated_at" in digest, "Missing timestamp"
    assert "executive_summary" in digest, "Missing summary"
    assert "recommendations" in digest, "Missing recommendations"
    assert "priority_signals" in digest, "Missing priority signals"
    assert digest["total_signals"] == len(signals), "Signal count mismatch"

    print(f"  ✓ 生成了包含 {len(digest['recommendations'])} 条建议的摘要")
    return digest


# ────────────────────────────────────────────────
# Main verification runner
# ────────────────────────────────────────────────

def run_verification():
    """Run the complete verification suite with timing."""
    print("=" * 60)
    print("🔍 DevPulseAI 验证套件")
    print("=" * 60)
    print("\n使用模拟数据 — 无需网络调用或API密钥.\n")

    start = time.time()

    try:
        if not verify_imports():
            raise AssertionError("Import verification failed")

        normalized = verify_signal_collector()
        scored = verify_relevance_agent(normalized)
        assessed = verify_risk_agent(scored)
        digest = verify_synthesis_agent(assessed)

        elapsed = time.time() - start

        # Final summary
        print("\n" + "=" * 60)
        print("📊 验证摘要")
        print("=" * 60)
        print(f"  • 处理的信号：  {digest['total_signals']}")
        print(f"  • 摘要:            {digest['executive_summary']}")
        print(f"  • 推荐：    {len(digest['recommendations'])}")
        print(f"  • 耗时:       {elapsed:.3f}秒")

        print("\n" + "=" * 60)
        print("[成功] DevPulseAI 参考流水线执行成功")
        print("=" * 60)
        return True

    except Exception as e:
        print(f"\n[失败] 验证失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = run_verification()
    sys.exit(0 if success else 1)
