# LLM Architecture and Verifiable Reasoning — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Sebastian Raschka Architecture Series + Frontier Reasoning Systems

---

## Slide 01 · LLM Architecture and Verifiable Reasoning

*Bytes Moved Per Finished Answer — Not Parameter Count — Decides Real Speed, Context Length, and Cost*

---

## Slide 02 · Five Plain Steps Explain What Actually Governs Language Model Speed and Reasoning

*Language model cost and reliability are governed by memory bandwidth, attention cache size, and bounded verification — not raw parameter count alone.*

**Why-Question:** Why does a beginner need to understand memory movement and verification before comparing model parameter counts or headline benchmark scores?

- **What happens:** Every architectural choice trades memory bandwidth, cache footprint, and decode length against verified task completion time and dollar cost.
- **Why it works:** Measuring bytes moved and wall-clock time per solved task exposes real bottlenecks that parameter counts conceal.
- **Why it breaks:** Waiting or movement limit: ignoring memory traffic and verbose token loops leads teams to buy hardware that sits idle waiting on data.
- **Disproof test:** Ask a newcomer to read these five steps and predict why a model streaming faster per token can still finish a task slower overall.
- **Evidence:** Production serving analyses across modern LLM inference engines confirm that decode latency is strictly memory-bandwidth bound rather than compute bound.
- **Takeaway:** Judge every language model architecture by wall-clock time and dollar cost per verified solved task.

<!-- Speaker Notes: Break the parameter-count myth right away — serving a language model is a memory-movement and verification problem first. -->

---

## Slide 03 · Reusing Middle Transformer Layers Saves Weight Memory at a Per-Token Depth Cost

*Passing hidden states through shared middle layers twice shrinks model weight memory, helping hard multi-step reasoning while adding extra compute on simple factual lookups.*

**Why-Question:** Why does running the same transformer layers multiple times help hard multi-step math while costing extra compute on routine factual questions?

- **What happens:** Hidden states loop through a shared block of middle layers multiple times, trading extra compute passes per token for lower stored weight memory.
- **Why it works:** Weight reuse gives difficult reasoning tokens deeper sequential computation without enlarging the model's stored weight footprint.
- **Why it breaks:** Waiting or movement limit: fixed looping forces simple factual tokens to pay full extra layer depth when no extra reasoning was needed.
- **Disproof test:** Measure total layer work per correct answer for a looped transformer versus a standard stack on hard math problems and broad factual lookups.
- **Evidence:** Recent looped-transformer architectures demonstrate strong parameter efficiency on deep reasoning benchmarks while highlighting the need for adaptive depth on routine queries.
- **Takeaway:** Weight reuse pays off on hard multi-step reasoning, but needs adaptive early exit to avoid over-spending on simple tokens.

<!-- Speaker Notes: Uniform depth always over-computes easy tokens — adaptive depth is the missing partner to weight reuse. -->

---

## Slide 04 · Frequency Band Scaling Preserves Word Order Across Million-Token Context Windows

*Stretching slow positional rotation bands while keeping fast local bands intact lets transformers read far past their training window without losing grammar or distant order.*

**Why-Question:** Why does a transformer trained on short document windows suddenly lose track of word order when given a much longer document?

- **What happens:** Frequency-aware scaling stretches slow positional rotation bands across long windows while preserving fast local bands intact.
- **Why it works:** Local syntax keeps exact training angles while distant document positions stay smoothly inside the learned angular range.
- **Why it breaks:** Boundary constraint: extrapolating unscaled rotary angles far past the training context breaks relative distance signals completely.
- **Disproof test:** Measure relative attention and needle-in-a-haystack retrieval well past the training context length for unscaled RoPE versus YaRN band scaling.
- **Evidence:** YaRN (Yet another RoPE extensioN) established frequency-band interpolation as a core recipe for extending 8K-trained transformers reliably to 128K and 1M contexts.
- **Takeaway:** Long-context reliability requires band-selective frequency scaling; naive extrapolation fails sharply past the training window.

<!-- Speaker Notes: Never stretch all positional frequencies blindly — protect fast local syntax bands while stretching slow distant bands. -->

---

## Slide 05 · Verifiable RLVR Lifts Public Leaderboards Faster Than Unscored Enterprise Workflows

*Automatic math and code checkers supply dense training signal on benchmarks, creating a wide gap between headline reasoning scores and messy everyday business tasks.*

**Why-Question:** Why do headline math and coding leaderboard jumps often feel much larger than the actual improvement teams see on messy daily business tasks?

- **What happens:** RLVR and long decode chains produce rapid gains on automatically verifiable domains while open-ended unscored tasks improve much more slowly.
- **Why it works:** Exact verifiers supply dense, noise-free reinforcement signal on math and code that ambiguous human tasks lack.
- **Why it breaks:** Incentive or proxy gap: public leaderboards overweight verifiable puzzles and conceal the smaller lift on ungraded workflows.
- **Disproof test:** Evaluate identical model checkpoints across continued pre-training, RLVR, and long decoding on both verifiable puzzles and real internal business tasks.
- **Evidence:** Enterprise evaluations consistently find that RLVR-driven reasoning leaps transfer strongly to code and formal analysis but much more modestly to open-ended writing.
- **Takeaway:** Always evaluate new model releases on your own real internal workflows, not solely on verifiable public leaderboards.

<!-- Speaker Notes: Public reasoning gains are real, but they only transfer where your workflow shares verifiable structure. -->

---

## Slide 06 · Raw Tokens Per Second Hides Wall-Clock Loss When Verbose Models Emit More Words

*Sparse Mixture-of-Experts models stream tokens much faster per second, yet verbose reasoning chains can erase that entire lead — letting concise speculative models finish first.*

**Why-Question:** Why can a sparse Mixture-of-Experts model stream words far faster per second and still lose to a dense model on total time to answer?

- **What happens:** Sparse activation boosts raw token streaming speed, while verbosity multiplies total tokens needed and erases wall-clock savings.
- **Why it works:** Speculative decoding batches multiple draft tokens into one memory read, unlocking parallel GPU compute on concise models.
- **Why it breaks:** Waiting or movement limit: total wall-clock latency equals total generated tokens divided by token rate; raising both cancels the win.
- **Disproof test:** Measure both tokens per second and total wall-clock seconds to a verified finished answer for dense versus sparse MoE with speculative decoding.
- **Evidence:** Real serving benchmarks demonstrate that concise output length paired with speculative decoding often beats higher-tok/s verbose reasoning models on end-to-end latency.
- **Takeaway:** Benchmark total seconds and dollars to a finished correct answer — never raw tokens per second alone.

<!-- Speaker Notes: That is the tokens-per-second trap: streaming fast while rambling loses to concise speculative decoding on real wall-clock time. -->

---

## Slide 07 · Compressing the Key-Value Cache Unlocks Concurrent Long-Context Serving on Real GPUs

*Standard multi-head attention exhausts GPU memory on a single long document; grouped queries and multi-head latent attention shrink the cache so many users share one card.*

**Why-Question:** Why does a long conversation crash a high-memory GPU with out-of-memory errors even when the model weights take up less than half the chip?

- **What happens:** Compressing attention keys and values into shared groups or low-rank latent vectors shrinks per-token GPU memory dramatically.
- **Why it works:** Smaller caches let GPUs hold multiple long-context users in memory simultaneously, raising hardware utilization and slashing serving cost.
- **Why it breaks:** Waiting or movement limit: uncompressed caches exhaust high-bandwidth memory and starve the chip's math units on batch size one.
- **Disproof test:** Compute exact KV-cache memory per request and maximum concurrent users on a single GPU at 128K context for MHA, GQA, and MLA.
- **Evidence:** DeepSeek-V2/V3 Multi-Head Latent Attention (MLA) and Llama Grouped-Query Attention (GQA) proved KV compression is the primary unlock for affordable long-context serving.
- **Takeaway:** Long-context serving economics depend directly on KV-cache compression; latent attention turns impossible memory bills into high-batch serving.

<!-- Speaker Notes: Model weights are fixed, but the KV cache grows with every user and every word — compressing it changes the entire economics of long context. -->

---

## Slide 08 · Bounding Test-Time Thinking Chains With Tool Handoffs Stops Runaway Token Spirals

*Letting a reasoning model think endlessly wastes huge compute on circular loops; detecting stalls early and handing exact sub-problems to deterministic tools solves more tasks cheaply.*

**Why-Question:** Why does letting a reasoning model think for tens of thousands of extra tokens often waste massive compute without solving the problem?

- **What happens:** A lightweight monitor watches token budget and loop repetition, halting stalled chains early and routing exact sub-problems to deterministic tools.
- **Why it works:** Deterministic solvers finish exact math and logic steps in milliseconds instead of burning tens of thousands of speculative tokens.
- **Why it breaks:** Feedback or delay limit: without an external loop detector or tool handoff, reasoning chains spiral in self-confirming dead ends.
- **Disproof test:** Compare solve rate and total tokens burned on hard reasoning tasks using unbounded thinking chains versus budget-capped tool handoffs.
- **Evidence:** Program-aided reasoning and bounded test-time scaling studies consistently show tool handoffs beat brute-force chain length on both accuracy and compute cost.
- **Takeaway:** Cap thinking budgets and hand stalled exact sub-problems to deterministic tools rather than paying for unbounded token spirals.

<!-- Speaker Notes: Smart tool handoffs beat brute-force token length every single time. -->

---

## Slide 09 · Self-Hosting Open Weights Beats API Pricing Only When Steady Utilization Amortizes GPU Rent

*Dedicated GPUs charge the same hourly rent whether idle or busy; APIs win on bursty low-volume traffic, while open weights cut bills sharply once steady baseline traffic arrives.*

**Why-Question:** Why do teams often lose money when they switch from a hosted API to self-hosted open-weight GPUs too early?

- **What happens:** Dedicated GPU costs divide across actual traffic volume, making APIs cheaper at bursty low usage and self-hosting cheaper at steady high utilization.
- **Why it works:** High utilization amortizes fixed GPU cluster rent below per-token API margins while granting full control over weights and data privacy.
- **Why it breaks:** Sample support limit: sizing dedicated clusters for rare peak spikes leaves GPUs idle most of the week and destroys unit economics.
- **Disproof test:** Model total monthly spend across low, medium, and high GPU utilization comparing per-token API billing against dedicated open-weight hosting.
- **Evidence:** Cloud inference cost analyses consistently show hybrid routing — self-hosting steady baseline traffic while bursting peaks to APIs — minimizes total enterprise spend.
- **Takeaway:** Use APIs for bursty low-utilization traffic, and self-host open weights once steady baseline volume amortizes GPU rent.

<!-- Speaker Notes: Self-hosting is a utilization math equation, not an ideological choice. -->

---

## Slide 10 · Automated Failure Analysis Catches Rare Bugs and Separates Harness Lift From Weights

*Reading a handful of random failure logs misses rare systemic bugs; full-log clustering and fixed-weight ablations reveal how much reliability actually comes from the harness.*

**Why-Question:** Why do manual spot-checks miss rare production failures, and why do teams mistakenly credit model weights for gains created by their software harness?

- **What happens:** Automated trace clustering classifies all failed runs into root-cause groups, while fixed-base ablation separates harness gains from weight gains.
- **Why it works:** Full-log clustering catches rare bugs that small manual samples miss, and fixed-base controls prevent wasted model migrations.
- **Why it breaks:** Information limit: reading only a tiny manual sample of logs leaves rare systemic failures invisible until customers report them.
- **Disproof test:** Compare root causes found by a small manual spot-check versus full-log automated clustering, and measure harness lift with weights held fixed.
- **Evidence:** Production agent evaluation studies show systematic trace clustering uncovers rare failure modes missed by manual review and attributes major accuracy gains to harness design.
- **Takeaway:** Cluster every failed trace automatically and measure harness lift separately before paying for a heavier base model.

<!-- Speaker Notes: Debug the entire failure log and measure your harness before blaming the base model. -->

---

## Slide 11 · Memory-Efficient Serving and Bounded Verification Will Govern Reasoning Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, cost per verified answer will depend more on KV-cache compression, adaptive depth, and tool handoffs than on raw parameter counts.*

**Why-Question:** Why will architecture efficiency and bounded verification beat raw model size for lowering real-world AI serving cost over the next five years?

- **What happens:** Production stacks combine latent cache compression, bounded tool-assisted reasoning, and hybrid API-plus-open-weight routing to minimize cost per verified outcome.
- **Why it works:** Cutting bytes moved and wasted reasoning tokens directly attacks the physical memory-bandwidth wall of modern GPUs.
- **Why it breaks:** Waiting or movement limit: shipping verbose, uncompressed models scales memory bills faster than customer value.
- **Disproof test:** Track wall-clock latency and total dollars per verified solved task over twelve months between raw largest-model deployments and compressed tool-bounded stacks.
- **Evidence:** [3-5 Year Outlook] Grounded in verified GPU memory-bandwidth roofs, MLA/GQA cache scaling, and open-weight serving utilization economics.
- **Takeaway:** Optimize bytes moved and tool handoffs per verified answer — that is where durable architectural advantage lives.

<!-- Speaker Notes: Close with the architectural compass for 2027 to 2031: stop counting parameters, start counting bytes moved per verified answer. -->
