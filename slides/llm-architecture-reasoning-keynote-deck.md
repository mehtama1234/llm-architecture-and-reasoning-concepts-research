<!-- AUTO-GENERATED FROM content/first-principles-canonical.md — DO NOT EDIT BY HAND -->
# LLM Architecture and Verifiable Reasoning: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Sebastian Raschka Architecture Series + Frontier Reasoning Systems

---

## Slide 01 · LLM Architecture and Verifiable Reasoning: First-Principles Canonical Reference

*How memory bandwidth, sparse routing, and test-time verification govern modern language models. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

- **Source of Truth:** `content/first-principles-canonical.md`
- **Scope:** 10 first-principles modules with verified local lab checks

<!-- Speaker Notes: Open by stating the core physical limit before showing any math or architecture names. -->

---

## Slide 02 · Five Plain Steps Explain How LLM Architecture and Verifiable Reasoning Works

*How memory bandwidth, sparse routing, and test-time verification govern modern language models. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

**Why-Question:** Why should someone with zero background start with physical limits instead of memorizing formulas in LLM Architecture and Verifiable Reasoning?

- **What happens:** Step 1 defines the real task. Step 2 measures the baseline. Step 3 changes one rule at a time. Step 4 checks where that rule breaks. Step 5 verifies the gain on unseen tests.
- **Why it works:** Everyday cause-and-effect steps reveal the exact mechanism before introducing technical names or equations.
- **Why it breaks:** Information limit: skipping plain mechanisms hides assumptions and causes teams to copy brittle recipes that fail outside demos.
- **Disproof test:** Ask a newcomer to explain why a module fails after reading only the five steps and check if they predict the lab outcome.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU labs and 8 structured concept briefs in this repository pass automated verification.
- **Takeaway:** Start with the physical bottleneck and the disproof test before trusting any benchmark score.

<!-- Speaker Notes: Emphasize the takeaway: Start with the physical bottleneck and the disproof test before trusting any benchmark score. -->

---

## Slide 03 · Reading fifteen failed logs miss the real reason an AI agent breaks

*When an AI agent fails five hundred times, reading fifteen random logs catches common errors but misses rarer failure groups that cause outages.*

**Why-Question:** Why does reading fifteen failed logs miss the real reason an AI agent breaks?

- **What happens:** Log structured inputs, tool outputs, and failure signals for every failed agent run. Run automated failure-analysis clustering across 100% of failed traces.
- **Why it works:** Full-trace clustering eliminates sampling blind spots across rare root causes, while stage attribution prevents teams from mistaking prompt or tool-harness fixes for weight improvements.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Failure clustering only sees defects that are logged and flagged as failures; silent factual errors without automated checks remain invisible.
- **Disproof test:** A team upgrades their model weights and tool harness together, sees a 15-point jump, and attributes all gains to the new weights. Running fixed-base stage attribution separates how much came from the harness.
- **Verified proof:** [Lab Check] lab01_looped_transformers measured base layers = 78; looped layer passes = 106. Reusing 28 middle layers saves 26.42% weight memory vs.
- **Takeaway:** Reusing 28 middle layers saves 26.42% weight memory vs.

<!-- Speaker Notes: Emphasize the takeaway: Reusing 28 middle layers saves 26.42% weight memory vs. -->

---

## Slide 04 · A model that streams four times faster still finish a task slower

*On a local machine, generating each token waits on reading model weights from memory.*

**Why-Question:** Why can a model that streams four times faster still finish a task slower?

- **What happens:** Measure active weight bytes loaded per decode step for dense versus sparse MoE architectures. Record total reasoning plus answer tokens required to solve representative multi-step tasks.
- **Why it works:** Wall-clock seconds per correct answer accounts for both memory-bandwidth read speed and total generated reasoning tokens, exposing verbosity traps hidden by raw streaming speed.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). At high multi-user batch sizes, serving shifts from memory-bandwidth-bound to compute-bound, changing the dense-versus-MoE crossover point.
- **Disproof test:** A benchmark table highlights a 4x tokens-per-second win for Model B. Checking total tokens emitted per solved task immediately exposes whether end-to-end wall-clock latency actually improved.
- **Verified proof:** [Lab Check] lab02_positional_embeddings measured train context tokens = 8192; absolute 1m fidelity = 0.05. At 1M tokens (128x past an 8K training boundary), unscaled RoPE fidelity collapses to 0.0032.
- **Takeaway:** At 1M tokens (128x past an 8K training boundary), unscaled RoPE fidelity collapses to 0.0032.

<!-- Speaker Notes: Emphasize the takeaway: At 1M tokens (128x past an 8K training boundary), unscaled RoPE fidelity collapses to 0.0032. -->

---

## Slide 05 · Long conversations run out of GPU memory before compute maxes out

*To avoid recomputing past words on every step, models save key and value tables in GPU memory.*

**Why-Question:** Why do long conversations run out of GPU memory before compute maxes out?

- **What happens:** Measure free GPU HBM remaining after loading model weights. Replace full per-head KV storage with grouped heads (GQA) or a shared low-rank latent vector (MLA).
- **Why it works:** Compressing per-token KV storage by 8x to 28x keeps long-context sequences inside fast High-Bandwidth Memory (HBM), preventing out-of-memory failures and unlocking higher batch sizes.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). Extreme latent compression or aggressive KV quantization can degrade exact needle retrieval if the rank drops below the task's information density.
- **Disproof test:** An architect sizes a long-context cluster using only weight memory. Adding 128K-token MHA KV cache math proves the server will run out of memory on sequence one.
- **Verified proof:** [Lab Check] lab03_pretraining_vs_rlvr measured base v1 verifiable score = 52.00; base v2 pretraining only score = 60.06. Combining continued pre-training (+8.06 pts), RLVR (+11.5 pts), and 25x decode tokens (+14.2 pts) lifts verifiable benchmarks by +33.76 pts.
- **Takeaway:** Combining continued pre-training (+8.06 pts), RLVR (+11.5 pts), and 25x decode tokens (+14.2 pts) lifts verifiable benchmarks by +33.76 pts.

<!-- Speaker Notes: Emphasize the takeaway: Combining continued pre-training (+8.06 pts), RLVR (+11.5 pts), and 25x decode tokens (+14.2 pts) lifts verifiable benchmarks by +33.76 pts. -->

---

## Slide 06 · Running the same middle layers twice sometimes save work and sometimes waste it

*Running the same middle layers twice adds extra thinking steps without storing extra weights.*

**Why-Question:** Why does running the same middle layers twice sometimes save work and sometimes waste it?

- **What happens:** Store a compact set of decoder layer weights in GPU memory. Route intermediate token activations back through the designated middle layers for a second or third pass.
- **Why it works:** Weight reuse holds memory footprint fixed while applying additional sequential transformations per token, allowing harder reasoning steps to settle in fewer output tokens.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). Fixed-count looping wastes compute on easy tokens that do not need extra passes and cannot stop runaway reasoning loops on its own.
- **Disproof test:** A team claims a looped model is cheaper because it emits 15% fewer tokens. Multiplying emitted tokens by 1.36x layer passes per token reveals whether total compute actually rose or fell.
- **Verified proof:** [Lab Check] lab04_dense_vs_moe_latency measured dense raw tok s = 21.33; moe raw tok s = 90.00. Sparse MoE streams 4.22x faster (90.0 vs.
- **Takeaway:** Sparse MoE streams 4.22x faster (90.0 vs.

<!-- Speaker Notes: Emphasize the takeaway: Sparse MoE streams 4.22x faster (90.0 vs. -->

---

## Slide 07 · When does self-hosting an open-weight model beat paying a closed frontier API

*Over two and a half years, leading open-weight models have consistently launched two to six months behind the top closed models.*

**Why-Question:** When does self-hosting an open-weight model beat paying a closed frontier API?

- **What happens:** Measure benchmark adequacy of current open-weight models on internal domain tasks. Measure peak server tokens per second and average hourly traffic utilization.
- **Why it works:** Modeling fixed hourly GPU rent against variable API spend reveals the exact utilization breakeven point where self-hosting wins financially.
- **Why it breaks:** Sample support limit (rare real-world cases absent from training data break generalization). Sudden traffic spikes or tasks needing capabilities only present in the latest closed frontier release still require hybrid API routing.
- **Disproof test:** An engineering lead insists self-hosting open weights is always cheaper than APIs. Plugging a 5% average daytime utilization into hourly GPU rent proves self-hosting costs 5.5x more until volume grows.
- **Verified proof:** [Lab Check] lab05_kv_cache_compression measured free kv hbm gb = 48.00; mha 128k gb per seq = 256.00. At 128K tokens on an 80 GB GPU (48 GB free for KV), MHA needs 256.0 GB/sequence (0 concurrent.
- **Takeaway:** At 128K tokens on an 80 GB GPU (48 GB free for KV), MHA needs 256.0 GB/sequence (0 concurrent.

<!-- Speaker Notes: Emphasize the takeaway: At 128K tokens on an 80 GB GPU (48 GB free for KV), MHA needs 256.0 GB/sequence (0 concurrent. -->

---

## Slide 08 · Language models lose track of word order past their training length

*Attention compares word vectors without knowing where they sit in a document.*

**Why-Question:** Why do language models lose track of word order past their training length?

- **What happens:** Group each query and key vector into adjacent coordinate pairs. Rotate each pair by an angle proportional to token slot times its frequency band.
- **Why it works:** Separating high-frequency local bands from low-frequency long-range bands prevents phase wrap-around collisions while preserving crisp nearby syntax matching.
- **Why it breaks:** Boundary constraint (hard physical, safety, or precision walls reject invalid states). Even with clean positional angles, softmax attention still dilutes signal when hundreds of thousands of irrelevant tokens crowd the context window.
- **Disproof test:** A vendor advertises 1M-token context by linearly scaling all RoPE frequencies. Measuring local code syntax accuracy alongside 1M-token retrieval exposes whether uniform stretching blurred nearby token order.
- **Verified proof:** [Lab Check] lab06_rlvr_and_test_time_budget measured puzzles tested = 100; unbounded solved = 39. Unbounded 256K-token chains solved only 39/100 puzzles at 158134.9 mean tokens.
- **Takeaway:** Unbounded 256K-token chains solved only 39/100 puzzles at 158134.9 mean tokens.

<!-- Speaker Notes: Emphasize the takeaway: Unbounded 256K-token chains solved only 39/100 puzzles at 158134.9 mean tokens. -->

---

## Slide 09 · Why did reasoning benchmarks jump faster than base model loss after GPT-4o

*Pre-training loss measures how accurately a base model predicts the next word across broad text.*

**Why-Question:** Why did reasoning benchmarks jump faster than base model loss after GPT-4o?

- **What happens:** Record held-out log-perplexity of the pre-trained base checkpoint. Apply verifiable-reward post-training on math and code checkers.
- **Why it works:** Separating base-model loss from post-training and token budget reveals whether a score jump. Transfers to unscored real-world workflows or stays narrow to scored math and coding tests.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). Without fixed-base stage controls, public leaderboard charts confound base pre-training, post-training methods, and inference token budgets on one axis.
- **Disproof test:** A benchmark chart shows a 30-point jump over last year's model. Normalizing by decode tokens per answer and testing on unscored enterprise files separates genuine base progress from token-budget expansion.
- **Verified proof:** [Lab Check] lab07_open_weight_lag_economics measured api cost per m tokens usd = 10.00; self hosted 5pct util usd per m = 55.56. At 5% utilization self-hosting costs $55.56/1M tokens (more expensive than $10.0 API).
- **Takeaway:** At 5% utilization self-hosting costs $55.56/1M tokens (more expensive than $10.0 API).

<!-- Speaker Notes: Emphasize the takeaway: At 5% utilization self-hosting costs $55.56/1M tokens (more expensive than $10.0 API). -->

---

## Slide 10 · Reasoning models sometimes burn 256,000 tokens and still fail a simple puzzle

*Verifiable reward training grades candidate solutions with exact code tests or math checkers instead of human guesses.*

**Why-Question:** Why do reasoning models sometimes burn 256,000 tokens and still fail a simple puzzle?

- **What happens:** Generate multiple candidate reasoning traces per training prompt. Score each trace with an isolated compiler, unit test, or exact math verifier.
- **Why it works:** Exact verifier signals eliminate subjective reward hacking during training. Runtime stuck cutoffs halt non-productive token loops and route hard constraint search to fast exact tools.
- **Why it breaks:** Feedback or delay limit (delayed or noisy signals let small errors compound before correction). RLVR requires tasks with verifiable outcomes; applying it where no exact checker exists reintroduces proxy reward hacking.
- **Disproof test:** A team raises the max reasoning token cap from 16K to 256K to fix hard failures. Measuring marginal solve rate per 10K tokens exposes where runaway loops burn budget with zero gain.
- **Verified proof:** [Lab Check] lab08_harness_eval_and_autofa measured total failed traces = 500; manual spot check sample = 15. AutoFA recovered all 6/6 systemic failure clusters across 500 traces (including 2/2 rare failure modes vs.
- **Takeaway:** AutoFA recovered all 6/6 systemic failure clusters across 500 traces (including 2/2 rare failure modes vs.

<!-- Speaker Notes: Emphasize the takeaway: AutoFA recovered all 6/6 systemic failure clusters across 500 traces (including 2/2 rare failure modes vs. -->

---

## Slide 11 · Memory Bandwidth and Test-Time Verification Will Govern Reasoning Gains Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, serving cost per verified answer will depend more on key-value cache size and routing balance than on total weight count.*

**Why-Question:** Why does shrinking memory traffic per generated word matter more than shrinking total math operations during serving?

- **What happens:** Generating one word at a time reads billions of stored weights and past attention keys from memory for just a few math steps.
- **Why it works:** Grouped attention, sparse expert routing, and quantized caches cut the bytes moved per word so chips stay busy.
- **Why it breaks:** Waiting or movement limit: if sparse experts route unevenly across chips, fast processors sit idle waiting for the busiest chip.
- **Disproof test:** Measure words per second and energy per solved task as context length grows from four thousand to sixty-four thousand words.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited first-principles modules and 8 deterministic local lab checks.
- **Takeaway:** Optimize bytes moved per verified answer, not parameter counts on a spec sheet.

<!-- Speaker Notes: Emphasize the takeaway: Optimize bytes moved per verified answer, not parameter counts on a spec sheet. -->
