# Why do language models lose track of word order past their training length? — Clean Companion Writeup

> **Domain:** `llm-architecture-and-reasoning-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How does rotary angle encoding let attention layers track relative word distance, and why does frequency band scaling matter when stretching context to 1 million tokens?

Attention compares word vectors without knowing where they sit in a document. Adding fixed position numbers breaks as soon as text grows longer than training examples. Rotating vector pairs by angle encodes relative distance between words. Stretching slow rotation bands while protecting fast local bands keeps order readable up to one million tokens.

## 2. 5-Rung Why-Ladder
1. **What changed:** Moving from learned additive position tables to Rotary Position Embedding (RoPE) and band-split frequency scaling (YaRN) to extend 8K-trained models to 128K and 1M tokens.
2. **Why it helps:** Separating high-frequency local bands from low-frequency long-range bands prevents phase wrap-around collisions while preserving crisp nearby syntax matching.
3. **Why that matters:** Long-document coding and governance workflows break silently when unscaled position angles wrap around past the training context boundary.
4. **Simple picture:** A clock with fast second hands for nearby moments and slow hour hands stretched gently for long weeks keeps both short and long intervals distinct.
5. **What would disprove it:** Evaluate exact key-value retrieval at 128K and 1M tokens on an 8K-trained model with unscaled RoPE versus YaRN band scaling; if unscaled RoPE maintains equal retrieval fidelity past 16x length, frequency scaling is unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A surveyor uses a short millimeter tape for bolt spacing and a long kilometer wheel for road length instead of stretching one ruler uniformly.
- **Where it breaks:** Physical rulers do not suffer attention-weight dilution when millions of distractor tokens compete inside a softmax sum.

## 4. Active-Recall Transfer Check
- **Scenario:** A logistics map compresses a 1,000-mile highway onto a 10-inch screen by shrinking every street block uniformly.
- **Question:** *Why do turn-by-turn neighborhood instructions fail, and how does band-split scaling fix it?*
- **Strong answer:** Explains that uniform shrinking destroys fine local resolution and prescribes keeping local scale sharp while compressing only long-range coordinates.
- **Common misconception:** Assumes increasing screen brightness or raw data size fixes uniform coordinate compression.
