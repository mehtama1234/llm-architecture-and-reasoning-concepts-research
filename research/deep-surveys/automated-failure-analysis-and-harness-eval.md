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
