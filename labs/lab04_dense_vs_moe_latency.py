"""Lab 04: Dense vs. Sparse MoE Local Decode — Wall-Clock Time Per Solved Task vs. Raw tok/s."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Anchored to Dec 2026 local benchmarks (Muse Glimmer 1.5 dense vs. Qwen4 35B-A3B MoE)
    mem_bw_gbps = 400.0
    dense_active_gb = 15.0   # ~30B INT4 dense
    moe_active_gb = 3.2      # ~3B active experts + routing overhead

    dense_raw_tps = round((mem_bw_gbps / dense_active_gb) * 0.80, 2)  # 21.33 tok/s base
    moe_raw_tps = round((mem_bw_gbps / moe_active_gb) * 0.72, 2)      # 90.0 tok/s base
    raw_speed_ratio = round(moe_raw_tps / dense_raw_tps, 2)

    # Speculative decoding (DFlash-2 2.5x for dense; MTP 2.0x for MoE)
    dense_spec_tps = round(dense_raw_tps * 2.5, 2)
    moe_spec_tps = round(moe_raw_tps * 2.0, 2)

    # Verbosity ratio (3.7x more reasoning tokens emitted by sparse model per task)
    dense_tokens_per_task = 1860
    moe_tokens_per_task = int(round(dense_tokens_per_task * 3.7))  # 6882 tokens

    dense_wall_s = round(dense_tokens_per_task / dense_raw_tps, 2)
    moe_wall_s = round(moe_tokens_per_task / moe_raw_tps, 2)
    dense_spec_wall_s = round(dense_tokens_per_task / dense_spec_tps, 2)
    moe_spec_wall_s = round(moe_tokens_per_task / moe_spec_tps, 2)
    spec_wall_advantage_pct = round((1.0 - dense_spec_wall_s / moe_spec_wall_s) * 100.0, 2)

    return {
        "lab_id": "lab04_dense_vs_moe_latency",
        "topic": "Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "dense_raw_tok_s": dense_raw_tps,
            "moe_raw_tok_s": moe_raw_tps,
            "moe_raw_speed_multiplier": raw_speed_ratio,
            "dense_tokens_per_task": dense_tokens_per_task,
            "moe_tokens_per_task": moe_tokens_per_task,
            "dense_wall_clock_s": dense_wall_s,
            "moe_wall_clock_s": moe_wall_s,
            "dense_spec_wall_clock_s": dense_spec_wall_s,
            "moe_spec_wall_clock_s": moe_spec_wall_s,
            "dense_spec_wall_time_advantage_pct": spec_wall_advantage_pct,
        },
        "takeaway": (
            f"Sparse MoE streams {raw_speed_ratio}x faster ({moe_raw_tps} vs. {dense_raw_tps} tok/s), but emitting 3.7x more tokens "
            f"erases nearly the entire wall-clock gap ({moe_wall_s}s vs. {dense_wall_s}s); with 2.5x speculative decoding, "
            f"the concise dense model finishes {spec_wall_advantage_pct}% faster ({dense_spec_wall_s}s vs. {moe_spec_wall_s}s)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
