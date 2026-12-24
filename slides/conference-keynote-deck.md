# Modern LLM Architecture, Post-Training, and Reasoning — 16-Slide Keynote Deck

## Slide 01: Modern LLM Architecture, Post-Training, and Reasoning
*First-Principles Course · 66 SHA-256 Pinned Sources · 8 Verified Zero-GPU Labs*

Welcome to the 16-slide first-principles briefing on modern LLM architectures, post-training, and local-to-cluster reasoning economics.

## Slide 02: Start Here: How Modern Language Models Scale (In 5 Plain Steps)
*Zero Prior Background Required*

These five steps capture the entire physical and mathematical stack from token positions to production governance.

## Slide 03: Looped Transformers: Work Per Correct Answer vs. Weight Savings
*Week 1 · waiting_or_movement*

Always budget looped transformers in total layer passes per correct answer, not raw tokens.

## Slide 04: Visual Mechanism: Looped Weight Reuse vs. Linear Stack
*Plate 1 · Bespoke 2.5D Architecture*

Plate 1 contrasts a tall unique-weight stack against a compact looped stack reusing middle layers.

## Slide 05: Positional Embeddings: From RoPE to 1M-Token Context
*Week 2 · boundary_constraint*

Band-split frequency scaling preserves local syntax while extending context 128x past an 8K training window.

## Slide 06: Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Inflection
*Week 3 · incentive_or_proxy_gap*

Always normalize reasoning benchmarks by decode tokens and test on unscored enterprise files.

## Slide 07: Dense vs. Sparse MoE: The Tokens-Per-Second Trap
*Week 4 · waiting_or_movement*

Wall-clock seconds per solved task beats raw streaming tokens per second.

## Slide 08: Visual Mechanism: Monolithic Dense vs. Routed Sparse MoE
*Plate 2 · Bespoke 2.5D Architecture*

Plate 2 contrasts dense full-weight reads against selective sparse expert routing.

## Slide 09: KV-Cache Compression: GQA and Multi-Head Latent Attention
*Week 5 · waiting_or_movement*

Memory capacity caps long-context batch size long before compute saturates.

## Slide 10: RLVR Verifiable Rewards and Stopping 256K Runaway Loops
*Week 6 · feedback_or_delay*

Pair test-time compute budgets with stuck detectors and deterministic tool delegation.

## Slide 11: Visual Mechanism: Verifiable RLVR Inspection Gates
*Plate 3 · Bespoke 2.5D Architecture*

Plate 3 illustrates isolated deterministic inspection gates returning verified traces and ejecting failures.

## Slide 12: Open-Weight 2–6 Month Lag and Utilization Breakeven
*Week 7 · sample_support*

Route steady high-utilization workloads to open weights and spiky edge cases to APIs.

## Slide 13: Automated Failure Analysis (AutoFA) & Fixed-Base Attribution
*Week 8 · information*

Never ship production agents on 15-log manual spot-checks.

## Slide 14: All 8 Deterministic Zero-GPU Labs (8/8 Passing)
*Verification Ledger · data/exports/lab-verification-results.json*

Every claim in this course is reproduced deterministically on a standard CPU.

## Slide 15: Next 3–5 Years (2027–2031) & Commercial Opportunities
*[3-5 Year Outlook]*

Over the next 5 years, verification, memory compression, and runtime budgeting capture durable enterprise value.

## Slide 16: Five Disproof Tests Before Deploying Any Reasoning Model
*Closing Verification Gate · Draft Awaiting Meaning Review*

Run these five disproof tests before moving any LLM architecture or reasoning loop into production.
