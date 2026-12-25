<!-- FORMATTED DIRECTLY FROM HAND-WRITTEN content/first-principles-canonical.md -->
# LLM Architecture and Verifiable Reasoning: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Sebastian Raschka Architecture Series + Frontier Reasoning Systems

---

## Slide 01 · LLM Architecture and Verifiable Reasoning: First-Principles Canonical Reference

*Modern language model cost and accuracy are governed by memory bandwidth, attention cache size, and bounded verification—not raw parameter count alone.*

<!-- Speaker Notes: Start by breaking the parameter-count myth. Serving an LLM is a memory-movement and verification problem first. -->

---

## Slide 02 · Five Plain Steps Explain What Actually Governs Language Model Speed and Reasoning

*Modern language model cost and accuracy are governed by memory bandwidth, attention cache size, and bounded verification—not raw parameter count alone.*

**Why-Question:** Why does a beginner need to understand memory movement and verification before comparing model parameter counts or headline benchmark scores?

- **What happens:** Every architectural choice trades memory bandwidth, cache size, and decode length against verified task completion time and cost.
- **Why it works:** Measuring bytes moved and wall-clock time per solved task exposes hidden bottlenecks that parameter counts conceal.
- **Why it breaks:** Waiting or movement limit: ignoring memory traffic and verbose token loops leads teams to buy hardware that sits idle waiting on data.
- **Disproof test:** Ask a newcomer to read these five steps and predict why a model streaming 4x faster per token can still finish a task slower.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU simulations in this repository quantify memory, latency, reasoning, and self-hosting economics directly.
- **Takeaway:** Judge every language model architecture by wall-clock time and dollar cost per verified solved task.

<!-- Speaker Notes: Start by breaking the parameter-count myth. Serving an LLM is a memory-movement and verification problem first. -->

---

## Slide 03 · Reusing Middle Transformer Layers Saves Weight Memory at a Per-Token Depth Cost

*Looping 28 middle layers saved 26.42% weight memory and cut AIME25 work per correct answer by 7.8%, but spent 10.43% more layer work on broad MMLU-Pro questions.*

**Why-Question:** Why does running the same transformer layers twice help hard multi-step math while costing extra compute on routine factual questions?

- **What happens:** Hidden states loop through a shared block of middle layers multiple times, trading extra compute passes per token for lower stored weight memory.
- **Why it works:** Weight reuse gives difficult reasoning tokens deeper sequential computation without enlarging the model's weight footprint.
- **Why it breaks:** Waiting or movement limit: fixed looping forces simple factual tokens to pay full extra layer depth when no extra reasoning was needed.
- **Disproof test:** Measure total layer work per correct answer for a looped model versus a standard stack on hard math problems and broad factual questions.
- **Verified proof:** [Lab Check] `lab01_looped_transformers` saved 26.42% weight memory and cut AIME25 work per win by 7.8%, while spending +10.43% extra work on MMLU-Pro (1.36x depth per token).
- **Takeaway:** Weight reuse pays off on hard multi-step reasoning, but needs adaptive early exit to avoid over-spending on simple tokens.

<!-- Speaker Notes: Highlight the split result: -7.8% work on hard math, +10.43% extra work on routine questions. Uniform depth always over-computes easy tokens. -->

---

## Slide 04 · Frequency Band Scaling Preserves Attention Fidelity Across One-Million-Token Contexts

*At 1M tokens (128x past an 8K training boundary), unscaled RoPE attention fidelity collapsed to 0.0032, while YaRN band scaling held 0.715 (223.44x higher).*

**Why-Question:** Why does a transformer trained on 8,000-word windows suddenly lose track of word order when given a 1,000,000-word document?

- **What happens:** Frequency-aware scaling stretches slow positional rotation bands across long windows while preserving fast local bands intact.
- **Why it works:** Local syntax keeps exact training angles while distant document positions stay smoothly inside the learned angular range.
- **Why it breaks:** Boundary constraint: extrapolating unscaled rotary angles far past the training context breaks relative distance signals completely.
- **Disproof test:** Measure relative attention fidelity at 128K and 1M tokens for absolute positions, unscaled RoPE, and YaRN band scaling trained at 8K.
- **Verified proof:** [Lab Check] `lab02_positional_embeddings` saw unscaled RoPE drop to 0.0032 fidelity at 1M tokens, while YaRN held 0.715 (223.44x higher fidelity).
- **Takeaway:** Long-context reliability requires band-selective frequency scaling; naive extrapolation fails sharply past the training window.

<!-- Speaker Notes: 0.0032 versus 0.715—a 223x difference at one million tokens. Never stretch all frequencies blindly; protect local syntax bands. -->

---

## Slide 05 · Verifiable RLVR Lifts Benchmarks Nearly Three Times Faster Than Unscored Enterprise Work

*Continued pre-training, RLVR, and 25x decode tokens lifted verifiable scores +33.76 points, yet unscored enterprise workflows rose only +12.35 points (2.73x proxy skew).*

**Why-Question:** Why do headline math and coding leaderboard jumps often feel much larger than the actual improvement teams see on messy daily business tasks?

- **What happens:** RLVR and long decode chains produce rapid gains on automatically verifiable domains while open-ended unscored tasks improve much more slowly.
- **Why it works:** Exact verifiers supply dense, noise-free reinforcement signal on math and code that ambiguous human tasks lack.
- **Why it breaks:** Incentive or proxy gap: public leaderboards overweight verifiable puzzles and conceal the smaller lift on ungraded workflows.
- **Disproof test:** Track identical model checkpoints across continued pre-training, RLVR, and long decoding on both verifiable benchmarks and internal unscored workflows.
- **Verified proof:** [Lab Check] `lab03_pretraining_vs_rlvr` measured +33.76 points on verifiable benchmarks versus +12.35 points on unscored workflows (2.73x proxy skew).
- **Takeaway:** Always evaluate new model releases on your own real internal workflows, not solely on verifiable public leaderboards.

<!-- Speaker Notes: Show the 2.73x skew ratio cleanly. Public reasoning scores are real, but they only transfer where your workflow shares verifiable structure. -->

---

## Slide 06 · Raw Tokens Per Second Hides Wall-Clock Loss When Verbose Models Emit More Words

*Sparse MoE streamed 4.22x faster (90.0 vs 21.33 tok/s) yet emitted 3.7x more tokens; with speculative decoding, the concise dense model finished 8.76% faster overall.*

**Why-Question:** Why can a sparse Mixture-of-Experts model stream words four times faster per second and still lose to a dense model on total time to answer?

- **What happens:** Sparse activation boosts raw token streaming speed, while verbosity multiplies total tokens needed and erases wall-clock savings.
- **Why it works:** Speculative decoding batches multiple draft tokens into one memory read, unlocking parallel GPU compute on concise dense models.
- **Why it breaks:** Waiting or movement limit: total wall-clock latency equals total generated tokens divided by token rate; raising both cancels the win.
- **Disproof test:** Measure both tokens per second and total wall-clock seconds to task completion for dense versus sparse MoE with and without speculative decoding.
- **Verified proof:** [Lab Check] `lab04_dense_vs_moe_latency` showed MoE at 90.0 vs 21.33 tok/s (4.22x) but 6,882 vs 1,860 tokens; with speculative decoding, dense finished in 34.88s vs 38.23s (8.76% faster).
- **Takeaway:** Benchmark total seconds and dollars to a finished correct answer—never raw tokens per second alone.

<!-- Speaker Notes: This is the tokens-per-second trap. A concise model with speculative decoding beat a 4.2x faster streaming model on actual wall-clock finish time. -->

---

## Slide 07 · Compressing the Key-Value Cache Unlocks Concurrent Long-Context Serving on Real GPUs

*At 128K tokens on an 80 GB GPU, standard MHA needed 256.0 GB per request (0 fit), GQA fit 1 request (32.0 GB), and MLA shrank cache 28.44x to 9.0 GB (5 concurrent requests).*

**Why-Question:** Why does a long conversation crash an 80-gigabyte GPU with out-of-memory errors even when the model weights take up less than half the chip?

- **What happens:** Compressing attention keys and values into shared groups or low-rank latent vectors shrinks per-token GPU memory dramatically.
- **Why it works:** Smaller caches let GPUs hold multiple long-context users in memory simultaneously, raising hardware utilization and slashing serving cost.
- **Why it breaks:** Waiting or movement limit: uncompressed caches exhaust high-bandwidth memory and starve the chip's math units on batch size one.
- **Disproof test:** Compute exact KV-cache gigabytes and maximum concurrent users on an 80 GB GPU at 128K and 1M context for MHA, GQA, and MLA.
- **Verified proof:** [Lab Check] `lab05_kv_cache_compression` cut 128K cache from 256.0 GB (MHA, 0 fit) to 32.0 GB (GQA, 1 fit) and 9.0 GB (MLA, 5 fit; 28.44x compression).
- **Takeaway:** Long-context serving economics depend directly on KV-cache compression; MLA turns impossible memory bills into high-batch serving.

<!-- Speaker Notes: 256 gigabytes down to 9 gigabytes per 128K user. That 28.44x shrink is why DeepSeek-style latent attention changed long-context serving economics. -->

---

## Slide 08 · Bounding Test-Time Thinking Chains With Tool Handoffs Cuts Compute Nearly Seventeen Times

*Unbounded 256K-token chains solved only 39/100 puzzles at 158,135 mean tokens; a 12K stuck detector with deterministic tool handoff solved 100/100 while cutting tokens 16.79x.*

**Why-Question:** Why does letting a reasoning model think for hundreds of thousands of tokens often waste huge compute without solving the problem?

- **What happens:** A lightweight monitor watches token budget and loop repetition, halting stalled chains early and routing exact sub-problems to deterministic tools.
- **Why it works:** Deterministic solvers finish exact math and logic steps in milliseconds instead of burning tens of thousands of speculative tokens.
- **Why it breaks:** Feedback or delay limit: without an external loop detector or tool handoff, reasoning chains spiral in self-confirming dead ends.
- **Disproof test:** Run 100 hard puzzles with unbounded 256K-token chains versus a 12K-token stuck detector paired with deterministic solver handoffs.
- **Verified proof:** [Lab Check] `lab06_rlvr_and_test_time_budget` jumped from 39/100 solved (158,134.9 mean tokens) to 100/100 solved (9,416.9 mean tokens)—a 16.79x token compute reduction.
- **Takeaway:** Cap thinking budgets and hand stalled exact sub-problems to deterministic tools rather than paying for unbounded token spirals.

<!-- Speaker Notes: 39 solved at 158K tokens versus 100 solved at 9.4K tokens. Smart tool handoffs beat brute-force chain length every time. -->

---

## Slide 09 · Self-Hosting Open Weights Beats API Pricing Only Above 27.8% GPU Utilization

*At 5% utilization self-hosting cost \$55.56 per million tokens versus a \$10.00 API, yet at 45% utilization open weights cut monthly spend 38.27% (\$17,520 vs \$28,382).*

**Why-Question:** Why do teams often lose money when they switch from a hosted API to self-hosted open-weight GPUs too early?

- **What happens:** Dedicated GPU costs divide across actual traffic volume, making APIs cheaper at bursty low usage and self-hosting cheaper at steady high utilization.
- **Why it works:** High utilization amortizes fixed GPU cluster rent below per-token API margins while granting full control over weights and data privacy.
- **Why it breaks:** Sample support limit: sizing dedicated clusters for rare peak spikes leaves GPUs idle most of the week and destroys unit economics.
- **Disproof test:** Model monthly spend across 5%, 28%, and 45% GPU utilization comparing per-token API billing against dedicated open-weight hosting.
- **Verified proof:** [Lab Check] `lab07_open_weight_lag_economics` found breakeven at 27.78% utilization; at 45% utilization self-hosting saved 38.27% (\$17,520.0 vs \$28,382.4/month).
- **Takeaway:** Use APIs for bursty traffic below 28% utilization, and self-host open weights once steady baseline volume amortizes GPU rent.

<!-- Speaker Notes: Put 27.78% utilization on the whiteboard. Self-hosting is a utilization math equation, not an ideological choice. -->

---

## Slide 10 · Automated Failure Analysis Catches Rare Bugs and Proves Harness Impact

*AutoFA recovered 6/6 failure clusters across 500 traces (catching 2/2 rare bugs vs 1/2 manually), and fixed-base attribution proved 27.33% of total gain came from the harness.*

**Why-Question:** Why do manual spot-checks miss rare production failures, and why do teams mistakenly credit model weights for gains created by their software harness?

- **What happens:** Automated trace clustering classifies all failed runs into root-cause groups, while fixed-base ablation separates harness gains from weight gains.
- **Why it works:** Full-log clustering catches rare bugs that small manual samples miss, and fixed-base controls prevent wasted model migrations.
- **Why it breaks:** Information limit: reading only a tiny manual sample of logs leaves rare systemic failures invisible until customers report them.
- **Disproof test:** Compare root causes found by a 15-trace manual review versus full 500-trace automated clustering, and measure fixed-weight harness lift.
- **Verified proof:** [Lab Check] `lab08_harness_eval_and_autofa` found 6/6 root causes (2/2 rare clusters vs 1/2 manual) and proved 27.33% of total gain came from the harness.
- **Takeaway:** Cluster every failed trace automatically and measure harness lift separately before paying for a heavier base model.

<!-- Speaker Notes: Over a quarter of the total accuracy gain—27.33%—came from the harness, not new weights. Debug the full failure log before blaming the model. -->

---

## Slide 11 · Memory-Efficient Serving and Bounded Verification Will Govern Reasoning Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, cost per verified answer will depend more on KV-cache compression, adaptive depth, and tool handoffs than on raw parameter counts.*

**Why-Question:** Why will architecture efficiency and bounded verification beat raw model size for lowering real-world AI serving cost over the next five years?

- **What happens:** Production stacks combine latent cache compression, bounded tool-assisted reasoning, and hybrid API-plus-open-weight routing to minimize cost per verified outcome.
- **Why it works:** Cutting bytes moved and wasted reasoning tokens directly attacks the physical memory-bandwidth wall of modern GPUs.
- **Why it breaks:** Waiting or movement limit: shipping verbose, uncompressed models scales memory bills faster than customer value.
- **Disproof test:** Track wall-clock latency and total dollars per verified solved task over twelve months between raw largest-model deployments and compressed tool-bounded stacks.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited architectural simulations covering looped depth, YaRN, RLVR skew, MoE latency, MLA cache, bounded compute, self-hosting, and AutoFA.
- **Takeaway:** Optimize bytes moved and tool handoffs per verified answer—that is where durable architectural advantage lives.

<!-- Speaker Notes: Close with the core architectural lens for 2027 to 2031: stop counting parameters, start counting bytes moved per verified answer. -->
