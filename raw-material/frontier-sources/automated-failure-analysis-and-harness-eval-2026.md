---
source_id: "frontier:automated-failure-analysis-and-harness-eval-2026"
title: "Automated Failure Analysis (NVIDIA AutoFA), Stage Ablations, and Agent Harness Engineering (2026)"
authors: ["Seph Mard (NVIDIA Research)", "Sebastian Raschka"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-30-seph-mard-334986104833.md"
  - "raw-material/uploaded/linkedin/2026-11-23-sebastian-raschka-phd-613363310592.md"
  - "raw-material/uploaded/linkedin/2026-12-09-sebastian-raschka-phd-741757841408.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Automated Failure Analysis and Agent Harness Engineering (2026)

## 1. NVIDIA AutoFA (`[Practitioner Post]`)
- Released open-source by NVIDIA Research (Nov 30, 2026), **AutoFA** automatically analyzes failed agent and model runs to cluster recurring root failure modes across large evaluation traces instead of relying on manual spot-checking.

## 2. Isolating Base Weights vs. Post-Training vs. Harness
- Without fixed-base controls (such as evaluating Base -> Supervised Fine-Tuning (SFT) -> Direct Preference Optimization (DPO) -> RLVR -> Agent Harness on the same checkpoint family), teams cannot tell whether gains came from weights, test-time token budgets, or prompt/tool harnesses.
- Unscored messy enterprise workflows (such as clinical or governance case files) degrade silently when evaluations track only public verifiable benchmarks.
