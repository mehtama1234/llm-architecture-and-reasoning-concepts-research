# Why can a model that streams four times faster still finish a task slower?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** stream, words, clock, memory, draft

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does raw tokens-per-second mislead local serving comparisons between dense and sparse Mixture-of-Experts models, and how do verbosity and speculative decoding change wall-clock time?

On a local machine, generating each token waits on reading model weights from memory. A sparse model reads fewer active weights and streams four times faster per second. However, if it writes four times more reasoning words to reach an answer, the user waits just as long. Adding a small fast draft checker can make the concise dense model finish first.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Evaluating local dense versus sparse Mixture-of-Experts (MoE) models by wall-clock seconds per solved task (including verbosity and speculative decoding) instead of raw tokens per second.
2. **Why it helps:** Wall-clock seconds per correct answer accounts for both memory-bandwidth read speed and total generated reasoning tokens, exposing verbosity traps hidden by raw streaming speed.
3. **Why that matters:** Engineering teams deploying local agents waste latency and context capacity when they select verbose sparse models solely on raw tokens-per-second charts.
4. **Simple picture:** A fast typist who writes four pages to explain a two-sentence fix finishes later than a slower typist who writes the concise answer directly.
5. **What would disprove it:** Run a dense model and a sparse MoE model on the same 10 multi-step tasks and log both raw tok/s and wall-clock seconds to exact match; if higher raw tok/s always finishes faster with equal accuracy, verbosity does not matter.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A commuter takes a faster highway that is four times longer in miles and arrives after a shorter local road.
- **Where the analogy breaks:** Longer highway routes do not consume finite KV-cache memory, whereas verbose reasoning tokens also crowd context windows and raise memory pressure.
- **Boundary / counterexample:** At high multi-user batch sizes, serving shifts from memory-bandwidth-bound to compute-bound, changing the dense-versus-MoE crossover point.
- **Transfer puzzle:** A customer-support bot streams replies at 120 words per second but takes five back-and-forth turns to resolve a ticket, while a 40-word-per-second bot resolves it in one turn. *Which bot delivers lower user wait time, and what single metric catches the mistake?*
  - *Strong answer:* Identifies the 40-word-per-second bot as faster end-to-end and names total wall-clock seconds per resolved ticket as the decisive metric.
  - *Common misconception:* Assumes higher words-per-second always translates into shorter support resolution times.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Mixture-of-Experts (MoE)** (architecture that activates only a small subset of stored weight blocks per token), **Speculative Decoding (DFlash-2 / MTP)** (drafting several candidate tokens cheaply and verifying them in one parallel forward pass)
- **Source:** `research/deep-surveys/dense-vs-moe-and-wall-clock-token-trap.md` (SHA-256: `35ae78317de589e3…`)
- **What proof does not establish:** Does not prove dense models beat sparse MoE models at high concurrent server batch sizes.
