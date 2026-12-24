# Why can a model that streams four times faster still finish a task slower? — Clean Companion Writeup

> **Domain:** `llm-architecture-and-reasoning-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does raw tokens-per-second mislead local serving comparisons between dense and sparse Mixture-of-Experts models, and how do verbosity and speculative decoding change wall-clock time?

On a local machine, generating each token waits on reading model weights from memory. A sparse model reads fewer active weights and streams four times faster per second. However, if it writes four times more reasoning words to reach an answer, the user waits just as long. Adding a small fast draft checker can make the concise dense model finish first.

## 2. 5-Rung Why-Ladder
1. **What changed:** Evaluating local dense versus sparse Mixture-of-Experts (MoE) models by wall-clock seconds per solved task (including verbosity and speculative decoding) instead of raw tokens per second.
2. **Why it helps:** Wall-clock seconds per correct answer accounts for both memory-bandwidth read speed and total generated reasoning tokens, exposing verbosity traps hidden by raw streaming speed.
3. **Why that matters:** Engineering teams deploying local agents waste latency and context capacity when they select verbose sparse models solely on raw tokens-per-second charts.
4. **Simple picture:** A fast typist who writes four pages to explain a two-sentence fix finishes later than a slower typist who writes the concise answer directly.
5. **What would disprove it:** Run a dense model and a sparse MoE model on the same 10 multi-step tasks and log both raw tok/s and wall-clock seconds to exact match; if higher raw tok/s always finishes faster with equal accuracy, verbosity does not matter.

## 3. Analogy & Where It Breaks
- **Familiar example:** A commuter takes a faster highway that is four times longer in miles and arrives after a shorter local road.
- **Where it breaks:** Longer highway routes do not consume finite KV-cache memory, whereas verbose reasoning tokens also crowd context windows and raise memory pressure.

## 4. Active-Recall Transfer Check
- **Scenario:** A customer-support bot streams replies at 120 words per second but takes five back-and-forth turns to resolve a ticket, while a 40-word-per-second bot resolves it in one turn.
- **Question:** *Which bot delivers lower user wait time, and what single metric catches the mistake?*
- **Strong answer:** Identifies the 40-word-per-second bot as faster end-to-end and names total wall-clock seconds per resolved ticket as the decisive metric.
- **Common misconception:** Assumes higher words-per-second always translates into shorter support resolution times.
