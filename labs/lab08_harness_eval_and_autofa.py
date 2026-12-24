"""Lab 08: Automated Failure Analysis (AutoFA) vs. Manual Spot-Checking + Stage Attribution."""
from __future__ import annotations
import json
import random

def simulate() -> dict:
    rng = random.Random(7)
    total_failures = 500
    # 6 distinct systemic root causes with unequal frequencies
    cluster_weights = [0.34, 0.24, 0.16, 0.12, 0.08, 0.06]
    traces = rng.choices(range(6), weights=cluster_weights, k=total_failures)

    # Manual spot-check reads 15 random failed traces
    manual_sample = rng.sample(traces, 15)
    manual_clusters_found = len(set(manual_sample))
    manual_rare_found = sum(1 for c in (4, 5) if c in manual_sample)

    # AutoFA scans all 500 traces deterministically into clusters
    autofa_clusters_found = len(set(traces))
    autofa_rare_found = sum(1 for c in (4, 5) if c in traces)

    # Fixed-base stage attribution (Base -> SFT -> RLVR -> Harness)
    stage_scores = {"base": 51.0, "sft": 61.5, "rlvr": 76.0, "harness": 85.4}
    harness_share_pct = round(((stage_scores["harness"] - stage_scores["rlvr"]) / (stage_scores["harness"] - stage_scores["base"])) * 100.0, 2)

    return {
        "lab_id": "lab08_harness_eval_and_autofa",
        "topic": "Automated Failure Analysis (AutoFA) and Harness Evaluation",
        "fundamental_limit": "information",
        "metrics": {
            "total_failed_traces": total_failures,
            "manual_spot_check_sample": 15,
            "manual_root_causes_found": manual_clusters_found,
            "autofa_root_causes_found": autofa_clusters_found,
            "manual_rare_clusters_found_of_2": manual_rare_found,
            "autofa_rare_clusters_found_of_2": autofa_rare_found,
            "harness_share_of_total_gain_pct": harness_share_pct,
        },
        "takeaway": (
            f"AutoFA recovered all {autofa_clusters_found}/6 systemic failure clusters across {total_failures} traces "
            f"(including {autofa_rare_found}/2 rare failure modes vs. {manual_rare_found}/2 from manual spot-checks), "
            f"while fixed-base stage attribution proved {harness_share_pct}% of total gain came from the harness rather than weights."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
