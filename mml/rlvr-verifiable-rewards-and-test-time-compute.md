# Why do reasoning models sometimes burn 256,000 tokens and still fail a simple puzzle?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** check, loop, stuck, cutoff, tool

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How do verifiable reward loops teach reasoning, and why must test-time compute budgets include stuck-detection and deterministic solver handoff?

Verifiable reward training grades candidate solutions with exact code tests or math checkers instead of human guesses. Giving a model extra thinking tokens helps when each step narrows the search. When a model enters a repetitive dead end, extra tokens burn hours without solving the puzzle. Stopping stuck chains early and calling a deterministic solver saves compute and raises accuracy.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Combining verifiable-reward training (GRPO/RLVR) with bounded test-time budgets, stuck detectors, and deterministic solver delegation.
2. **Why it helps:** Exact verifier signals eliminate subjective reward hacking during training, while runtime stuck cutoffs halt non-productive token loops and route hard constraint search to fast exact tools.
3. **Why that matters:** Unbounded reasoning chains waste massive GPU budgets on tasks that classical constraint solvers finish in milliseconds.
4. **Simple picture:** A mechanic spends two minutes checking a stuck bolt by hand, then stops and grabs a torque wrench instead of pulling for five hours.
5. **What would disprove it:** Compare unbounded 256K-token reasoning rollouts against a 12K-token stuck detector with deterministic solver handoff on 100 constraint puzzles; if unbounded chains match both solve rate and compute cost, stuck cutoffs are unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A navigation app switches to an offline shortest-path graph search when trial-and-error detours keep circling the same block.
- **Where the analogy breaks:** In open-ended reasoning without a deterministic solver, stuck cutoffs must escalate to human review or alternative retrieval rather than a constraint engine.
- **Boundary / counterexample:** RLVR requires tasks with verifiable outcomes; applying it where no exact checker exists reintroduces proxy reward hacking.
- **Transfer puzzle:** An automated tax assistant spends 40,000 tokens trying to balance a multi-state ledger by hand and times out. *Why did raising the token limit fail, and what hybrid architecture solves it?*
  - *Strong answer:* Identifies non-productive token looping and prescribes a low stuck cutoff that delegates arithmetic balancing to a deterministic accounting solver.
  - *Common misconception:* Assumes doubling the token limit again will guarantee exact arithmetic convergence.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Group Relative Policy Optimization (GRPO)** (updating model weights by comparing verified scores across a group of candidate rollouts without a separate critic network), **Test-Time Compute Scaling** (spending extra decode or search steps during inference to raise solve probability)
- **Source:** `research/deep-surveys/rlvr-verifiable-rewards-and-test-time-compute.md` (SHA-256: `78a21886efdbacfd…`)
- **What proof does not establish:** Does not prove that every reasoning problem has a compact deterministic solver available for handoff.
