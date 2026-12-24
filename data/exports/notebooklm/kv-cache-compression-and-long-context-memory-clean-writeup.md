# Why do long conversations run out of GPU memory before compute maxes out? — Clean Companion Writeup

> **Domain:** `llm-architecture-and-reasoning-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does storing past key and value vectors exhaust GPU memory at 128K to 1M tokens, and how do GQA and Multi-Head Latent Attention restore concurrent batch capacity?

To avoid recomputing past words on every step, models save key and value tables in GPU memory. As prompts grow to hundreds of thousands of tokens, uncompressed tables grow larger than the chip itself. Sharing heads or compressing keys and values into a small latent vector shrinks memory over twenty times. That frees room to serve many users at once.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing uncompressed Multi-Head Attention (MHA) caches with Grouped-Query Attention (GQA) and low-rank Multi-Head Latent Attention (MLA) projections.
2. **Why it helps:** Compressing per-token KV storage by 8x to 28x keeps long-context sequences inside fast High-Bandwidth Memory (HBM), preventing out-of-memory failures and unlocking higher batch sizes.
3. **Why that matters:** Without KV compression, serving 128K to 1M token contexts forces batch size to zero or stalls on slow host-RAM offloading over PCIe.
4. **Simple picture:** Storing compact blueprints instead of full-scale wooden mockups lets one warehouse hold twenty-eight times as many active projects.
5. **What would disprove it:** Compute per-sequence KV bytes at 128K and 1M tokens on an 80 GB GPU with 48 GB free for KV across MHA, GQA, and MLA; if MHA fits equal concurrent sequences without OOM, compression is unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A shipping yard switches from storing empty open boxes to flat-packed boxes so five times as many orders fit on the loading dock.
- **Where it breaks:** Low-rank latent compression introduces projection compute overhead and requires absorbing projection matrices carefully during inference.

## 4. Active-Recall Transfer Check
- **Scenario:** A database server keeps full uncompressed video frames in RAM for every open session and crashes at 3 users despite 90% idle CPU.
- **Question:** *Why is CPU idle while sessions crash, and what architectural change fixes concurrency?*
- **Strong answer:** Diagnoses memory-capacity saturation from per-session state and prescribes compact latent or shared representations to multiply concurrent sessions.
- **Common misconception:** Recommends buying a faster CPU clock to fix a memory-capacity overflow.
