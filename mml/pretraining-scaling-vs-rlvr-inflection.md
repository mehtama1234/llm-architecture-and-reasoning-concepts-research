# Why did reasoning benchmarks jump faster than base model loss after GPT-4o?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** base, loss, check, tokens, gap

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How do continued pre-training loss reductions, verifiable-reward post-training, and extra decode tokens each contribute to benchmark gains?

Pre-training loss measures how accurately a base model predicts the next word across broad text. After GPT-4o, reasoning models added verifiable-reward training and spent ten to fifty times more decode tokens per problem. Benchmarks with exact checkers jumped sharply, while unscored everyday tasks improved much more slowly. Separating these three forces prevents false buying decisions.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Decomposing total benchmark gains into base pre-training log-perplexity, verifiable-reward weight updates (RLVR), and inference-time decode token expansion.
2. **Why it helps:** Separating base-model loss from post-training and token budget reveals whether a score jump transfers to unscored real-world workflows or stays narrow to scored math and coding tests.
3. **Why that matters:** Organizations that buy models strictly on composite verifiable benchmarks risk overpaying when their actual workload lacks automated checkers.
4. **Simple picture:** A student improves both general reading skill and timed math-drill practice while getting five times longer on the exam; only separate tests show which factor raised the score.
5. **What would disprove it:** Hold a base checkpoint fixed and evaluate Base, SFT, RLVR at matched tokens, and RLVR at 25x tokens on both verifiable coding tests and unscored enterprise case files; if unscored gains match verifiable gains equally, proxy skew is absent.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A factory tracks defect rates on one automated laser gauge while ignoring manual assembly steps that have no sensor.
- **Where the analogy breaks:** In language models, verifiable post-training can still transfer some general planning habits to unscored tasks, just at a lower rate than on scored benchmarks.
- **Boundary / counterexample:** Without fixed-base stage controls, public leaderboard charts confound base pre-training, post-training methods, and inference token budgets on one axis.
- **Transfer puzzle:** A medical clinic chooses a new triage model because its public math-competition score jumped 35 points. *Why might the clinic see only a tiny gain on messy patient charts, and what test should they run first?*
  - *Strong answer:* Identifies verifiable-task proxy skew and decode-token inflation, and recommends testing matched-budget accuracy on real de-identified patient case files.
  - *Common misconception:* Assumes any 35-point leaderboard jump transfers one-for-one to clinical documentation.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Reinforcement Learning with Verifiable Rewards (RLVR)** (training loop that updates model weights using exact pass/fail checks from code or math verifiers), **Log-Perplexity** (per-token prediction loss on held-out text before post-training)
- **Source:** `research/deep-surveys/pretraining-scaling-vs-rlvr-inflection.md` (SHA-256: `336c41cbcd2f7118…`)
- **What proof does not establish:** Does not prove that pre-training scaling has stopped or that RLVR offers zero transfer to unscored tasks.
