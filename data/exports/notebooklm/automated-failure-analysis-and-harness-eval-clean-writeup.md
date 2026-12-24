# Why does reading fifteen failed logs miss the real reason an AI agent breaks? — Clean Companion Writeup

> **Domain:** `llm-architecture-and-reasoning-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How does automated failure clustering (AutoFA) paired with fixed-base stage attribution expose hidden failure modes and separate weight gains from harness gains?

When an AI agent fails five hundred times, reading fifteen random logs catches common errors but misses rarer failure groups that cause outages. Automated failure analysis scans every failed trace and groups matching root causes together. Running fixed-base checks across base weights, post-training, and tool harnesses shows which layer actually drove each improvement.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing manual log spot-checking with automated failure-mode clustering (NVIDIA AutoFA) and fixed-base stage attribution (Base -> SFT -> RLVR -> Harness).
2. **Why it helps:** Full-trace clustering eliminates sampling blind spots across rare root causes, while stage attribution prevents teams from mistaking prompt or tool-harness fixes for weight improvements.
3. **Why that matters:** Production agents fail silently on messy domain workflows when teams rely on small manual spot-checks and unattributed aggregate scores.
4. **Simple picture:** Sorting all five hundred returned parts into defect bins by root cause reveals a rare cracked gasket that checking fifteen random returns would miss.
5. **What would disprove it:** Compare 15-trace manual sampling against automated full-trace clustering on 500 failed runs containing 6 unequal root-cause groups; if manual sampling finds all rare clusters reliably, automated clustering adds no coverage.

## 3. Analogy & Where It Breaks
- **Familiar example:** An airline safety team categorizes every flight-data anomaly across the whole fleet instead of reading ten random pilot reports.
- **Where it breaks:** Automated LLM-assisted failure clustering can still mislabel novel failure modes if its taxonomy schema is never audited by domain engineers.

## 4. Active-Recall Transfer Check
- **Scenario:** A support-automation team spot-checks 10 failed tickets a week and misses a 5% billing-currency bug that costs thousands daily.
- **Question:** *Why did manual spot-checking miss the bug, and what pipeline catches it on day one?*
- **Strong answer:** Explains small-sample blind spots on 5% failure clusters and prescribes automated full-trace clustering plus regression gates.
- **Common misconception:** Assumes retraining the base model on more general text will eliminate an unlogged currency-tool bug.
