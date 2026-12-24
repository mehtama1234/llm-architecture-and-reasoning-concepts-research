# Why does running the same middle layers twice sometimes save work and sometimes waste it?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** layer, pass, weight, token, budget

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When does reusing middle network layers multiple times per token lower total work per correct answer instead of merely inflating per-token compute?

Running the same middle layers twice adds extra thinking steps without storing extra weights. Each token now requires more layer work before leaving the model. This saves total compute only when extra depth cuts output length or raises accuracy enough to offset the deeper pass. Otherwise, total work per solved problem goes up.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Replacing strictly linear decoder stacks with looped transformers (such as GLM-5.4 running 28 middle layers twice for 106 passes from 78 weight layers) that reuse stored weights across passes.
2. **Why it helps:** Weight reuse holds memory footprint fixed while applying additional sequential transformations per token, allowing harder reasoning steps to settle in fewer output tokens.
3. **Why that matters:** Because every token now carries deeper compute cost, measuring only output token count hides real serving work; teams must budget looped models by total layer passes per correct answer.
4. **Simple picture:** A machinist runs a metal part through the same milling station twice to hit a tighter cut instead of buying a second machine, saving floor space while spending extra time per piece.
5. **What would disprove it:** Compare a looped and unlooped model of equal parameter count on total layer applications per correct answer across five benchmarks; if the looped model spends more layer passes per solved problem on every task, fixed looping fails.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bakery runs dough through one roller twice to make thinner pastry instead of installing a second roller.
- **Where the analogy breaks:** Physical rolling has fixed mechanical friction, whereas looped neural passes also expand KV-cache and activation memory pressure during inference.
- **Boundary / counterexample:** Fixed-count looping wastes compute on easy tokens that do not need extra passes and cannot stop runaway reasoning loops on its own.
- **Transfer puzzle:** A warehouse adds a second inspection pass on every outbound box using the same scanner so fewer wrong boxes ship. *When does the double scan lower total labor cost per accurate shipment, and when does it raise cost?*
  - *Strong answer:* Computes total scan passes per accurate shipment and shows double scanning pays off only when error reduction outweighs the extra scan per box.
  - *Common misconception:* Assumes reusing the same scanner means the second pass costs zero operational time.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Looped Transformer** (model that runs selected decoder layers more than once per token using the same stored weights), **Layer Applications Per Token** (total count of layer passes executed before emitting one output token), **Work Per Correct Answer** (total layer passes spent across an answer divided by the fraction of solved tasks)
- **Source:** `research/deep-surveys/looped-transformers-and-depth-reuse.md` (SHA-256: `ff0ba14c6771f3db…`)
- **What proof does not establish:** Does not prove that adaptive per-token halting eliminates overhead on all hardware accelerators.
