# Modern LLM Architecture, Post-Training, and Reasoning: First-Principles Course

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> Every brief, lab, and deck remains in draft state until a human completes Meaning Review.

This repository is a unified 8-week first-principles course on modern Large Language Model (LLM) architectures, long-context memory, Reinforcement Learning with Verifiable Rewards (RLVR), local serving economics, and automated failure analysis.
It anchors on **58 SHA-256-pinned LinkedIn posts** (Sebastian Raschka's 2026 Architecture Gallery & Reasoning-From-Scratch series, RLVR, and NVIDIA AutoFA) plus **8 frontier paper briefs** (`66` total pinned primary sources).

---

## Start Here: How Modern Language Models Think and Scale (In 5 Plain Steps)

You do not need prior training in neural networks or hardware engineering to use this course.
Every modern language model turns prompts into verified answers through five concrete mechanisms:

1. **Track word order up to 1M tokens:** Rotary Position Embedding (RoPE) and YaRN band scaling keep relative token distances sharp far beyond training length.
2. **Choose weight execution per token:** Dense models read all weights per token, Mixture-of-Experts (MoE) models read active slices, and looped transformers reuse middle layers multiple times.
3. **Compress long-context memory:** Grouped-Query Attention (GQA) and Multi-Head Latent Attention (MLA) cut Key-Value (KV) cache memory up to 28x so GPUs hold concurrent sessions.
4. **Train with exact checkers and halt stuck loops:** RLVR scores candidate reasoning with compilers or math checkers, while stuck cutoffs hand runaway chains to deterministic solvers.
5. **Measure wall-clock time and cluster every failure:** Teams measure total seconds per solved task, compare open-weight utilization breakeven against APIs, and cluster all failed traces with AutoFA.

---

## Bespoke 2.5D Architectural Plates

![Looped Transformer weight reuse vs deep stack](whitepaper/assets/llm_looped_transformer_25d.jpg)
![Dense vs Sparse MoE routing and speculative decoding](whitepaper/assets/llm_dense_vs_moe_25d.jpg)
![RLVR verifiable inspection gates and failure chutes](whitepaper/assets/llm_rlvr_verifier_25d.jpg)

---

## Interactive Course Surfaces and Deliverables

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course Portal | [`site/index.html`](site/index.html) | 5-step primer, filterable 8-module explorer, lab table, and 2.5D gallery |
| Big-Picture Whitepaper (Web) | [`site/whitepaper.html`](site/whitepaper.html) | Full synthesis, SVG charts, and 2027–2031 Commercial Opportunities |
| Big-Picture Whitepaper (MD) | [`whitepaper/llm-architecture-and-reasoning-big-picture-whitepaper.md`](whitepaper/llm-architecture-and-reasoning-big-picture-whitepaper.md) | Plain-English markdown edition |
| 16-Slide Keynote Deck (Web) | [`site/deck.html`](site/deck.html) | Browser-ready 16-slide deck with keyboard nav, speaker notes, overview grid, and PDF print |
| 16-Slide Keynote Deck (MD) | [`slides/conference-keynote-deck.md`](slides/conference-keynote-deck.md) | Slide script and speaker notes |
| Active Learning Workbench | [`site/learn.html`](site/learn.html) | Interactive 5-Rung Why-Ladders, 3-Layer MML briefs, and transfer quizzes |
| Unified 8-Week Syllabus | [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md) | Week-by-week reading and lab map |
| 3-Lens Research Survey | [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) | Academia, industrial lab, and industry deployment comparison |
| 24 NotebookLM Podcast Kits | [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) | 8 clean writeups, 8 source packs, and 8 podcast prompts |

---

## Verified Zero-GPU Python Labs (`lab01`–`lab08`)

Run all eight deterministic simulations on any standard Central Processing Unit (CPU):

```bash
python3 labs/run_all_labs.py
```

| Lab Script | Fundamental Limit | Baseline | Verified Intervention | Key Gain |
| :--- | :--- | :--- | :--- | :--- |
| [`labs/lab01_looped_transformers.py`](labs/lab01_looped_transformers.py) | `waiting_or_movement` | 106 unique layers (0% weight saved); MMLU-Pro +10.43% work/correct | 78 weights -> 106 passes: 26.42% weight memory saved; AIME25 -7.8% work/correct | **26.42% weight saved; task-dependent work/correct** |
| [`labs/lab02_positional_embeddings.py`](labs/lab02_positional_embeddings.py) | `boundary_constraint` | Unscaled RoPE at 1M tokens: 0.0032 fidelity (abs: 0.05) | YaRN band scaling at 1M tokens: 0.715 fidelity (128K: 0.8347) | **223.44x higher 1M-token attention fidelity** |
| [`labs/lab03_pretraining_vs_rlvr.py`](labs/lab03_pretraining_vs_rlvr.py) | `incentive_or_proxy_gap` | Base v1 verifiable 52.0; unscored lift +12.35 pts | Base v2 + RLVR + 25x tokens: 85.76 (+33.76 pts verifiable) | **2.73x verifiable-to-unscored proxy skew** |
| [`labs/lab04_dense_vs_moe_latency.py`](labs/lab04_dense_vs_moe_latency.py) | `waiting_or_movement` | MoE 90.0 tok/s (4.22x raw) but 6,882 tok -> 76.47s (spec: 38.23s) | Dense 21.33 tok/s, 1,860 tok -> 87.2s; with 2.5x DFlash-2 -> 34.88s | **8.76% faster wall-clock with concise dense + spec** |
| [`labs/lab05_kv_cache_compression.py`](labs/lab05_kv_cache_compression.py) | `waiting_or_movement` | MHA at 128K: 256.0 GB/seq (0 fit in 48 GB free HBM) | GQA: 32.0 GB (1 fit); MLA: 9.0 GB (5 fit; 1M fits in 72.0 GB) | **28.44x KV memory compression** |
| [`labs/lab06_rlvr_and_test_time_budget.py`](labs/lab06_rlvr_and_test_time_budget.py) | `feedback_or_delay` | Unbounded 256K cap: 39/100 solved, 158,134.9 mean tokens | 12K stuck cutoff + solver handoff: 100/100 solved, 9,416.9 mean tokens | **16.79x less token compute; 100% solved** |
| [`labs/lab07_open_weight_lag_economics.py`](labs/lab07_open_weight_lag_economics.py) | `sample_support` | 5% GPU utilization: $55.56/1M tokens vs. $10/1M API | 45% util: $6.17/1M ($17,520 vs. $28,382.40/mo); breakeven 27.78% | **38.27% monthly savings above 27.78% util** |
| [`labs/lab08_harness_eval_and_autofa.py`](labs/lab08_harness_eval_and_autofa.py) | `information` | Manual 15-log spot check: 5/6 causes, 1/2 rare clusters | AutoFA over 500 traces: 6/6 causes, 2/2 rare; harness = 27.33% of gain | **100% rare-cluster recovery + stage attribution** |

---

## 66 SHA-256 Pinned Primary Sources

- **8 Frontier Paper Briefs:** [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json)
- **58 Mined LinkedIn Posts (Sebastian Raschka & RLVR/AutoFA):** [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json)
