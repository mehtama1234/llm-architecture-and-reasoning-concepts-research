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
- **Industry Production Signal:** Uncompressed 1M-token MHA caches overflow single-GPU HBM immediately, while offloading active MoE experts over PCIe stalls decode.
- **Gap Diagnosis:** Long-context serving fails on KV memory capacity long before peak GPU compute utilization is reached.
- **Fundamental Limit:** `waiting_or_movement`

## Pillar 6: `rlvr-verifiable-rewards-and-test-time-compute`
- **Course Anchor:** Week 6 — RLVR Verifiable Rewards and Bounded Test-Time Compute (`raw-material/frontier-sources/rlvr-verifiable-rewards-and-test-time-compute-2026.md`).
- **Academia Signal:** GRPO (`2402.03300`) and test-time compute scaling (`2408.03314`) show verifiable rollouts outperform unverified chain-of-thought.
- **Industrial Lab Signal:** Raschka's Oct 2026 Qwen3 reasoning series and `rlvrbook.com` (Dec 2026) democratize verifiable reward training loops.
- **Industry Production Signal:** In Nov 2026 Sudoku stress tests, 6 of 10 puzzles burned all 256,000 tokens without solving what a plain solver finished in seconds.
- **Gap Diagnosis:** Unbounded reasoning loops waste hours of compute when models lack stuck detection and deterministic tool delegation.
- **Fundamental Limit:** `feedback_or_delay`

## Pillar 7: `open-weight-lag-and-self-hosted-economics`
- **Course Anchor:** Week 7 — Open-Weight Frontier Lag and Self-Hosted Economics (`raw-material/frontier-sources/open-weight-lag-and-self-hosted-economics-2026.md`).
- **Academia Signal:** Open-weight evaluations track benchmark parity across release dates using fixed Artificial Analysis Progress Index v1 scores.
- **Industrial Lab Signal:** Kimi K3.1 Pro (93 days lag) and Amazon Ergo (177 days lag) show flagship open weights stay 2 to 6 months behind closed labs.
- **Industry Production Signal:** Enterprises adopt open weights at a 3-to-6-month lag when self-hosted cost-per-task and data residency beat API pricing.
- **Gap Diagnosis:** Release-date lag charts ignore fixed-budget score-per-dollar and self-hosting compliance requirements.
- **Fundamental Limit:** `sample_support`

## Pillar 8: `automated-failure-analysis-and-harness-eval`
- **Course Anchor:** Week 8 — Automated Failure Analysis (AutoFA) and Harness Evaluation (`raw-material/frontier-sources/automated-failure-analysis-and-harness-eval-2026.md`).
- **Academia Signal:** Fixed-base stage ablations (Base -> SFT -> DPO -> RLVR -> Harness) isolate where real capability gains originate.
- **Industrial Lab Signal:** NVIDIA Research open-sourced AutoFA (Nov 30, 2026) to cluster recurring agent failure modes across large evaluation traces.
- **Industry Production Signal:** Enterprise workflows (healthcare, security governance) fail silently when evaluated only on clean public math/coding benchmarks.
- **Gap Diagnosis:** Manual log inspection misses systemic failure clusters; automated failure clustering and fixed-base controls are mandatory.
- **Fundamental Limit:** `information`

