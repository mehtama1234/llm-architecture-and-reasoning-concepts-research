# Why do long conversations run out of GPU memory before compute maxes out?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cache, head, compress, batch, overflow

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does storing past key and value vectors exhaust GPU memory at 128K to 1M tokens, and how do GQA and Multi-Head Latent Attention restore concurrent batch capacity?

To avoid recomputing past words on every step, models save key and value tables in GPU memory. As prompts grow to hundreds of thousands of tokens, uncompressed tables grow larger than the chip itself. Sharing heads or compressing keys and values into a small latent vector shrinks memory over twenty times. That frees room to serve many users at once.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Replacing uncompressed Multi-Head Attention (MHA) caches with Grouped-Query Attention (GQA) and low-rank Multi-Head Latent Attention (MLA) projections.
2. **Why it helps:** Compressing per-token KV storage by 8x to 28x keeps long-context sequences inside fast High-Bandwidth Memory (HBM), preventing out-of-memory failures and unlocking higher batch sizes.
3. **Why that matters:** Without KV compression, serving 128K to 1M token contexts forces batch size to zero or stalls on slow host-RAM offloading over PCIe.
4. **Simple picture:** Storing compact blueprints instead of full-scale wooden mockups lets one warehouse hold twenty-eight times as many active projects.
5. **What would disprove it:** Compute per-sequence KV bytes at 128K and 1M tokens on an 80 GB GPU with 48 GB free for KV across MHA, GQA, and MLA; if MHA fits equal concurrent sequences without OOM, compression is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A shipping yard switches from storing empty open boxes to flat-packed boxes so five times as many orders fit on the loading dock.
- **Where the analogy breaks:** Low-rank latent compression introduces projection compute overhead and requires absorbing projection matrices carefully during inference.
- **Boundary / counterexample:** Extreme latent compression or aggressive KV quantization can degrade exact needle retrieval if the rank drops below the task's information density.
- **Transfer puzzle:** A database server keeps full uncompressed video frames in RAM for every open session and crashes at 3 users despite 90% idle CPU. *Why is CPU idle while sessions crash, and what architectural change fixes concurrency?*
  - *Strong answer:* Diagnoses memory-capacity saturation from per-session state and prescribes compact latent or shared representations to multiply concurrent sessions.
  - *Common misconception:* Recommends buying a faster CPU clock to fix a memory-capacity overflow.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Grouped-Query Attention (GQA)** (sharing one key-value head across a group of query heads to cut KV memory), **Multi-Head Latent Attention (MLA)** (compressing keys and values into a small low-rank latent vector before storing in KV cache)
- **Source:** `research/deep-surveys/kv-cache-compression-and-long-context-memory.md` (SHA-256: `bf1541b9446463dc…`)
- **What proof does not establish:** Does not prove that MLA eliminates prefill compute bottlenecks at 1M tokens.
