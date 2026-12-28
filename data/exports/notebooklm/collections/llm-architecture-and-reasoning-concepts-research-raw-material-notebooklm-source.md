# llm-architecture-and-reasoning-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 67

## Source: `raw-material/auto-ingested/https-magazine-sebastianraschka-com.txt`

SOURCE_URL: https://magazine.sebastianraschka.com/

Ahead of AI | Sebastian Raschka, PhD | Substack Ahead of AI I write Ahead of AI to help you keep up with machine learning research. I focus on large language models, picking out the developments I think are worth your time and explaining them in enough depth for you to use the ideas in your own work. By Sebastian Raschka · Over 245,000 subscribers Subscribe By subscribing, you agree to Substack&#x27;s Terms of Use , and acknowledge its Information Collection Notice and Privacy Policy . Browse articles first “Sebastian is an incredible educator and always has invaluable insights--do keep up with his work!”...” Hugh Zhang , The Gradient “All the latest scoop on AI from one of the best educators out there!”...” Sairam Sundaresan , Gradient Ascent This site requires JavaScript to run correctly. Please turn on JavaScript or unblock scripts

## Source: `raw-material/frontier-sources/automated-failure-analysis-and-harness-eval-2026.md`

---
source_id: "frontier:automated-failure-analysis-and-harness-eval-2026"
title: "Automated Failure Analysis (NVIDIA AutoFA), Stage Ablations, and Agent Harness Engineering (2026)"
authors: ["Seph Mard (NVIDIA Research)", "Sebastian Raschka"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-30-seph-mard-334986104833.md"
  - "raw-material/uploaded/linkedin/2026-11-23-sebastian-raschka-phd-613363310592.md"
  - "raw-material/uploaded/linkedin/2026-12-09-sebastian-raschka-phd-741757841408.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Automated Failure Analysis and Agent Harness Engineering (2026)

## 1. NVIDIA AutoFA (`[Practitioner Post]`)
- Released open-source by NVIDIA Research (Nov 30, 2026), **AutoFA** automatically analyzes failed agent and model runs to cluster recurring root failure modes across large evaluation traces instead of relying on manual spot-checking.

## 2. Isolating Base Weights vs. Post-Training vs. Harness
- Without fixed-base controls (such as evaluating Base -> Supervised Fine-Tuning (SFT) -> Direct Preference Optimization (DPO) -> RLVR -> Agent Harness on the same checkpoint family), teams cannot tell whether gains came from weights, test-time token budgets, or prompt/tool harnesses.
- Unscored messy enterprise workflows (such as clinical or governance case files) degrade silently when evaluations track only public verifiable benchmarks.

## Source: `raw-material/frontier-sources/dense-vs-moe-and-wall-clock-token-trap-2026.md`

---
source_id: "frontier:dense-vs-moe-and-wall-clock-token-trap-2026"
title: "Dense vs. Sparse MoE Local Serving, Speculative Decoding, and the Tokens-Per-Second Trap (2026)"
authors: ["Sebastian Raschka", "Meta AI", "Qwen Team", "Surogate Benchmarks"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Dense vs. Sparse MoE Serving and the Tokens-Per-Second Trap (2026)

## 1. Bandwidth-Bound Decode Physics (`[Practitioner Post]`)
- Single-user local decode is memory-bandwidth-bound: dense models read every parameter per generated token, while sparse Mixture-of-Experts (MoE) models read only active experts.
- On DGX Spark NVFP4 single-user benchmarks: **13.0 tokens/second** on 27B dense (Qwen3.8-27B) versus **70.4 tokens/second** on 35B-A3B MoE.

## 2. The Verbosity Trap: Raw tok/s vs. Wall-Clock Time Per Answer
- Meta Muse Glimmer 1.5 (<40B dense, 1M context) streamed slower than Qwen4 35B-A3B MoE (~4x–4.6x slower in raw tok/s), yet Qwen4 emitted **~3.7x to 4x more output tokens** (278.7k vs. 74.5k on Artificial Analysis).
- On a 64 GB M5 Pro MacBook Pro across 10 multi-step security-governance SQL graph tasks:
  - **Qwen4 35B-A3B:** 88 tok/s, 89% reasoning tokens (297k–354k tok/answer), **5/10** accuracy in **3m 43s/task**.
  - **Muse Glimmer 1.5:** 46 tok/s, 54% reasoning tokens (186k/answer), **9/10** exact matches in **2m 37s/task**.
- **Speculative decoding narrows dense lag:** DFlash-2 (+3 GB memory) sped Muse up **2x–4x**; Multi-Token Prediction (MTP) lifted Qwen3.8-27B from **13.0 to 29.1 tok/s** and sped Qwen4 up **2x**.

## Source: `raw-material/frontier-sources/kv-cache-compression-and-long-context-memory-2026.md`

---
source_id: "frontier:kv-cache-compression-and-long-context-memory-2026"
title: "KV-Cache Memory Explosion, GQA, Multi-Head Latent Attention (MLA), and Offloading (2026)"
authors: ["Ainslie et al.", "DeepSeek-AI", "Sebastian Raschka"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
  - "https://arxiv.org/abs/2305.13245"
  - "https://arxiv.org/abs/2405.04434"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# KV-Cache Compression and Long-Context Memory Budgets (2026)

## 1. Physical Memory Wall (`[Published Paper]`)
- Standard Multi-Head Attention (MHA) stores full key and value vectors for every head, layer, and token in the prompt, causing Key-Value (KV) cache memory to grow linearly with sequence length and batch size.
- At 128K to 1M tokens, uncompressed MHA KV caches exceed single-accelerator High-Bandwidth Memory (HBM), capping concurrent batch size at 1 or triggering Out-Of-Memory (OOM) failure.

## 2. Compression Mechanisms
- **Grouped-Query Attention (GQA, `arXiv:2305.13245`):** Shares key-value heads across groups of query heads (e.g., 8:1 reduction in KV bytes).
- **Multi-Head Latent Attention (MLA, `arXiv:2405.04434`):** Projects keys and values into a low-rank latent vector before caching, cutting KV memory by 10x–20x while preserving expressivity.
- **Offloading trade-off (`[Practitioner Post]`):** Offloading n-gram lookup tables to host RAM preserves local serving speed, whereas offloading active MoE experts over PCIe collapses throughput.

## Source: `raw-material/frontier-sources/looped-transformers-and-depth-reuse-2026.md`

---
source_id: "frontier:looped-transformers-and-depth-reuse-2026"
title: "Looped Transformers and Weight-Reuse Depth Scaling (GLM-5.4, Inkling 2 Mini, Universal Transformers)"
authors: ["Sebastian Raschka", "Z.ai", "Thinking Machines Lab", "Dehghani et al.", "Yang et al."]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-25-sebastian-raschka-phd-505784164352.md"
  - "https://arxiv.org/abs/1807.03819"
  - "https://arxiv.org/abs/2311.12424"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Looped Transformers and Weight-Reuse Depth Scaling (2026)

## 1. Core Mechanism
A looped transformer runs a subset (or all) of its decoder layers more than once before predicting the next token, reusing the exact same weights on each pass to refine intermediate activations without storing additional parameter weights.

## 2. Verified 2026 Architectures (`[Practitioner Post]`)
- **GLM-5.4 (Nov 2026):** Contains 78 decoder layers and runs its middle 28 layers twice, yielding **106 layer applications per token** (roughly **+36% more layer work per token** from 78 layers of stored weights).
- **Inkling 2 Mini (Thinking Machines Lab, Nov 2026):** Runs its middle 12 layers three times per token.
- **Gallery count:** Sebastian Raschka counts 5 looped transformers in his 2026 Large Language Model (LLM) Architecture Gallery.

## 3. Controlled 30B Ablation and Accounting Trap
- Z.ai compared a looped and unlooped 30-billion-parameter (30B) model with identical parameters and ~10% more training compute for the loop:
  - On **MMLU-Pro**, the looped model emitted **14.9% fewer tokens** for **+3.4 points**, spending ~10% more total layer work per correct answer.
  - On **AIME25**, it emitted **2% fewer tokens**, gained **+11.3 points**, and spent **~16% less total work per correct answer**.
- Across 5 benchmarks, looping saved total work per correct answer on 1 task and spent 2% to 11% more on the other 4.
- **Key lesson:** Tokens per answer are no longer equal units across models; teams must budget looped models by **total layer work per correct answer**.

## Source: `raw-material/frontier-sources/open-weight-lag-and-self-hosted-economics-2026.md`

---
source_id: "frontier:open-weight-lag-and-self-hosted-economics-2026"
title: "Quantifying the 2-to-6-Month Open-Weight Frontier Lag and Self-Hosted Economics (2026)"
authors: ["Sebastian Raschka"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-03-sebastian-raschka-phd-015804624896.md"
  - "raw-material/uploaded/linkedin/2026-07-26-sebastian-raschka-phd-318129819648.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Open-Weight Frontier Lag and Self-Hosted Economics (2026)

## 1. Measured 2.5-Year Lag (`[Practitioner Post]`)
- Measuring each open-weight model on its public release date against the earliest proprietary model matching its Artificial Analysis Progress Index v1 score:
  - **Llama 3.1 405B:** 71 days behind frontier.
  - **DeepSeek-R1:** 130 days behind frontier.
  - **Kimi K3:** 95 days behind frontier.
  - **Kimi K3.1 Pro:** 93 days (~3 months) behind frontier (up from 64 days at Nov 4 launch).
  - **Amazon Ergo (US open-weight leader):** 175–177 days (~6 months) behind frontier.
- Across 2.5 years, flagship open-weight releases consistently sit **2 to 6 months** behind the proprietary frontier, with a ~3-month gap between Chinese and US open-weight leaders as of December 2026.

## 2. Production Decision Boundary
- Enterprises choose self-hosted open weights when fixed-budget score-per-dollar, strict data residency, and predictable latency outweigh a 3-to-6-month peak benchmark lag.

## Source: `raw-material/frontier-sources/positional-embeddings-rope-to-1m-context-2026.md`

---
source_id: "frontier:positional-embeddings-rope-to-1m-context-2026"
title: "Positional Embeddings from Additive Vectors to RoPE, YaRN, and 1M-Token Context"
authors: ["Sebastian Raschka", "Su et al.", "Peng et al.", "Meta AI"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-15-sebastian-raschka-phd-201582661632.md"
  - "raw-material/uploaded/linkedin/2026-12-20-sebastian-raschka-phd-849837572096.md"
  - "https://arxiv.org/abs/2104.09864"
  - "https://arxiv.org/abs/2309.00071"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Positional Embeddings from Additive Vectors to RoPE, YaRN, and 1M-Token Context

## 1. Mechanism Evolution (`[Published Paper / Practitioner Post]`)
- **Early Transformers / GPT:** Added learned or sinusoidal absolute position vectors directly to token embeddings, which degraded sharply past the maximum training length.
- **Rotary Position Embedding (RoPE, `arXiv:2104.09864`):** Rotates query and key pairs by position-dependent angles so attention dot products depend only on relative token distance.
- **YaRN (`arXiv:2309.00071`) and frequency scaling:** Rescales high-frequency and low-frequency rotation bands differently to extend context windows from 4K–8K to 128K and 1M tokens without erasing local syntax precision.
- **Late-2026 production anchor:** Meta Muse Glimmer 1.5 (Dec 2026) kept the exact Muse Glimmer 1.0 weight architecture while extending context length to **1 million tokens**.

## Source: `raw-material/frontier-sources/pretraining-scaling-vs-rlvr-inflection-2026.md`

---
source_id: "frontier:pretraining-scaling-vs-rlvr-inflection-2026"
title: "Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Benchmark Inflection (2026)"
authors: ["Sebastian Raschka", "Hoffmann et al.", "DeepSeek-AI"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-23-sebastian-raschka-phd-613363310592.md"
  - "raw-material/uploaded/linkedin/2026-12-09-sebastian-raschka-phd-741757841408.md"
  - "https://arxiv.org/abs/2203.15556"
  - "https://arxiv.org/abs/2501.12948"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Pre-Training Scaling Laws vs. Post-GPT-4o RLVR Inflection (2026)

## 1. Pre-Training Is Still Not Plateauing (`[Practitioner Post]`)
- Sebastian Raschka (Nov 23 and Dec 9, 2026) compared base-model held-out code log-perplexity against Artificial Analysis Progress Index scores (MMLU-Pro, AIME 2024, LiveCodeBench).
- Base pre-training loss continues improving steadily, establishing the knowledge and representation floor required by downstream post-training.

## 2. The Post-GPT-4o RLVR Inflection and Confounders
- After GPT-4o, composite benchmark scores rose sharply faster than base log-perplexity alone predicted, coinciding with Reinforcement Learning with Verifiable Rewards (RLVR).
- **Two methodological confounders:**
  1. **Inference-time token inflation:** Post-4o reasoning models often burn **10x to 50x more decode tokens per problem**, while pre-training loss is measured per single token.
  2. **Verifiable-task skew:** RLVR accelerates scored math and coding benchmarks faster than messy, unscored enterprise workflows unless fixed-base stage ablations (Base -> SFT -> DPO -> RLVR) isolate each contribution.

## Source: `raw-material/frontier-sources/rlvr-verifiable-rewards-and-test-time-compute-2026.md`

---
source_id: "frontier:rlvr-verifiable-rewards-and-test-time-compute-2026"
title: "RLVR, GRPO, Reasoning-From-Scratch, and Runaway Token Failure Modes (2026)"
authors: ["Sebastian Raschka", "Kirill Pokidov", "Shao et al.", "Snell et al."]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-10-25-sebastian-raschka-phd-167833858048.md"
  - "raw-material/uploaded/linkedin/2026-12-05-kirill-pokidov-769826271232.md"
  - "raw-material/uploaded/linkedin/2026-11-25-sebastian-raschka-phd-505784164352.md"
  - "https://arxiv.org/abs/2402.03300"
  - "https://arxiv.org/abs/2408.03314"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# RLVR, GRPO, and Test-Time Compute Scaling (2026)

## 1. Verifiable Rewards Over Human Preference Proxies (`[Published Paper / Practitioner Post]`)
- Group Relative Policy Optimization (GRPO, `arXiv:2402.03300`) and Reinforcement Learning with Verifiable Rewards (RLVR, `rlvrbook.com`, Dec 2026) grade rollouts with deterministic compilers, unit tests, or exact math checkers instead of learned reward models.
- Sebastian Raschka's Oct 2026 Reasoning-From-Scratch series (8 coding videos, 11 hours on a small Qwen3 base) builds evaluation, inference-time scaling, and RLVR training loops step by step.

## 2. Runaway Reasoning Failure Mode
- Test-time compute scaling (`arXiv:2408.03314`) improves accuracy only when search makes progress toward verification.
- On a 10-puzzle Sudoku test reported in Nov 2026, a looped reasoning model received **256,000 tokens per puzzle**; **6 of 10 puzzles ran out of tokens** after hours of compute while a plain constraint solver solved all 10 in seconds.
- **Design rule:** Pair test-time reasoning budgets with stuck-detection and deterministic tool handoff.

## Source: `raw-material/uploaded/linkedin/2024-02-11-sebastian-raschka-phd-598743797760.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7162551598743797760"
post_url: "https://www.linkedin.com/posts/sebastianraschka_written-done-just-finished-chapter-4-on-activity-7162551598743797760-ZLkU"
date_published: "2024-02-11T21:02:54.889Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka LLM architecture reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Written & done! Just finished Chapter 4 on implementing an LLM architecture, which marks the marks the 50% poi...

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2024-02-11T21:02:54.889Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_written-done-just-finished-chapter-4-on-activity-7162551598743797760-ZLkU

## Post Body

Written & done! Just finished Chapter 4 on implementing an LLM architecture, which marks the marks the 50% point of the book.
(I hope it'll land in the early access soon!)
Link to the GitHub repo here: https://lnkd.in/gyDm4h3y

## Extracted Links

- `[github]` https://github.com/rasbt/LLMs-from-scratch *(from https://lnkd.in/gyDm4h3y)*

## Captured Comments

- **Commenter:** Oh thanks for this! I'm not sure where I can read it as a "book," though?
- **Commenter:** Just in time. I finished reading Chapter 3 this morning. The book has been great thus far.

Would love to see a post at the end to get a sneak peek of behind the scenes of writing a book.
- **Commenter:** I would like to see from how to implement Dilated Attention which used in LongNet from Microsoft and increasing In-context windows within Linear Mechanism Layer and build fully TransformerEncoder only with Flash-Attention or Dilated Atteention or there a possibility to build Fully LLM within only Linearr Attenton and do Fine-tune or Freeze Layer or QLoRa ?? moreover Mamab Architecture also shows a good performance!!
- **Commenter:** I bought your book and it's amazing!
- **Commenter:** Just wrapped up the first three chapters on the Manning site for a quick LLM basics refresh. The stuff is awesome – great content and amazing figures. Can't wait to dive into chapter 4 (it's not on Manning yet though)!
- **Commenter:** Sebastian Raschka, PhD Congratulations on reaching the halfway point! 

I've reviewed Chapter 4 on implementing an LLM architecture and found it incredibly valuable for beginners. Your step-by-step approach and clear explanations make complex concepts accessible. 

I'm curious about the balance between model complexity and readability in the code examples and how the architecture discussed might be scaled for larger projects.
- **Commenter:** Amazing, can’t wait! 💯🎉

Edit: 
Just bought the MEAP version on Manning! 🤩
- **Commenter:** Your book is so well written! I purchased it on Manning.com.
- **Commenter:** Purchased the ebook already! A stellar book so far. Keep up the good work 💪🏻

## Source: `raw-material/uploaded/linkedin/2024-08-10-sebastian-raschka-phd-515615952897.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7228020515615952897"
post_url: "https://www.linkedin.com/posts/sebastianraschka_developing-an-llm-building-training-finetuning-activity-7228020515615952897-qJl0"
date_published: "2024-08-10T12:53:01.026Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka LLM architecture reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# I don't post tutorials (that) often, but hey, I just saw that I got 30k subscribers on YouTube! If you're look...

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2024-08-10T12:53:01.026Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_developing-an-llm-building-training-finetuning-activity-7228020515615952897-qJl0

## Post Body

I don't post tutorials (that) often, but hey, I just saw that I got 30k subscribers on YouTube! If you're looking to learn something new this weekend, I recently made a video on how LLMs work, breaking down the development stages step by step: https://lnkd.in/gCvXZWVs

In particular, what I am covering are

- Ways to use LLMs: How LLMs can be accessed through public or proprietary APIs like ChatGPT, used locally (e.g., running a Llama 3 model), or deployed on external servers for product development. (There isn't one that's better than the other; it depends on the use case and has different advantages and trade-offs.)

- Development stages of LLMs: building the model architecture, pre-training the model on large datasets, fine-tuning the model for specific tasks and evaluating the model.

- Different methods for evaluating LLMs: there are different benchmarks and leaderboards, each with different trade-offs.

PS: I am currently putting together some resources on the latest pre-training and post-straining strategies. Stay tuned!

## Extracted Links

- `[web]` https://www.youtube.com/watch?v=kPGTx4wcm_w *(from https://lnkd.in/gCvXZWVs)*

## Captured Comments

- **Commenter:** You're doing an important good job for learning how LLM are working for those who AI is something strange. I hope that, for those who really wants to understand from the beginning, they will have the chance to read your book, and watch your youtube video, it's a good beginning. :)
- **Commenter:** This is a great overview! I If you need to choose a single tutorial on the topic, I’d recommend this one.
- **Commenter:** I’m reading your book “Machine Learning Q&AI” and loving it. You are a great teacher, Sebastian.
- **Commenter:** Videos are definitely the new way to learn… have been wanting to read the book but… looking forward to consuming this content over the weekend
- **Commenter:** Thanks for sharing
- **Commenter:** Very helpful!
- **Commenter:** Thanks for sharing. Great resource for LLMs!
- **Commenter:** We are here for you Professor.
- **Commenter:** Thank you so much for creating this. Even knowing it all it is still very useful to be able to recap all the information in such a concise and comprehensive manner.

## Source: `raw-material/uploaded/linkedin/2025-03-17-sebastian-raschka-phd-801104519168.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7307421801104519168"
post_url: "https://www.linkedin.com/posts/sebastianraschka_build-an-llm-from-scratch-4-implementing-activity-7307421801104519168-488c"
date_published: "2025-03-17T15:25:22.679Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka LLM architecture reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# I just shared a new tutorial: Implementing GPT From Scratch!

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2025-03-17T15:25:22.679Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_build-an-llm-from-scratch-4-implementing-activity-7307421801104519168-488c

## Post Body

I just shared a new tutorial: Implementing GPT From Scratch!
In this hands-on coding session, I go over implementing the GPT architecture, the very foundation of modern LLMs (and I also have bonus material converting it to Llama 3.2).

In particular, this video covers the step-by-step process of coding a full GPT model and seeing how it works under the hood:

- layer normalization
- non-linear activation functions
- shortcut connections
- transformer blocks
- interpreting the output tensors associated with each input token
- converting the outputs back into text

The full video is available here: https://lnkd.in/gF7GNByV

## Extracted Links

- `[web]` https://youtu.be/YSAkgEarBGE *(from https://lnkd.in/gF7GNByV)*

## Captured Comments

- **Commenter:** This is a must-watch for anyone diving deep into LLMs! The step-by-step approach makes complex topics like shortcut connections and activation functions much easier to grasp.

## Source: `raw-material/uploaded/linkedin/2025-04-19-sebastian-raschka-phd-742178660352.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7319355742178660352"
post_url: "https://www.linkedin.com/posts/sebastianraschka_i-just-shared-a-new-article-the-state-of-activity-7319355742178660352-8x8M"
date_published: "2025-04-19T13:46:35.959Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka post-training RLVR"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# I just shared a new article: "The State of Reinforcement Learning for LLM Reasoning"!

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2025-04-19T13:46:35.959Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_i-just-shared-a-new-article-the-state-of-activity-7319355742178660352-8x8M

## Post Body

I just shared a new article: "The State of Reinforcement Learning for LLM Reasoning"!

In this article, I explore recent developments in training LLMs using reinforcement learning (RL) to induce and improve reasoning capabilities.

While the recent flagship models like GPT-4.5 and Llama 4 were met with surprisingly muted responses (which is likely because they didn't explicitly incorporate RL for reasoning), there were other models that showed lots of improvements by strategically leveraging RL methods (like the OpenAI o3 and Gemini Flash 2.5 releases last week).

In this article I want to provide an introduction to the reinforcement learning essentials (including topics like RLHF, RLVR, PPO and GRPO) followed by insights from 15 recent research papers. Here's a handful of interesting tidbits:

**1. RL improves distilled models**. Applying RL on top of distilled models (trained on reasoning traces) leads to noticeable gains, and even small models fine-tuned with RL can outperform larger baselines like o1-preview.

2. RL reasoning models often ramble. PPO and GRPO tend to favor longer answers, even (or especially) when wrong. There were several papers proposed fixes: length penalties, simplified advantage formulas (like Dr. GRPO), or token-level rewards to tighten responses.

3. Reasoning generalizes. RL-trained models on logic puzzles or math also perform well on other domains, which is supporting evidence of that RL induces general-purpose reasoning.

4. Reasoning ≠ only from RL. Interestingly, though, recent findings suggest that reasoning also emerges from pretraining and distillation. While RL improves it, it's not the only way to induce improve reasoning.

You can read the full article here: https://lnkd.in/g-XDfkWZ

## Extracted Links

- `[web]` https://magazine.sebastianraschka.com/p/the-state-of-llm-reasoning-model-training *(from https://lnkd.in/g-XDfkWZ)*

## Captured Comments

- **Commenter:** Thanks for sharing, Sebastian Raschka, PhD your exploration of reinforcement learning's role in enhancing LLM reasoning is fascinating. Considering the findings from your article, how do you foresee the balance between RL techniques and other training methods evolving in the future? Additionally, can you elaborate on the implications of RL-trained models performing well across varied domains—what does such behaviour suggest about the underlying architecture of these models? Lastly, given the tendency for RL models to produce longer, sometimes rambling responses, what mechanisms do you believe are most effective in maintaining coherence without sacrificing depth?
- **Commenter:** This is a fantastic summary of where things stand with reinforcement learning and LLM reasoning. Really appreciate how you broke down the nuances of what RL brings to the table, especially in the context of recent releases. The point about smaller RL-fine-tuned models outperforming larger ones is especially compelling. Also interesting to see how general-purpose reasoning seems to emerge across tasks. Great read and very timely, Sebastian! 🙌

## Source: `raw-material/uploaded/linkedin/2025-07-19-sebastian-raschka-phd-846987636737.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7352314846987636737"
post_url: "https://www.linkedin.com/posts/sebastianraschka_the-big-llm-architecture-comparison-activity-7352314846987636737-_XgC"
date_published: "2025-07-19T12:34:18.893Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka LLM architecture reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# From DeepSeek V3 to Kimi 2, in my new article, I take a closer look at eight of the main open-weight LLM archi...

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2025-07-19T12:34:18.893Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_the-big-llm-architecture-comparison-activity-7352314846987636737-_XgC

## Post Body

From DeepSeek V3 to Kimi 2, in my new article, I take a closer look at eight of the main open-weight LLM architectures released this year. (I focused specifically on architecture design choices.)

The topics include:

- DeepSeek V3 / R1: pairs Multi‑Head Latent Attention (MLA) with a 256‑expert MoE
- OLMo 2: New norm layer placement and QK-Norm
- Gemma 3:sliding‑window GQA and more norm layers
- Gemma 3n: introduces Per‑Layer Embedding and MatFormer slicing 
- Mistral Small 3.1: trims layer count and KV cache, relies on standard GQA and a compact 
- SmolLM3: No Positional Embeddings in some layer
...
- Kimi K2 – scales the DeepSeek design to 1 T parameters

🔗 https://lnkd.in/gXvEtptR

Happy reading!

## Extracted Links

- `[web]` https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison/ *(from https://lnkd.in/gXvEtptR)*

## Captured Comments

- **Commenter:** Thanks for the comprehensive comparison.  It’s very valuable.  As next steps, I feel the key is why people are doing these changes? Why these changes could lead to performance improvements and potential problems? And how others can build on top of them to improve and create new and better ones, using what concepts and mechanisms.
- **Commenter:** Thanks. This is fabulous. Everything in one place. Crystal clear.

I have also been following another set of models - LFMs by Liquid AI - and reading your article seems to highlight a trend of focusing on implicit temporal/sequential modeling coupled with focus on more local features across a number of models, albeit with fairly different mechanisms, NOPE, sliding windows, time constant networks, conv. attention for local patterns etc. 

Do you see such a pattern?
- **Commenter:** Thank you for this - the comparative diagrams with different colours for the models is a simple yet really effective way of enabling us to visually compare!
- **Commenter:** Sebastian Raschka, PhD This is an incredibly insightful breakdown of LLM architectures—clear, structured, and very helpful for both practitioners and learners.

I’m currently writing a book on agentic ecosystem and multi-agent orchestration frameworks, and I’d love to include Figure 1 from this post (with full attribution) to help readers visualize the architectural differences.

Would it be okay to request your permission to reproduce that figure in the book? It will be published for educational/reference purposes, and I’ll ensure your work is properly credited. Thank you again for such a valuable contribution to the field!
- **Commenter:** Can u pls check Figure 10? You have mentioned post norm in olmo2 in figure 8 but it appears as prenorm in figure 10. Or am I missing something?
- **Commenter:** Thanks for sharing, Sebastian. Your articles and insights are always amazing like your books.
- **Commenter:** The shift from standard attention to MultiHead Latent Attention is pretty interesting. Could these efficiency gains help smaller teams compete with big tech?
- **Commenter:** Love how you broke it down by design choice instead of just model size. 

Architecture tells us why it works- not just how big it is.

Sebastian Raschka, PhD
- **Commenter:** This is fabulous. Sebastian Raschka, PhD

## Source: `raw-material/uploaded/linkedin/2025-09-10-sebastian-raschka-phd-105493557248.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7371549105493557248"
post_url: "https://www.linkedin.com/posts/sebastianraschka_the-big-llm-architecture-comparison-activity-7371549105493557248-tllH"
date_published: "2025-09-10T14:24:23.486Z"
author_name: "Sebastian Raschka, PhD"
author_url: "https://www.linkedin.com/in/sebastianraschka"
series_day: null
source_query: "Sebastian Raschka LLM architecture reasoning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How are today’s open LLMs really built? I turned my Big Architecture Comparison article into a narrated lectur...

- **Author:** Sebastian Raschka, PhD (https://www.linkedin.com/in/sebastianraschka)
- **Published:** 2025-09-10T14:24:23.486Z
- **Post URL:** https://www.linkedin.com/posts/sebastianraschka_the-big-llm-architecture-comparison-activity-7371549105493557248-tllH

## Post Body

How are today’s open LLMs really built? I turned my Big Architecture Comparison article into a narrated lecture where I walk through 11 of the most important open-weight LLMs released in 2025.

Here's a list of models I am covering:
1. DeepSeek V3 / R1
2. OLMo 2
3. Gemma 3
4. Mistral Small 3.1
5. Llama 4
6. Qwen3
7. SmolLM3
8. Kimi 2
9. GPT-OSS
10. Grok 2.5
11. GLM-4.5

Along with the different models, I am discussing some of the hallmark design choices
- Grouped-query attention (GQA) and multi-head latent attention (MLA)
- Mixture-of-experts (MoE) designs with and without shared experts
- Sliding window attention
- RoPE and NoPE
- Normalization layer placements (Pre-Norm, Post-Norm, "new" Post-Norm, QK-Norm)
- Wide vs deep design trade-offs

🎥 The full video is available here: https://lnkd.in/guGyDe5Q

## Extracted Links

- `[web]` https://youtu.be/rNlULI-zGcw *(from https://lnkd.in/guGyDe5Q)*
- `[web]` https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison

## Captured Comments

- **Commenter:** Sebastian Raschka, PhD Wow, this is a real technical wall 😅. It took me a bit to digest, but it’s super interesting.

The essence I see: in 2025, open-source LLMs aren’t just competing on size—they’re competing on architecture.

*Smarter attention (GQA / MLA) → focuses on what really matters.

* MoE → only the necessary experts are activated.

* Sliding window → more context without exploding model size.

* RoPE / NoPE → different ways to encode word order.

* Normalization and width vs depth → tweaks that impact stability and performance.

At the end of the day, how you wire the model’s “brain” is just as important as how many neurons it has.

Thanks for sharing this level of detail—it’s worth digesting and sharing with the community. 🚀
- **Commenter:** Just finished it, super insightful. I liked how you highlighted the design trade-offs between wide vs. deep models and how they manifest differently across Llama 4 vs. Qwen 3 vs. Mistral 3.1.

One thing that struck me was your point on shared vs. unshared experts in MoE. In practice, it feels like this decision doesn’t just affect training efficiency but also downstream specialization (e.g., domain adaptation vs. general reasoning).

Curious from your perspective, do you see the next wave of open-weight LLMs leaning more toward heavier MoE specialization for efficiency, or back to denser models for consistency and generalization?
- **Commenter:** Built a solution around Qwen3 4B with Lora adapters and I am quite impressed. Read somewhere on Linkedin that Gemma was being recommended with similar performance but coming in at around 300-400mb. Need to take a deeper look at a few but Qwen3 is already incredibly solid.

Augmented it with spacy and a zero shot classifier as well (facebook/bart-large-mnli) mainly for better classification and linguistic preprocessing. Will probably go back and add Flan-T5 functionality I had previously but removed since it required more deliberate custom logic.

Thank you for such a solid write up!

https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison
- **Commenter:** This breakdown of open LLM architectures nails what developers need right now. Your comparison of wide vs deep design tradeoffs really stood out since that affects both training costs and inference speed when picking models.
- **Commenter:** Fantastic breakdown, Sebastian Raschka, PhD The architectural nuances like MoE trade offs and normalization placements—are exactly the kind of details that often get overlooked but make a huge difference in real-world per
