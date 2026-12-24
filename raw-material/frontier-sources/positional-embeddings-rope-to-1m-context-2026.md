---
source_id: "frontier:positional-embeddings-rope-to-1m-context-2026"
title: "Positional Embeddings from Additive Vectors to RoPE, YaRN, and 1M-Token Context"
authors: ["Sebastian Raschka", "Su et al.", "Peng et al.", "Meta AI"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-15-sebastian-raschka-phd-201582661632.md"
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
  - "https://arxiv.org/abs/2104.09864"
  - "https://arxiv.org/abs/2309.00071"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Positional Embeddings from Additive Vectors to RoPE, YaRN, and 1M-Token Context

## 1. Mechanism Evolution (`[Published Paper / Practitioner Post]`)
- **Early Transformers / GPT:** Added learned or sinusoidal absolute position vectors directly to token embeddings, which degraded sharply past the maximum training length.
- **Rotary Position Embedding (RoPE, `arXiv:2104.09864`):** Rotates query and key pairs by position-dependent angles so attention dot products depend only on relative token distance.
- **YaRN (`arXiv:2309.00071`) and frequency scaling:** Rescales high-frequency and low-frequency rotation bands differently to extend context windows from 4K–8K to 128K and 1M tokens without erasing local syntax precision.
- **Late-2026 production anchor:** Meta Muse Glimmer 1.5 (Dec 2026) kept the exact Muse Glimmer 1.0 weight architecture while extending context length to **1 million tokens**.
