# llm-architecture-and-reasoning-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 2

## Source: `analysis/survey/themes-and-3-lens-survey.md`

---
title: "LLM Architecture and Reasoning: 8 Thematic Pillars & 3-Lens Triangulation Survey"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# LLM Architecture and Reasoning: 8 Thematic Pillars and 3-Lens Survey

Each pillar triangulates **Academia**, **Industrial Labs**, and **Industry Production**, states the exact **Gap Diagnosis**, and maps to one of the six **Fundamental Limits**.

## Pillar 1: `looped-transformers-and-depth-reuse`
- **Course Anchor:** Week 1 — Looped Transformers and Weight-Reuse Depth Scaling (`raw-material/frontier-sources/looped-transformers-and-depth-reuse-2026.md`).
- **Academia Signal:** Universal Transformers (`1807.03819`) and Looped Transformers (`2311.12424`) showed weight reuse adds effective depth.
- **Industrial Lab Signal:** GLM-5.4 (78 layers -> 106 passes, +36% work/token) and Inkling 2 Mini (middle 12 layers x3) brought looping to production-scale weights.
- **Industry Production Signal:** Z.ai's 30B ablation saved total work on AIME25 (-16%) but spent 2%-11% more work on 4 of 5 benchmarks.
- **Gap Diagnosis:** Reporting raw tokens per answer hides per-token layer depth; budgets must track total layer work per correct answer.
- **Fundamental Limit:** `waiting_or_movement`

## Pillar 2: `positional-embeddings-rope-to-1m-context`
- **Course Anchor:** Week 2 — Positional Embeddings from RoPE to 1M-Token Context (`raw-material/frontier-sources/positional-embeddings-rope-to-1m-context-2026.md`).
- **Academia Signal:** RoPE (`2104.09864`) and YaRN (`2309.00071`) formalize relative rotation angles and frequency-band scaling past training length.
- **Industrial Lab Signal:** Meta Muse Glimmer 1.5 extended an identical <40B dense architecture to 1 million tokens in December 2026.
- **Industry Production Signal:** Long-context accuracy still degrades when attention weights dilute across hundreds of thousands of noisy distractor tokens.
- **Gap Diagnosis:** Nominal 1M-token window support does not guarantee uniform retrieval accuracy without long-context needle and multi-hop audits.
- **Fundamental Limit:** `boundary_constraint`

## Pillar 3: `pretraining-scaling-vs-rlvr-inflection`
- **Course Anchor:** Week 3 — Pre-Training Scaling Laws vs. RLVR Benchmark Inflection (`raw-material/frontier-sources/pretraining-scaling-vs-rlvr-inflection-2026.md`).
- **Academia Signal:** Chinchilla (`2203.15556`) established compute-optimal pre-training power laws tying loss to tokens and parameters.
- **Industrial Lab Signal:** DeepSeek-R1 (`2501.12948`) and post-GPT-4o RLVR runs bent composite benchmark curves sharply upward.
- **Industry Production Signal:** Raschka's Dec 2026 analysis shows pre-training loss still improves while post-4o reasoning burns 10x-50x more decode tokens.
- **Gap Diagnosis:** Without fixed-base stage ablations and token-normalized scoring, teams confuse test-time token burn with base model gains.
- **Fundamental Limit:** `incentive_or_proxy_gap`

## Pillar 4: `dense-vs-moe-and-wall-clock-token-trap`
- **Course Anchor:** Week 4 — Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap (`raw-material/frontier-sources/dense-vs-moe-and-wall-clock-token-trap-2026.md`).
- **Academia Signal:** Roofline modeling proves single-user autoregressive decode is strictly limited by memory bandwidth.
- **Industrial Lab Signal:** Sparse MoE (Qwen4 35B-A3B, 70.4 tok/s NVFP4) beats dense models (13.0 tok/s) on raw streaming speed; DFlash-2 and MTP add 2x-4x speculative speedup.
- **Industry Production Signal:** On 10 multi-step governance tasks, dense Muse Glimmer 1.5 (46 tok/s, 186k tok) beat Qwen4 (88 tok/s, 297k-354k tok) on both wall-clock time (2m37s vs 3m43s) and accuracy (9/10 vs 5/10).
- **Gap Diagnosis:** Optimizing raw tokens per second ignores verbosity; end-to-end wall-clock seconds per solved task decides user latency.
- **Fundamental Limit:** `waiting_or_movement`

## Pillar 5: `kv-cache-compression-and-long-context-memory`
- **Course Anchor:** Week 5 — KV-Cache Compression, GQA, MLA, and Long-Context Memory (`raw-material/frontier-sources/kv-cache-compression-and-long-context-memory-2026.md`).
- **Academia Signal:** GQA (`2305.13245`) and DeepSeek MLA (`2405.04434`) compress KV-cache memory by 8x-20x via shared heads and low-rank projections.
- **Industrial Lab Signal:** Frontier serving stacks pair MLA/GQA with paged attention and host n-gram table offloading.
- **Industry Production Signal:** Uncompressed 1M-token MHA caches overflow single-GPU HBM 

## Source: `analysis/syllabus/unified-course-lecture-structure.md`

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
