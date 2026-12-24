---
source_id: "frontier:pretraining-scaling-vs-rlvr-inflection-2026"
title: "Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Benchmark Inflection (2026)"
authors: ["Sebastian Raschka", "Hoffmann et al.", "DeepSeek-AI"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-23-sebastian-raschka-phd-613363310592.md"
  - "raw-material/uploaded/linkedin/2026-12-09-sebastian-raschka-phd-741757841408.md"
  - "https://arxiv.org/abs/2203.15556"
  - "https://arxiv.org/abs/2501.12948"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Inflection (2026)

## 1. Pre-Training Is Still Not Plateauing (`[Practitioner Post]`)
- Sebastian Raschka (Nov 23 and Dec 9, 2026) compared base-model held-out code log-perplexity against Artificial Analysis Progress Index scores (MMLU-Pro, AIME 2024, LiveCodeBench).
- Base pre-training loss continues improving steadily, establishing the knowledge and representation floor required by downstream post-training.

## 2. The Post-GPT-4o RLVR Inflection and Confounders
- After GPT-4o, composite benchmark scores rose sharply faster than base log-perplexity alone predicted, coinciding with Reinforcement Learning with Verifiable Rewards (RLVR).
- **Two methodological confounders:**
  1. **Inference-time token inflation:** Post-4o reasoning models often burn **10x to 50x more decode tokens per problem**, while pre-training loss is measured per single token.
  2. **Verifiable-task skew:** RLVR accelerates scored math and coding benchmarks faster than messy, unscored enterprise workflows unless fixed-base stage ablations (Base -> SFT -> DPO -> RLVR) isolate each contribution.
