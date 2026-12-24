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
