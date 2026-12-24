---
source_id: "frontier:kv-cache-compression-and-long-context-memory-2026"
title: "KV-Cache Memory Explosion, GQA, Multi-Head Latent Attention (MLA), and Offloading (2026)"
authors: ["Ainslie et al.", "DeepSeek-AI", "Sebastian Raschka"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
  - "https://arxiv.org/abs/2305.13245"
  - "https://arxiv.org/abs/2405.04434"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# KV-Cache Compression and Long-Context Memory Budgets (2026)

## 1. Physical Memory Wall (`[Published Paper]`)
- Standard Multi-Head Attention (MHA) stores full key and value vectors for every head, layer, and token in the prompt, causing Key-Value (KV) cache memory to grow linearly with sequence length and batch size.
- At 128K to 1M tokens, uncompressed MHA KV caches exceed single-accelerator High-Bandwidth Memory (HBM), capping concurrent batch size at 1 or triggering Out-Of-Memory (OOM) failure.

## 2. Compression Mechanisms
- **Grouped-Query Attention (GQA, `arXiv:2305.13245`):** Shares key-value heads across groups of query heads (e.g., 8:1 reduction in KV bytes).
- **Multi-Head Latent Attention (MLA, `arXiv:2405.04434`):** Projects keys and values into a low-rank latent vector before caching, cutting KV memory by 10x–20x while preserving expressivity.
- **Offloading trade-off (`[Practitioner Post]`):** Offloading n-gram lookup tables to host RAM preserves local serving speed, whereas offloading active MoE experts over PCIe collapses throughput.
