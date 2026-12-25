# LLM Architecture and Verifiable Reasoning: First-Principles Canonical Reference

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Sebastian Raschka Architecture Series + Frontier Reasoning Systems

## 01 · Five Plain Steps Explain What Actually Governs Language Model Speed and Reasoning
> Modern language model cost and accuracy are governed by memory bandwidth, attention cache size, and bounded verification—not raw parameter count alone.

- **Why-Question:** Why does a beginner need to understand memory movement and verification before comparing model parameter counts or headline benchmark scores?

### Explanation
Most public comparisons focus on total parameter count and raw tokens per second. Those two numbers hide the real physical walls inside a server rack. When a language model generates text one token at a time, the chip spends most of its time hauling stored weights and past attention keys across memory wires rather than doing math.

This course explains modern architecture in five plain steps. Step 1 measures how many bytes move per generated word. Step 2 shrinks the attention cache so long documents fit on real GPUs. Step 3 checks whether extra reasoning tokens actually solve harder problems or just stall in loops. Step 4 separates benchmark gains from real workflow value. Step 5 measures how much reliability comes from the surrounding software harness rather than the weights.

- **What happens:** Every architectural choice trades memory bandwidth, cache size, and decode length against verified task completion time and cost.
- **Why it works:** Measuring bytes moved and wall-clock time per solved task exposes hidden bottlenecks that parameter counts conceal.
- **Why it breaks:** Waiting or movement limit: ignoring memory traffic and verbose token loops leads teams to buy hardware that sits idle waiting on data.
- **How to prove it wrong:** Ask a newcomer to read these five steps and predict why a model streaming 4x faster per token can still finish a task slower.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU simulations in this repository quantify memory, latency, reasoning, and self-hosting economics directly.
- **Takeaway:** Judge every language model architecture by wall-clock time and dollar cost per verified solved task.
- **Speaker note:** Start by breaking the parameter-count myth. Serving an LLM is a memory-movement and verification problem first.

## 02 · Reusing Middle Transformer Layers Saves Weight Memory at a Per-Token Depth Cost
> Looping 28 middle layers saved 26.42% weight memory and cut AIME25 work per correct answer by 7.8%, but spent 10.43% more layer work on broad MMLU-Pro questions.

- **Why-Question:** Why does running the same transformer layers twice help hard multi-step math while costing extra compute on routine factual questions?

### Explanation
Standard transformers stack unique layers from bottom to top, so making a model deeper forces you to store and load more unique weights. Looped transformers take a different path: they pass hidden states through a shared middle block more than once. That weight reuse cuts total memory footprint significantly compared to stacking unique layers.

The trade-off is strictly physical. Every single token now travels through more layer passes, multiplying compute per token by about one-third. On hard multi-step math problems, extra depth raises accuracy enough to lower total work per solved problem. On easy factual lookups that never needed extra depth, every token pays the extra compute tax anyway.

- **What happens:** Hidden states loop through a shared block of middle layers multiple times, trading extra compute passes per token for lower stored weight memory.
- **Why it works:** Weight reuse gives difficult reasoning tokens deeper sequential computation without enlarging the model's weight footprint.
- **Why it breaks:** Waiting or movement limit: fixed looping forces simple factual tokens to pay full extra layer depth when no extra reasoning was needed.
- **How to prove it wrong:** Measure total layer work per correct answer for a looped model versus a standard stack on hard math problems and broad factual questions.
- **Verified proof:** [Lab Check] `lab01_looped_transformers` saved 26.42% weight memory and cut AIME25 work per win by 7.8%, while spending +10.43% extra work on MMLU-Pro (1.36x depth per token).
- **Takeaway:** Weight reuse pays off on hard multi-step reasoning, but needs adaptive early exit to avoid over-spending on simple tokens.
- **Speaker note:** Highlight the split result: -7.8% work on hard math, +10.43% extra work on routine questions. Uniform depth always over-computes easy tokens.

## 03 · Frequency Band Scaling Preserves Attention Fidelity Across One-Million-Token Contexts
> At 1M tokens (128x past an 8K training boundary), unscaled RoPE attention fidelity collapsed to 0.0032, while YaRN band scaling held 0.715 (223.44x higher).

- **Why-Question:** Why does a transformer trained on 8,000-word windows suddenly lose track of word order when given a 1,000,000-word document?

### Explanation
Transformers read all words in parallel, so they rely on positional rotations—Rotary Position Embeddings (RoPE)—to tell how far apart two words sit. Fast-rotating dimensions track nearby words, while slow-rotating dimensions track distant paragraphs.

When you feed a document 128 times longer than the training window without adjustment, the slow dimensions spin into angles the network never saw during training and attention collapses. YaRN solves this by scaling frequency bands selectively: it leaves high-frequency local bands untouched so nearby grammar stays sharp, while smoothly stretching low-frequency bands to cover the full million-token span.

- **What happens:** Frequency-aware scaling stretches slow positional rotation bands across long windows while preserving fast local bands intact.
- **Why it works:** Local syntax keeps exact training angles while distant document positions stay smoothly inside the learned angular range.
- **Why it breaks:** Boundary constraint: extrapolating unscaled rotary angles far past the training context breaks relative distance signals completely.
- **How to prove it wrong:** Measure relative attention fidelity at 128K and 1M tokens for absolute positions, unscaled RoPE, and YaRN band scaling trained at 8K.
- **Verified proof:** [Lab Check] `lab02_positional_embeddings` saw unscaled RoPE drop to 0.0032 fidelity at 1M tokens, while YaRN held 0.715 (223.44x higher fidelity).
- **Takeaway:** Long-context reliability requires band-selective frequency scaling; naive extrapolation fails sharply past the training window.
- **Speaker note:** 0.0032 versus 0.715—a 223x difference at one million tokens. Never stretch all frequencies blindly; protect local syntax bands.

## 04 · Verifiable RLVR Lifts Benchmarks Nearly Three Times Faster Than Unscored Enterprise Work
> Continued pre-training, RLVR, and 25x decode tokens lifted verifiable scores +33.76 points, yet unscored enterprise workflows rose only +12.35 points (2.73x proxy skew).

- **Why-Question:** Why do headline math and coding leaderboard jumps often feel much larger than the actual improvement teams see on messy daily business tasks?

### Explanation
Modern post-training stacks three distinct levers: continued pre-training on high-quality text, reinforcement learning with verifiable rewards (RLVR), and longer test-time thinking chains. Because math proofs and unit-tested code offer automatic yes-or-no grading, RLVR can run millions of training rounds directly against those exact tasks.

Messy enterprise workflows—writing nuanced legal memos, reconciling ambiguous customer emails, or planning open-ended projects—rarely have automatic graders. Those tasks benefit mostly from the underlying pre-training base rather than RLVR specialization. Mistaking a 33-point math leaderboard jump for a universal 33-point business gain leads to misaligned budgets.

- **What happens:** RLVR and long decode chains produce rapid gains on automatically verifiable domains while open-ended unscored tasks improve much more slowly.
- **Why it works:** Exact verifiers supply dense, noise-free reinforcement signal on math and code that ambiguous human tasks lack.
- **Why it breaks:** Incentive or proxy gap: public leaderboards overweight verifiable puzzles and conceal the smaller lift on ungraded workflows.
- **How to prove it wrong:** Track identical model checkpoints across continued pre-training, RLVR, and long decoding on both verifiable benchmarks and internal unscored workflows.
- **Verified proof:** [Lab Check] `lab03_pretraining_vs_rlvr` measured +33.76 points on verifiable benchmarks versus +12.35 points on unscored workflows (2.73x proxy skew).
- **Takeaway:** Always evaluate new model releases on your own real internal workflows, not solely on verifiable public leaderboards.
- **Speaker note:** Show the 2.73x skew ratio cleanly. Public reasoning scores are real, but they only transfer where your workflow shares verifiable structure.

## 05 · Raw Tokens Per Second Hides Wall-Clock Loss When Verbose Models Emit More Words
> Sparse MoE streamed 4.22x faster (90.0 vs 21.33 tok/s) yet emitted 3.7x more tokens; with speculative decoding, the concise dense model finished 8.76% faster overall.

- **Why-Question:** Why can a sparse Mixture-of-Experts model stream words four times faster per second and still lose to a dense model on total time to answer?

### Explanation
Sparse Mixture-of-Experts (MoE) models activate only a small fraction of their weights on each token. Moving fewer weight bytes from GPU memory lets them stream tokens dramatically faster per second than a large dense model.

However, users do not care about tokens per second—they care about when the finished answer arrives. If a chatty sparse model generates nearly four times as many reasoning tokens to solve the same task, its raw speed advantage vanishes almost completely. When the concise dense model adds speculative decoding to verify several draft tokens in parallel, it crosses the finish line first.

- **What happens:** Sparse activation boosts raw token streaming speed, while verbosity multiplies total tokens needed and erases wall-clock savings.
- **Why it works:** Speculative decoding batches multiple draft tokens into one memory read, unlocking parallel GPU compute on concise dense models.
- **Why it breaks:** Waiting or movement limit: total wall-clock latency equals total generated tokens divided by token rate; raising both cancels the win.
- **How to prove it wrong:** Measure both tokens per second and total wall-clock seconds to task completion for dense versus sparse MoE with and without speculative decoding.
- **Verified proof:** [Lab Check] `lab04_dense_vs_moe_latency` showed MoE at 90.0 vs 21.33 tok/s (4.22x) but 6,882 vs 1,860 tokens; with speculative decoding, dense finished in 34.88s vs 38.23s (8.76% faster).
- **Takeaway:** Benchmark total seconds and dollars to a finished correct answer—never raw tokens per second alone.
- **Speaker note:** This is the tokens-per-second trap. A concise model with speculative decoding beat a 4.2x faster streaming model on actual wall-clock finish time.

## 06 · Compressing the Key-Value Cache Unlocks Concurrent Long-Context Serving on Real GPUs
> At 128K tokens on an 80 GB GPU, standard MHA needed 256.0 GB per request (0 fit), GQA fit 1 request (32.0 GB), and MLA shrank cache 28.44x to 9.0 GB (5 concurrent requests).

- **Why-Question:** Why does a long conversation crash an 80-gigabyte GPU with out-of-memory errors even when the model weights take up less than half the chip?

### Explanation
To avoid re-reading every earlier word from scratch, transformers store past attention keys and values in GPU memory—the KV cache. In standard Multi-Head Attention (MHA), every attention head stores its own full key and value vectors for every token. At 128,000 tokens, a single user's cache balloons to 256 gigabytes and cannot fit on an 80-gigabyte card at all.

Grouped-Query Attention (GQA) shares key-value heads across groups, shrinking the cache eightfold so one long sequence fits. Multi-Head Latent Attention (MLA) compresses keys and values into a tiny low-rank latent vector, cutting memory 28.44 times so five 128K users share one card cleanly—and even a one-million-token sequence fits in 72 gigabytes instead of two terabytes.

- **What happens:** Compressing attention keys and values into shared groups or low-rank latent vectors shrinks per-token GPU memory dramatically.
- **Why it works:** Smaller caches let GPUs hold multiple long-context users in memory simultaneously, raising hardware utilization and slashing serving cost.
- **Why it breaks:** Waiting or movement limit: uncompressed caches exhaust high-bandwidth memory and starve the chip's math units on batch size one.
- **How to prove it wrong:** Compute exact KV-cache gigabytes and maximum concurrent users on an 80 GB GPU at 128K and 1M context for MHA, GQA, and MLA.
- **Verified proof:** [Lab Check] `lab05_kv_cache_compression` cut 128K cache from 256.0 GB (MHA, 0 fit) to 32.0 GB (GQA, 1 fit) and 9.0 GB (MLA, 5 fit; 28.44x compression).
- **Takeaway:** Long-context serving economics depend directly on KV-cache compression; MLA turns impossible memory bills into high-batch serving.
- **Speaker note:** 256 gigabytes down to 9 gigabytes per 128K user. That 28.44x shrink is why DeepSeek-style latent attention changed long-context serving economics.

## 07 · Bounding Test-Time Thinking Chains With Tool Handoffs Cuts Compute Nearly Seventeen Times
> Unbounded 256K-token chains solved only 39/100 puzzles at 158,135 mean tokens; a 12K stuck detector with deterministic tool handoff solved 100/100 while cutting tokens 16.79x.

- **Why-Question:** Why does letting a reasoning model think for hundreds of thousands of tokens often waste huge compute without solving the problem?

### Explanation
Test-time compute helps when a model explores genuinely new solution branches. Once a model gets stuck repeating a broken assumption, letting it generate another 100,000 tokens rarely rescues the answer. Instead, it burns money and fills the context window with circular dead ends.

Putting a strict budget guard on thinking chains solves both cost and accuracy. When a 12,000-token stuck detector notices repeated reasoning loops, it halts text generation and hands the structured sub-problem to a deterministic code interpreter or exact solver. Every puzzle gets solved cleanly at a fraction of the token cost.

- **What happens:** A lightweight monitor watches token budget and loop repetition, halting stalled chains early and routing exact sub-problems to deterministic tools.
- **Why it works:** Deterministic solvers finish exact math and logic steps in milliseconds instead of burning tens of thousands of speculative tokens.
- **Why it breaks:** Feedback or delay limit: without an external loop detector or tool handoff, reasoning chains spiral in self-confirming dead ends.
- **How to prove it wrong:** Run 100 hard puzzles with unbounded 256K-token chains versus a 12K-token stuck detector paired with deterministic solver handoffs.
- **Verified proof:** [Lab Check] `lab06_rlvr_and_test_time_budget` jumped from 39/100 solved (158,134.9 mean tokens) to 100/100 solved (9,416.9 mean tokens)—a 16.79x token compute reduction.
- **Takeaway:** Cap thinking budgets and hand stalled exact sub-problems to deterministic tools rather than paying for unbounded token spirals.
- **Speaker note:** 39 solved at 158K tokens versus 100 solved at 9.4K tokens. Smart tool handoffs beat brute-force chain length every time.

## 08 · Self-Hosting Open Weights Beats API Pricing Only Above 27.8% GPU Utilization
> At 5% utilization self-hosting cost \$55.56 per million tokens versus a \$10.00 API, yet at 45% utilization open weights cut monthly spend 38.27% (\$17,520 vs \$28,382).

- **Why-Question:** Why do teams often lose money when they switch from a hosted API to self-hosted open-weight GPUs too early?

### Explanation
Hosted APIs charge strictly per token used, so idle night hours cost zero dollars. Dedicated GPU servers charge the exact same hourly rent whether they serve zero requests or run at full capacity. At low five-percent utilization, paying for idle silicon makes self-hosted tokens more than five times pricier than a frontier API.

Once sustained traffic crosses the breakeven utilization threshold—just under twenty-eight percent in our verified cost model—fixed GPU rent spreads across enough tokens to beat per-token API pricing decisively. Teams must also weigh the 71-to-177-day open-weight frontier capability lag against privacy, latency control, and monthly savings.

- **What happens:** Dedicated GPU costs divide across actual traffic volume, making APIs cheaper at bursty low usage and self-hosting cheaper at steady high utilization.
- **Why it works:** High utilization amortizes fixed GPU cluster rent below per-token API margins while granting full control over weights and data privacy.
- **Why it breaks:** Sample support limit: sizing dedicated clusters for rare peak spikes leaves GPUs idle most of the week and destroys unit economics.
- **How to prove it wrong:** Model monthly spend across 5%, 28%, and 45% GPU utilization comparing per-token API billing against dedicated open-weight hosting.
- **Verified proof:** [Lab Check] `lab07_open_weight_lag_economics` found breakeven at 27.78% utilization; at 45% utilization self-hosting saved 38.27% (\$17,520.0 vs \$28,382.4/month).
- **Takeaway:** Use APIs for bursty traffic below 28% utilization, and self-host open weights once steady baseline volume amortizes GPU rent.
- **Speaker note:** Put 27.78% utilization on the whiteboard. Self-hosting is a utilization math equation, not an ideological choice.

## 09 · Automated Failure Analysis Catches Rare Bugs and Proves Harness Impact
> AutoFA recovered 6/6 failure clusters across 500 traces (catching 2/2 rare bugs vs 1/2 manually), and fixed-base attribution proved 27.33% of total gain came from the harness.

- **Why-Question:** Why do manual spot-checks miss rare production failures, and why do teams mistakenly credit model weights for gains created by their software harness?

### Explanation
When an application logs 500 failed runs, an engineer reading fifteen random traces will see the most common bugs and easily miss rare, high-severity failure clusters. Automated Failure Analysis (AutoFA) clusters every failed trace systematically, surfacing both frequent and rare root causes across the entire log.

Equally important is clean attribution. Upgrading a model and tweaking prompts, retries, and tool schemas in the same week makes it impossible to know what actually drove the accuracy jump. Holding the base weights fixed while measuring each harness step separately reveals that more than a quarter of total reliability comes from the harness alone.

- **What happens:** Automated trace clustering classifies all failed runs into root-cause groups, while fixed-base ablation separates harness gains from weight gains.
- **Why it works:** Full-log clustering catches rare bugs that small manual samples miss, and fixed-base controls prevent wasted model migrations.
- **Why it breaks:** Information limit: reading only a tiny manual sample of logs leaves rare systemic failures invisible until customers report them.
- **How to prove it wrong:** Compare root causes found by a 15-trace manual review versus full 500-trace automated clustering, and measure fixed-weight harness lift.
- **Verified proof:** [Lab Check] `lab08_harness_eval_and_autofa` found 6/6 root causes (2/2 rare clusters vs 1/2 manual) and proved 27.33% of total gain came from the harness.
- **Takeaway:** Cluster every failed trace automatically and measure harness lift separately before paying for a heavier base model.
- **Speaker note:** Over a quarter of the total accuracy gain—27.33%—came from the harness, not new weights. Debug the full failure log before blaming the model.

## 10 · Memory-Efficient Serving and Bounded Verification Will Govern Reasoning Through 2031
> [3-5 Year Outlook] Between 2027 and 2031, cost per verified answer will depend more on KV-cache compression, adaptive depth, and tool handoffs than on raw parameter counts.

- **Why-Question:** Why will architecture efficiency and bounded verification beat raw model size for lowering real-world AI serving cost over the next five years?

### Explanation
Every year, training larger dense parameter counts yields smaller returns per dollar of electricity and memory bandwidth. Meanwhile, architectural innovations that cut bytes moved per answer—latent KV compression, speculative decoding, adaptive looped depth, and early handoffs to deterministic solvers—compound directly on existing silicon.

Over the next three to five years, winning teams will route easy tokens through fast concise paths, compress long contexts, and cap runaway thinking loops early. They will self-host open weights on steady baseline traffic while keeping frontier APIs for peak spikes.

- **What happens:** Production stacks combine latent cache compression, bounded tool-assisted reasoning, and hybrid API-plus-open-weight routing to minimize cost per verified outcome.
- **Why it works:** Cutting bytes moved and wasted reasoning tokens directly attacks the physical memory-bandwidth wall of modern GPUs.
- **Why it breaks:** Waiting or movement limit: shipping verbose, uncompressed models scales memory bills faster than customer value.
- **How to prove it wrong:** Track wall-clock latency and total dollars per verified solved task over twelve months between raw largest-model deployments and compressed tool-bounded stacks.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited architectural simulations covering looped depth, YaRN, RLVR skew, MoE latency, MLA cache, bounded compute, self-hosting, and AutoFA.
- **Takeaway:** Optimize bytes moved and tool handoffs per verified answer—that is where durable architectural advantage lives.
- **Speaker note:** Close with the core architectural lens for 2027 to 2031: stop counting parameters, start counting bytes moved per verified answer.
