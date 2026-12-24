"""Lab 01: Looped Transformers — Layer Work Per Correct Answer vs. Weight Savings."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Modeled directly on GLM-5.4 (78 layers, middle 28 run twice = 106 passes) and Z.ai 30B ablation
    base_layers = 78
    looped_passes = 78 + 28  # 106 layer applications per token (+35.9% work/token)
    work_per_token_ratio = looped_passes / base_layers
    weight_savings_vs_106_unique_pct = round((1.0 - base_layers / looped_passes) * 100.0, 2)

    # Task A: MMLU-Pro pattern (-14.9% tokens, +3.4 pts accuracy)
    mmlu_base_tok, mmlu_base_acc = 400.0, 0.720
    mmlu_loop_tok, mmlu_loop_acc = mmlu_base_tok * (1.0 - 0.149), 0.754
    mmlu_base_work_per_correct = (mmlu_base_tok * base_layers) / mmlu_base_acc
    mmlu_loop_work_per_correct = (mmlu_loop_tok * looped_passes) / mmlu_loop_acc
    mmlu_work_delta_pct = round((mmlu_loop_work_per_correct / mmlu_base_work_per_correct - 1.0) * 100.0, 2)

    # Task B: AIME25 pattern (-2.0% tokens, +11.3 pts accuracy from 0.480 -> 0.593)
    aime_base_tok, aime_base_acc = 2000.0, 0.480
    aime_loop_tok, aime_loop_acc = aime_base_tok * (1.0 - 0.020), 0.593
    aime_base_work_per_correct = (aime_base_tok * base_layers) / aime_base_acc
    aime_loop_work_per_correct = (aime_loop_tok * looped_passes) / aime_loop_acc
    aime_work_delta_pct = round((aime_loop_work_per_correct / aime_base_work_per_correct - 1.0) * 100.0, 2)

    return {
        "lab_id": "lab01_looped_transformers",
        "topic": "Looped Transformers and Weight-Reuse Depth Scaling",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "base_layers": base_layers,
            "looped_layer_passes": looped_passes,
            "per_token_work_multiplier": round(work_per_token_ratio, 3),
            "weight_memory_saved_vs_106_unique_pct": weight_savings_vs_106_unique_pct,
            "mmlu_work_per_correct_delta_pct": mmlu_work_delta_pct,
            "aime_work_per_correct_delta_pct": aime_work_delta_pct,
        },
        "takeaway": (
            f"Reusing 28 middle layers saves {weight_savings_vs_106_unique_pct}% weight memory vs. 106 unique layers "
            f"and cuts AIME25 work per correct answer by {abs(aime_work_delta_pct)}%, but spends +{mmlu_work_delta_pct}% "
            f"more total layer work on MMLU-Pro because each token costs {round(work_per_token_ratio, 2)}x depth."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
