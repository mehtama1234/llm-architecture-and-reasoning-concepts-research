# Why did reasoning benchmarks jump faster than base model loss after GPT-4o? — Clean Companion Writeup

> **Domain:** `llm-architecture-and-reasoning-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How do continued pre-training loss reductions, verifiable-reward post-training, and extra decode tokens each contribute to benchmark gains?

Pre-training loss measures how accurately a base model predicts the next word across broad text. After GPT-4o, reasoning models added verifiable-reward training and spent ten to fifty times more decode tokens per problem. Benchmarks with exact checkers jumped sharply, while unscored everyday tasks improved much more slowly. Separating these three forces prevents false buying decisions.

## 2. 5-Rung Why-Ladder
1. **What changed:** Decomposing total benchmark gains into base pre-training log-perplexity, verifiable-reward weight updates (RLVR), and inference-time decode token expansion.
2. **Why it helps:** Separating base-model loss from post-training and token budget reveals whether a score jump transfers to unscored real-world workflows or stays narrow to scored math and coding tests.
3. **Why that matters:** Organizations that buy models strictly on composite verifiable benchmarks risk overpaying when their actual workload lacks automated checkers.
4. **Simple picture:** A student improves both general reading skill and timed math-drill practice while getting five times longer on the exam; only separate tests show which factor raised the score.
5. **What would disprove it:** Hold a base checkpoint fixed and evaluate Base, SFT, RLVR at matched tokens, and RLVR at 25x tokens on both verifiable coding tests and unscored enterprise case files; if unscored gains match verifiable gains equally, proxy skew is absent.

## 3. Analogy & Where It Breaks
- **Familiar example:** A factory tracks defect rates on one automated laser gauge while ignoring manual assembly steps that have no sensor.
- **Where it breaks:** In language models, verifiable post-training can still transfer some general planning habits to unscored tasks, just at a lower rate than on scored benchmarks.

## 4. Active-Recall Transfer Check
- **Scenario:** A medical clinic chooses a new triage model because its public math-competition score jumped 35 points.
- **Question:** *Why might the clinic see only a tiny gain on messy patient charts, and what test should they run first?*
- **Strong answer:** Identifies verifiable-task proxy skew and decode-token inflation, and recommends testing matched-budget accuracy on real de-identified patient case files.
- **Common misconception:** Assumes any 35-point leaderboard jump transfers one-for-one to clinical documentation.
