---
source_id: "frontier:dense-vs-moe-and-wall-clock-token-trap-2026"
title: "Dense vs. Sparse MoE Local Serving, Speculative Decoding, and the Tokens-Per-Second Trap (2026)"
authors: ["Sebastian Raschka", "Meta AI", "Qwen Team", "Surogate Benchmarks"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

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
