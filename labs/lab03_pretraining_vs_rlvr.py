"""Lab 03: Separating Pre-Training Loss Gains, RLVR Weight Gains, and Decode Token Inflation."""
from __future__ import annotations
import json
import math

def simulate() -> dict:
    # Compare Base-only, Base+RLVR (1x tokens), and Base+RLVR (25x test-time tokens)
    # across Verifiable Math/Code vs. Unscored Open-Ended Enterprise tasks
    base_ppl_v1, base_ppl_v2 = 4.20, 3.15  # Continued pre-training improvement
    ppl_gain = (math.log(base_ppl_v1) - math.log(base_ppl_v2)) * 28.0

    verifiable_base_v1 = 52.0
    verifiable_base_v2 = round(verifiable_base_v1 + ppl_gain, 2)
    verifiable_rlvr_1x = round(verifiable_base_v2 + 11.5, 2)
    verifiable_rlvr_25x = round(verifiable_rlvr_1x + 14.2, 2)  # 25x decode token budget

    unscored_base_v1 = 54.0
    unscored_base_v2 = round(unscored_base_v1 + ppl_gain * 0.95, 2)
    unscored_rlvr_1x = round(unscored_base_v2 + 2.8, 2)
    unscored_rlvr_25x = round(unscored_rlvr_1x + 1.9, 2)

    verifiable_total_lift = round(verifiable_rlvr_25x - verifiable_base_v1, 2)
    unscored_total_lift = round(unscored_rlvr_25x - unscored_base_v1, 2)
    proxy_skew_ratio = round(verifiable_total_lift / max(unscored_total_lift, 0.1), 2)
    return {
        "lab_id": "lab03_pretraining_vs_rlvr",
        "topic": "Pre-Training Scaling Laws vs. RLVR Benchmark Inflection",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "base_v1_verifiable_score": verifiable_base_v1,
            "base_v2_pretraining_only_score": verifiable_base_v2,
            "rlvr_1x_tokens_verifiable_score": verifiable_rlvr_1x,
            "rlvr_25x_tokens_verifiable_score": verifiable_rlvr_25x,
            "unscored_workflow_total_lift_pts": unscored_total_lift,
            "verifiable_total_lift_pts": verifiable_total_lift,
            "verifiable_to_unscored_skew_ratio": proxy_skew_ratio,
        },
        "takeaway": (
            f"Combining continued pre-training (+{round(ppl_gain, 2)} pts), RLVR (+11.5 pts), and 25x decode tokens (+14.2 pts) "
            f"lifts verifiable benchmarks by +{verifiable_total_lift} pts, but unscored enterprise tasks gain only +{unscored_total_lift} pts "
            f"({proxy_skew_ratio}x proxy skew)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
