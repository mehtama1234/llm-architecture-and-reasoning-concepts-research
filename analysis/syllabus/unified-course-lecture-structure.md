---
title: "Unified 8-Week Syllabus: Modern LLM Architecture, Post-Training, and Reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Unified 8-Week Syllabus: Modern LLM Architecture, Post-Training, and Reasoning

## Start Here: How Modern Language Models Think and Scale (In 5 Plain Steps)

You do not need prior training in neural networks or hardware engineering to follow this course.
Every modern Large Language Model (LLM) turns input text into predictions through five concrete engineering stages:

1. **Track token order across long text:** Positional encodings tag each word piece so attention layers measure exact distances up to 1 million tokens.
2. **Choose how weights run per token:** Dense models read every weight per token, sparse Mixture-of-Experts (MoE) models read only active slices, and looped transformers reuse middle layers multiple times.
3. **Compress memory for long conversations:** Key-Value (KV) caches store past context; Grouped-Query Attention (GQA) and Multi-Head Latent Attention (MLA) shrink that cache so GPUs do not run out of memory.
4. **Train with exact checks, not just human ratings:** Reinforcement Learning with Verifiable Rewards (RLVR) scores candidate reasoning traces with compilers, math checkers, and unit tests.
5. **Measure real wall-clock cost and catch failures:** Engineers measure total seconds and total compute per solved task, compare open-weight self-hosting against closed APIs, and cluster recurring failures automatically.

## 8-Week Module Breakdown

| Week | Module | Fundamental Limit | Pinned Frontier Source | Zero-GPU Lab |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [Looped Transformers and Weight-Reuse Depth Scaling](../../research/deep-surveys/looped-transformers-and-depth-reuse.md) | `waiting_or_movement` | `raw-material/frontier-sources/looped-transformers-and-depth-reuse-2026.md` | `labs/lab01_looped_transformers.py` |
| 2 | [Positional Embeddings from RoPE to 1M-Token Context](../../research/deep-surveys/positional-embeddings-rope-to-1m-context.md) | `boundary_constraint` | `raw-material/frontier-sources/positional-embeddings-rope-to-1m-context-2026.md` | `labs/lab02_positional_embeddings.py` |
| 3 | [Pre-Training Scaling Laws vs. RLVR Benchmark Inflection](../../research/deep-surveys/pretraining-scaling-vs-rlvr-inflection.md) | `incentive_or_proxy_gap` | `raw-material/frontier-sources/pretraining-scaling-vs-rlvr-inflection-2026.md` | `labs/lab03_pretraining_vs_rlvr.py` |
| 4 | [Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap](../../research/deep-surveys/dense-vs-moe-and-wall-clock-token-trap.md) | `waiting_or_movement` | `raw-material/frontier-sources/dense-vs-moe-and-wall-clock-token-trap-2026.md` | `labs/lab04_dense_vs_moe_latency.py` |
| 5 | [KV-Cache Compression, GQA, MLA, and Long-Context Memory](../../research/deep-surveys/kv-cache-compression-and-long-context-memory.md) | `waiting_or_movement` | `raw-material/frontier-sources/kv-cache-compression-and-long-context-memory-2026.md` | `labs/lab05_kv_cache_compression.py` |
| 6 | [RLVR Verifiable Rewards and Bounded Test-Time Compute](../../research/deep-surveys/rlvr-verifiable-rewards-and-test-time-compute.md) | `feedback_or_delay` | `raw-material/frontier-sources/rlvr-verifiable-rewards-and-test-time-compute-2026.md` | `labs/lab06_rlvr_and_test_time_budget.py` |
| 7 | [Open-Weight Frontier Lag and Self-Hosted Economics](../../research/deep-surveys/open-weight-lag-and-self-hosted-economics.md) | `sample_support` | `raw-material/frontier-sources/open-weight-lag-and-self-hosted-economics-2026.md` | `labs/lab07_open_weight_lag_economics.py` |
| 8 | [Automated Failure Analysis (AutoFA) and Harness Evaluation](../../research/deep-surveys/automated-failure-analysis-and-harness-eval.md) | `information` | `raw-material/frontier-sources/automated-failure-analysis-and-harness-eval-2026.md` | `labs/lab08_harness_eval_and_autofa.py` |
