---
source_id: "frontier:looped-transformers-and-depth-reuse-2026"
title: "Looped Transformers and Weight-Reuse Depth Scaling (GLM-5.4, Inkling 2 Mini, Universal Transformers)"
authors: ["Sebastian Raschka", "Z.ai", "Thinking Machines Lab", "Dehghani et al.", "Yang et al."]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-25-sebastian-raschka-phd-505784164352.md"
  - "https://arxiv.org/abs/1807.03819"
  - "https://arxiv.org/abs/2311.12424"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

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
