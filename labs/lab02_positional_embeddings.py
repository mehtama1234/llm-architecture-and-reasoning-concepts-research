"""Lab 02: Positional Embeddings — RoPE vs. YaRN Frequency Drift Past Training Context."""
from __future__ import annotations
import json
import math

def attention_fidelity(train_len: int, test_len: int, method: str) -> float:
    ratio = max(1.0, test_len / train_len)
    if method == "absolute_learned":
        return 1.0 if test_len <= train_len else round(max(0.05, 1.0 / (ratio ** 1.6)), 4)
    if method == "rope_unscaled":
        # Phase wrap-around degrades sharply beyond 2x training length
        return round(1.0 / (1.0 + 0.45 * max(0.0, ratio - 1.0) ** 1.35), 4)
    if method == "yarn_band_scaled":
        # Band-split frequency scaling preserves local high-freq and stretches low-freq smoothly
        return round(1.0 / (1.0 + 0.035 * math.log2(ratio) ** 1.25), 4)
    raise ValueError(method)

def simulate() -> dict:
    train_len = 8192
    abs_1m = attention_fidelity(train_len, 1_048_576, "absolute_learned")
    rope_128k = attention_fidelity(train_len, 131_072, "rope_unscaled")
    rope_1m = attention_fidelity(train_len, 1_048_576, "rope_unscaled")
    yarn_128k = attention_fidelity(train_len, 131_072, "yarn_band_scaled")
    yarn_1m = attention_fidelity(train_len, 1_048_576, "yarn_band_scaled")
    gain_1m_x = round(yarn_1m / max(rope_1m, 1e-6), 2)
    return {
        "lab_id": "lab02_positional_embeddings",
        "topic": "Positional Embeddings from RoPE to 1M-Token Context",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "train_context_tokens": train_len,
            "absolute_1m_fidelity": abs_1m,
            "unscaled_rope_128k_fidelity": rope_128k,
            "unscaled_rope_1m_fidelity": rope_1m,
            "yarn_128k_fidelity": yarn_128k,
            "yarn_1m_fidelity": yarn_1m,
            "yarn_vs_unscaled_rope_1m_multiplier": gain_1m_x,
        },
        "takeaway": (
            f"At 1M tokens (128x past an 8K training boundary), unscaled RoPE fidelity collapses to {rope_1m}, "
            f"while YaRN band scaling preserves {yarn_1m} ({gain_1m_x}x higher relative attention fidelity)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
