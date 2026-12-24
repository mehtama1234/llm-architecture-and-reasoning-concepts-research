---
source_id: "frontier:rlvr-verifiable-rewards-and-test-time-compute-2026"
title: "RLVR, GRPO, Reasoning-From-Scratch, and Runaway Token Failure Modes (2026)"
authors: ["Sebastian Raschka", "Kirill Pokidov", "Shao et al.", "Snell et al."]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-10-25-sebastian-raschka-phd-167833858048.md"
  - "raw-material/uploaded/linkedin/2026-12-05-kirill-pokidov-769826271232.md"
  - "raw-material/uploaded/linkedin/2026-11-25-sebastian-raschka-phd-505784164352.md"
  - "https://arxiv.org/abs/2402.03300"
  - "https://arxiv.org/abs/2408.03314"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# RLVR, GRPO, and Test-Time Compute Scaling (2026)

## 1. Verifiable Rewards Over Human Preference Proxies (`[Published Paper / Practitioner Post]`)
- Group Relative Policy Optimization (GRPO, `arXiv:2402.03300`) and Reinforcement Learning with Verifiable Rewards (RLVR, `rlvrbook.com`, Dec 2026) grade rollouts with deterministic compilers, unit tests, or exact math checkers instead of learned reward models.
- Sebastian Raschka's Oct 2026 Reasoning-From-Scratch series (8 coding videos, 11 hours on a small Qwen3 base) builds evaluation, inference-time scaling, and RLVR training loops step by step.

## 2. Runaway Reasoning Failure Mode
- Test-time compute scaling (`arXiv:2408.03314`) improves accuracy only when search makes progress toward verification.
- On a 10-puzzle Sudoku test reported in Nov 2026, a looped reasoning model received **256,000 tokens per puzzle**; **6 of 10 puzzles ran out of tokens** after hours of compute while a plain constraint solver solved all 10 in seconds.
- **Design rule:** Pair test-time reasoning budgets with stuck-detection and deterministic tool handoff.
