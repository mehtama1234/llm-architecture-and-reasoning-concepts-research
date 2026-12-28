# llm-architecture-and-reasoning-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 8

## Source: `research/deep-surveys/automated-failure-analysis-and-harness-eval.md`

---
title: "Deep Survey 08: Automated Failure Analysis (AutoFA) and Harness Evaluation"
slug: "automated-failure-analysis-and-harness-eval"
fundamental_limit: "information"
source: "raw-material/frontier-sources/automated-failure-analysis-and-harness-eval-2026.md"
source_sha256: "c9c563c11c10049450c7794f4bcba604376b3e36fd692aa3f04a5fa725f5038c"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 08: Automated Failure Analysis (AutoFA) and Harness Evaluation

> **Pinned Primary Brief:** `raw-material/frontier-sources/automated-failure-analysis-and-harness-eval-2026.md` (`sha256: c9c563c11c100494...`)
> **Deterministic Verification Lab:** `labs/lab08_harness_eval_and_autofa.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `information` governing **Automated Failure Analysis (AutoFA) and Harness Evaluation**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab08_harness_eval_and_autofa.py`.

## 2. Grounded Frontier Evidence
# Automated Failure Analysis and Agent Harness Engineering (2026)

## 1. NVIDIA AutoFA (`[Practitioner Post]`)
- Released open-source by NVIDIA Research (Nov 30, 2026), **AutoFA** automatically analyzes failed agent and model runs to cluster recurring root failure modes across large evaluation traces instead of relying on manual spot-checking.

## 2. Isolating Base Weights vs. Post-Training vs. Harness
- Without fixed-base controls (such as evaluating Base -> Supervised Fine-Tuning (SFT) -> Direct Preference Optimization (DPO) -> RLVR -> Agent Harness on the same checkpoint family), teams cannot tell whether gains came from weights, test-time token budgets, or prompt/tool harnesses.
- Unscored messy enterprise workflows (such as clinical or governance case files) degrade silently when evaluations track only public verifiable benchmarks.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `information`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab08_harness_eval_and_autofa.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/dense-vs-moe-and-wall-clock-token-trap.md`

---
title: "Deep Survey 04: Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap"
slug: "dense-vs-moe-and-wall-clock-token-trap"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/dense-vs-moe-and-wall-clock-token-trap-2026.md"
source_sha256: "0ad2dfb37cd52db4251cbf31623563bd00beef3ca2d9a2c5d1d226aa64000ce5"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 04: Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap

> **Pinned Primary Brief:** `raw-material/frontier-sources/dense-vs-moe-and-wall-clock-token-trap-2026.md` (`sha256: 0ad2dfb37cd52db4...`)
> **Deterministic Verification Lab:** `labs/lab04_dense_vs_moe_latency.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `waiting_or_movement` governing **Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab04_dense_vs_moe_latency.py`.

## 2. Grounded Frontier Evidence
# Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap (2026)

## 1. Bandwidth-Bound Decode Physics (`[Practitioner Post]`)
- Single-user local decode is memory-bandwidth-bound: dense models read every parameter per generated token, while sparse Mixture-of-Experts (MoE) models read only active experts.
- On DGX Spark NVFP4 single-user benchmarks: **13.0 tokens/second** on 27B dense (Qwen3.8-27B) versus **70.4 tokens/second** on 35B-A3B MoE.

## 2. The Verbosity Trap: Raw tok/s vs. Wall-Clock Time Per Answer
- Meta Muse Glimmer 1.5 (<40B dense, 1M context) streamed slower than Qwen4 35B-A3B MoE (~4x–4.6x slower in raw tok/s), yet Qwen4 emitted **~3.7x to 4x more output tokens** (278.7k vs. 74.5k on Artificial Analysis).
- On a 64 GB M5 Pro MacBook Pro across 10 multi-step security-governance SQL graph tasks:
  - **Qwen4 35B-A3B:** 88 tok/s, 89% reasoning tokens (297k–354k tok/answer), **5/10** accuracy in **3m 43s/task**.
  - **Muse Glimmer 1.5:** 46 tok/s, 54% reasoning tokens (186k/answer), **9/10** exact matches in **2m 37s/task**.
- **Speculative decoding narrows dense lag:** DFlash-2 (+3 GB memory) sped Muse up **2x–4x**; Multi-Token Prediction (MTP) lifted Qwen3.8-27B from **13.0 to 29.1 tok/s** and sped Qwen4 up **2x**.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `waiting_or_movement`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab04_dense_vs_moe_latency.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/kv-cache-compression-and-long-context-memory.md`

---
title: "Deep Survey 05: KV-Cache Compression, GQA, MLA, and Long-Context Memory"
slug: "kv-cache-compression-and-long-context-memory"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/kv-cache-compression-and-long-context-memory-2026.md"
source_sha256: "5d1c4f35c542309c3e8d1f72a240693e9c50e02ab4d3686d41c7d7ac8b59cada"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 05: KV-Cache Compression, GQA, MLA, and Long-Context Memory

> **Pinned Primary Brief:** `raw-material/frontier-sources/kv-cache-compression-and-long-context-memory-2026.md` (`sha256: 5d1c4f35c542309c...`)
> **Deterministic Verification Lab:** `labs/lab05_kv_cache_compression.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `waiting_or_movement` governing **KV-Cache Compression, GQA, MLA, and Long-Context Memory**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab05_kv_cache_compression.py`.

## 2. Grounded Frontier Evidence
# KV-Cache Compression and Long-Context Memory Budgets (2026)

## 1. Physical Memory Wall (`[Published Paper]`)
- Standard Multi-Head Attention (MHA) stores full key and value vectors for every head, layer, and token in the prompt, causing Key-Value (KV) cache memory to grow linearly with sequence length and batch size.
- At 128K to 1M tokens, uncompressed MHA KV caches exceed single-accelerator High-Bandwidth Memory (HBM), capping concurrent batch size at 1 or triggering Out-Of-Memory (OOM) failure.

## 2. Compression Mechanisms
- **Grouped-Query Attention (GQA, `arXiv:2305.13245`):** Shares key-value heads across groups of query heads (e.g., 8:1 reduction in KV bytes).
- **Multi-Head Latent Attention (MLA, `arXiv:2405.04434`):** Projects keys and values into a low-rank latent vector before caching, cutting KV memory by 10x–20x while preserving expressivity.
- **Offloading trade-off (`[Practitioner Post]`):** Offloading n-gram lookup tables to host RAM preserves local serving speed, whereas offloading active MoE experts over PCIe collapses throughput.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `waiting_or_movement`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab05_kv_cache_compression.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/looped-transformers-and-depth-reuse.md`

---
title: "Deep Survey 01: Looped Transformers and Weight-Reuse Depth Scaling"
slug: "looped-transformers-and-depth-reuse"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/looped-transformers-and-depth-reuse-2026.md"
source_sha256: "889f97f52643fedc83d7efc6a945329cfd207e3687fc9fee6c5ac716482bd98f"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 01: Looped Transformers and Weight-Reuse Depth Scaling

> **Pinned Primary Brief:** `raw-material/frontier-sources/looped-transformers-and-depth-reuse-2026.md` (`sha256: 889f97f52643fedc...`)
> **Deterministic Verification Lab:** `labs/lab01_looped_transformers.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `waiting_or_movement` governing **Looped Transformers and Weight-Reuse Depth Scaling**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab01_looped_transformers.py`.

## 2. Grounded Frontier Evidence
# Looped Transformers and Weight-Reuse Depth Scaling (2026)

## 1. Core Mechanism
A looped transformer runs a subset (or all) of its decoder layers more than once before predicting the next token, reusing the exact same weights on each pass to refine intermediate activations without storing additional parameter weights.

## 2. Verified 2026 Architectures (`[Practitioner Post]`)
- **GLM-5.4 (Nov 2026):** Contains 78 decoder layers and runs its middle 28 layers twice, yielding **106 layer applications per token** (roughly **+36% more layer work per token** from 78 layers of stored weights).
- **Inkling 2 Mini (Thinking Machines Lab, Nov 2026):** Runs its middle 12 layers three times per token.
- **Gallery count:** Sebastian Raschka counts 5 looped transformers in his 2026 Large Language Model (LLM) Architecture Gallery.

## 3. Controlled 30B Ablation and Accounting Trap
- Z.ai compared a looped and unlooped 30-billion-parameter (30B) model with identical parameters and ~10% more training compute for the loop:
  - On **MMLU-Pro**, the looped model emitted **14.9% fewer tokens** for **+3.4 points**, spending ~10% more total layer work per correct answer.
  - On **AIME25**, it emitted **2% fewer tokens**, gained **+11.3 points**, and spent **~16% less total work per correct answer**.
- Across 5 benchmarks, looping saved total work per correct answer on 1 task and spent 2% to 11% more on the other 4.
- **Key lesson:** Tokens per answer are no longer equal units across models; teams must budget looped models by **total layer work per correct answer**.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `waiting_or_movement`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab01_looped_transformers.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/open-weight-lag-and-self-hosted-economics.md`

---
title: "Deep Survey 07: Open-Weight Frontier Lag and Self-Hosted Economics"
slug: "open-weight-lag-and-self-hosted-economics"
fundamental_limit: "sample_support"
source: "raw-material/frontier-sources/open-weight-lag-and-self-hosted-economics-2026.md"
source_sha256: "d157140e3ab19a4619767c9605272666a72a0eaf0b6dae94e8f998fa69f2d93f"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 07: Open-Weight Frontier Lag and Self-Hosted Economics

> **Pinned Primary Brief:** `raw-material/frontier-sources/open-weight-lag-and-self-hosted-economics-2026.md` (`sha256: d157140e3ab19a46...`)
> **Deterministic Verification Lab:** `labs/lab07_open_weight_lag_economics.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `sample_support` governing **Open-Weight Frontier Lag and Self-Hosted Economics**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab07_open_weight_lag_economics.py`.

## 2. Grounded Frontier Evidence
# Open-Weight Frontier Lag and Self-Hosted Economics (2026)

## 1. Measured 2.5-Year Lag (`[Practitioner Post]`)
- Measuring each open-weight model on its public release date against the earliest proprietary model matching its Artificial Analysis Progress Index v1 score:
  - **Llama 3.1 405B:** 71 days behind frontier.
  - **DeepSeek-R1:** 130 days behind frontier.
  - **Kimi K3:** 95 days behind frontier.
  - **Kimi K3.1 Pro:** 93 days (~3 months) behind frontier (up from 64 days at Nov 4 launch).
  - **Amazon Ergo (US open-weight leader):** 175–177 days (~6 months) behind frontier.
- Across 2.5 years, flagship open-weight releases consistently sit **2 to 6 months** behind the proprietary frontier, with a ~3-month gap between Chinese and US open-weight leaders as of December 2026.

## 2. Production Decision Boundary
- Enterprises choose self-hosted open weights when fixed-budget score-per-dollar, strict data residency, and predictable latency outweigh a 3-to-6-month peak benchmark lag.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `sample_support`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab07_open_weight_lag_economics.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/positional-embeddings-rope-to-1m-context.md`

---
title: "Deep Survey 02: Positional Embeddings from RoPE to 1M-Token Context"
slug: "positional-embeddings-rope-to-1m-context"
fundamental_limit: "boundary_constraint"
source: "raw-material/frontier-sources/positional-embeddings-rope-to-1m-context-2026.md"
source_sha256: "b08d0b3b228bc0ba9894c86e9fa11c167506b013eaeecaed93f7133f37f35b60"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 02: Positional Embeddings from RoPE to 1M-Token Context

> **Pinned Primary Brief:** `raw-material/frontier-sources/positional-embeddings-rope-to-1m-context-2026.md` (`sha256: b08d0b3b228bc0ba...`)
> **Deterministic Verification Lab:** `labs/lab02_positional_embeddings.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `boundary_constraint` governing **Positional Embeddings from RoPE to 1M-Token Context**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab02_positional_embeddings.py`.

## 2. Grounded Frontier Evidence
# Positional Embeddings from Additive Vectors to RoPE, YaRN, and 1M-Token Context

## 1. Mechanism Evolution (`[Published Paper / Practitioner Post]`)
- **Early Transformers / GPT:** Added learned or sinusoidal absolute position vectors directly to token embeddings, which degraded sharply past the maximum training length.
- **Rotary Position Embedding (RoPE, `arXiv:2104.09864`):** Rotates query and key pairs by position-dependent angles so attention dot products depend only on relative token distance.
- **YaRN (`arXiv:2309.00071`) and frequency scaling:** Rescales high-frequency and low-frequency rotation bands differently to extend context windows from 4K–8K to 128K and 1M tokens without erasing local syntax precision.
- **Late-2026 production anchor:** Meta Muse Glimmer 1.5 (Dec 2026) kept the exact Muse Glimmer 1.0 weight architecture while extending context length to **1 million tokens**.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `boundary_constraint`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab02_positional_embeddings.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/pretraining-scaling-vs-rlvr-inflection.md`

---
title: "Deep Survey 03: Pre-Training Scaling Laws vs. RLVR Benchmark Inflection"
slug: "pretraining-scaling-vs-rlvr-inflection"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/pretraining-scaling-vs-rlvr-inflection-2026.md"
source_sha256: "37e7c9e1f62b7b5e69f92dbbc0f7346db69084a68d14bd1de8f721fb448f6383"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 03: Pre-Training Scaling Laws vs. RLVR Benchmark Inflection

> **Pinned Primary Brief:** `raw-material/frontier-sources/pretraining-scaling-vs-rlvr-inflection-2026.md` (`sha256: 37e7c9e1f62b7b5e...`)
> **Deterministic Verification Lab:** `labs/lab03_pretraining_vs_rlvr.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `incentive_or_proxy_gap` governing **Pre-Training Scaling Laws vs. RLVR Benchmark Inflection**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab03_pretraining_vs_rlvr.py`.

## 2. Grounded Frontier Evidence
# Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Inflection (2026)

## 1. Pre-Training Is Still Not Plateauing (`[Practitioner Post]`)
- Sebastian Raschka (Nov 23 and Dec 9, 2026) compared base-model held-out code log-perplexity against Artificial Analysis Progress Index scores (MMLU-Pro, AIME 2024, LiveCodeBench).
- Base pre-training loss continues improving steadily, establishing the knowledge and representation floor required by downstream post-training.

## 2. The Post-GPT-4o RLVR Inflection and Confounders
- After GPT-4o, composite benchmark scores rose sharply faster than base log-perplexity alone predicted, coinciding with Reinforcement Learning with Verifiable Rewards (RLVR).
- **Two methodological confounders:**
  1. **Inference-time token inflation:** Post-4o reasoning models often burn **10x to 50x more decode tokens per problem**, while pre-training loss is measured per single token.
  2. **Verifiable-task skew:** RLVR accelerates scored math and coding benchmarks faster than messy, unscored enterprise workflows unless fixed-base stage ablations (Base -> SFT -> DPO -> RLVR) isolate each contribution.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `incentive_or_proxy_gap`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab03_pretraining_vs_rlvr.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.

## Source: `research/deep-surveys/rlvr-verifiable-rewards-and-test-time-compute.md`

---
title: "Deep Survey 06: RLVR Verifiable Rewards and Bounded Test-Time Compute"
slug: "rlvr-verifiable-rewards-and-test-time-compute"
fundamental_limit: "feedback_or_delay"
source: "raw-material/frontier-sources/rlvr-verifiable-rewards-and-test-time-compute-2026.md"
source_sha256: "79fa0abeb7ae70ebee156e524bef9204a6eb99aa71b2418425b670621566e03e"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 06: RLVR Verifiable Rewards and Bounded Test-Time Compute

> **Pinned Primary Brief:** `raw-material/frontier-sources/rlvr-verifiable-rewards-and-test-time-compute-2026.md` (`sha256: 79fa0abeb7ae70eb...`)
> **Deterministic Verification Lab:** `labs/lab06_rlvr_and_test_time_budget.py`

## 1. Plain-English Mechanism Summary
This module isolates the physical and mathematical limit `feedback_or_delay` governing **RLVR Verifiable Rewards and Bounded Test-Time Compute**.
Every quantitative claim below traces directly to the pinned frontier brief or the deterministic Zero-GPU Python simulation in `labs/lab06_rlvr_and_test_time_budget.py`.

## 2. Grounded Frontier Evidence
# RLVR, GRPO, and Test-Time Compute Scaling (2026)

## 1. Verifiable Rewards Over Human Preference Proxies (`[Published Paper / Practitioner Post]`)
- Group Relative Policy Optimization (GRPO, `arXiv:2402.03300`) and Reinforcement Learning with Verifiable Rewards (RLVR, `rlvrbook.com`, Dec 2026) grade rollouts with deterministic compilers, unit tests, or exact math checkers instead of learned reward models.
- Sebastian Raschka's Oct 2026 Reasoning-From-Scratch series (8 coding videos, 11 hours on a small Qwen3 base) builds evaluation, inference-time scaling, and RLVR training loops step by step.

## 2. Runaway Reasoning Failure Mode
- Test-time compute scaling (`arXiv:2408.03314`) improves accuracy only when search makes progress toward verification.
- On a 10-puzzle Sudoku test reported in Nov 2026, a looped reasoning model received **256,000 tokens per puzzle**; **6 of 10 puzzles ran out of tokens** after hours of compute while a plain constraint solver solved all 10 in seconds.
- **Design rule:** Pair test-time reasoning budgets with stuck-detection and deterministic tool handoff.

## 3. First-Principles Failure Analysis and Disproof Condition
- **Primary structural limit:** `feedback_or_delay`
- **Operational risk:** Optimizing a single surface metric (such as raw tokens per second, nominal context length, or unnormalized benchmark scores) hides the true bottleneck until production deployment.
- **Disproof check:** Execute `python3 labs/lab06_rlvr_and_test_time_budget.py` and compare baseline against the constrained intervention under matched hardware, memory, and accuracy targets.
