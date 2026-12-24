# llm-architecture-and-reasoning-concepts-research — Why does reading fifteen failed logs miss the real reason an AI agent breaks?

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

---

# Why does reading fifteen failed logs miss the real reason an AI agent breaks?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** trace, cluster, rare, stage, harness

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How does automated failure clustering (AutoFA) paired with fixed-base stage attribution expose hidden failure modes and separate weight gains from harness gains?

When an AI agent fails five hundred times, reading fifteen random logs catches common errors but misses rarer failure groups that cause outages. Automated failure analysis scans every failed trace and groups matching root causes together. Running fixed-base checks across base weights, post-training, and tool harnesses shows which layer actually drove each improvement.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Replacing manual log spot-checking with automated failure-mode clustering (NVIDIA AutoFA) and fixed-base stage attribution (Base -> SFT -> RLVR -> Harness).
2. **Why it helps:** Full-trace clustering eliminates sampling blind spots across rare root causes, while stage attribution prevents teams from mistaking prompt or tool-harness fixes for weight improvements.
3. **Why that matters:** Production agents fail silently on messy domain workflows when teams rely on small manual spot-checks and unattributed aggregate scores.
4. **Simple picture:** Sorting all five hundred returned parts into defect bins by root cause reveals a rare cracked gasket that checking fifteen random returns would miss.
5. **What would disprove it:** Compare 15-trace manual sampling against automated full-trace clustering on 500 failed runs containing 6 unequal root-cause groups; if manual sampling finds all rare clusters reliably, automated clustering adds no coverage.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An airline safety team categorizes every flight-data anomaly across the whole fleet instead of reading ten random pilot reports.
- **Where the analogy breaks:** Automated LLM-assisted failure clustering can still mislabel novel failure modes if its taxonomy schema is never audited by domain engineers.
- **Boundary / counterexample:** Failure clustering only sees defects that are logged and flagged as failures; silent factual errors without automated checks remain invisible.
- **Transfer puzzle:** A support-automation team spot-checks 10 failed tickets a week and misses a 5% billing-currency bug that costs thousands daily. *Why did manual spot-checking miss the bug, and what pipeline catches it on day one?*
  - *Strong answer:* Explains small-sample blind spots on 5% failure clusters and prescribes automated full-trace clustering plus regression gates.
  - *Common misconception:* Assumes retraining the base model on more general text will eliminate an unlogged currency-tool bug.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Automated Failure Analysis (AutoFA)** (software pipeline that scans all failed agent traces to cluster recurring root causes automatically), **Fixed-Base Stage Attribution** (scoring base, SFT, RLVR, and harness layers on one shared base model to isolate where each gain came from)
- **Source:** `research/deep-surveys/automated-failure-analysis-and-harness-eval.md` (SHA-256: `1427ca74bda85124…`)
- **What proof does not establish:** Does not prove that automated clustering replaces human root-cause verification on novel security incidents.
