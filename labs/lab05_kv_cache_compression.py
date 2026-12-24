"""Lab 05: KV-Cache Compression — MHA vs. GQA vs. MLA Across 128K and 1M Contexts."""
from __future__ import annotations
import json

def kv_bytes_per_token(layers: int, kv_heads: int, head_dim: int, dtype_bytes: int = 2) -> int:
    return layers * 2 * kv_heads * head_dim * dtype_bytes

def simulate() -> dict:
    gpu_hbm_gb = 80.0
    weights_gb = 32.0
    free_kv_gb = gpu_hbm_gb - weights_gb  # 48 GB available for KV cache
    layers, head_dim = 64, 128

    mha_bpt = kv_bytes_per_token(layers, 64, head_dim, 2)   # 64 KV heads
    gqa_bpt = kv_bytes_per_token(layers, 8, head_dim, 2)    # 8:1 GQA
    mla_bpt = layers * 576 * 2                              # 576-dim compressed latent vector (BF16)

    ctx_128k = 131_072
    ctx_1m = 1_048_576

    mha_128k_gb = round(mha_bpt * ctx_128k / (1024 ** 3), 2)
    gqa_128k_gb = round(gqa_bpt * ctx_128k / (1024 ** 3), 2)
    mla_128k_gb = round(mla_bpt * ctx_128k / (1024 ** 3), 2)
    mla_1m_gb = round(mla_bpt * ctx_1m / (1024 ** 3), 2)
    mha_1m_gb = round(mha_bpt * ctx_1m / (1024 ** 3), 2)

    mha_128k_batch = int(free_kv_gb // mha_128k_gb)
    gqa_128k_batch = int(free_kv_gb // gqa_128k_gb)
    mla_128k_batch = int(free_kv_gb // mla_128k_gb)
    compression_ratio = round(mha_bpt / mla_bpt, 2)

    return {
        "lab_id": "lab05_kv_cache_compression",
        "topic": "KV-Cache Compression, GQA, MLA, and Long-Context Memory",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "free_kv_hbm_gb": free_kv_gb,
            "mha_128k_gb_per_seq": mha_128k_gb,
            "gqa_128k_gb_per_seq": gqa_128k_gb,
            "mla_128k_gb_per_seq": mla_128k_gb,
            "mha_1m_gb_per_seq": mha_1m_gb,
            "mla_1m_gb_per_seq": mla_1m_gb,
            "mha_128k_max_batch": mha_128k_batch,
            "gqa_128k_max_batch": gqa_128k_batch,
            "mla_128k_max_batch": mla_128k_batch,
            "mla_vs_mha_compression_x": compression_ratio,
        },
        "takeaway": (
            f"At 128K tokens on an 80 GB GPU (48 GB free for KV), MHA needs {mha_128k_gb} GB/sequence (0 concurrent fits), "
            f"GQA fits {gqa_128k_batch} sequences ({gqa_128k_gb} GB), and MLA cuts KV cache {compression_ratio}x to "
            f"{mla_128k_gb} GB ({mla_128k_batch} concurrent sequences; 1M context fits in {mla_1m_gb} GB vs. {mha_1m_gb} GB)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
