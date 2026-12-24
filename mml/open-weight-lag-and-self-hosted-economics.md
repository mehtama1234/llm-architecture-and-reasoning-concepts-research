# When does self-hosting an open-weight model beat paying a closed frontier API?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** lag, host, idle, volume, breakeven

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How far behind closed frontier labs do open-weight models sit, and what utilization threshold flips self-hosting from more expensive to cheaper than API pricing?

Over two and a half years, leading open-weight models have consistently launched two to six months behind the top closed models. Paying for your own GPU server loses money when traffic is low because idle hardware still costs money every hour. Once sustained traffic crosses roughly twenty-eight percent utilization, self-hosting undercuts API prices and keeps private data in-house.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Evaluating open-weight adoption by pairing release-date frontier lag (71 to 177 days) with utilization-dependent cost per million tokens and data-residency constraints.
2. **Why it helps:** Modeling fixed hourly GPU rent against variable API spend reveals the exact utilization breakeven point where self-hosting wins financially.
3. **Why that matters:** Teams either overpay for idle dedicated GPUs at low traffic or overpay for metered APIs at high steady volume.
4. **Simple picture:** Leasing a delivery truck costs more per package than shipping by courier when you mail five boxes a day, but beats courier rates once the truck runs half full every day.
5. **What would disprove it:** Compute effective dollars per million tokens for an 8-GPU node across 5% to 60% average utilization versus metered API pricing; if self-hosting is cheaper at 5% utilization, fixed-rent idle drag does not apply.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A printing shop compares owning an industrial press with fixed monthly rent against outsourcing small runs per page.
- **Where the analogy breaks:** AI models also depreciate in relative capability every few months, adding model-upgrade engineering cost to self-hosted fleets.
- **Boundary / counterexample:** Sudden traffic spikes or tasks needing capabilities only present in the latest closed frontier release still require hybrid API routing.
- **Transfer puzzle:** A startup with spiky weekday traffic totaling 4% average GPU utilization rents a dedicated 8-GPU cluster to save on API bills. *Why did their monthly bill triple, and what routing policy fixes it?*
  - *Strong answer:* Explains idle fixed-rent drag below the utilization breakeven and recommends metered APIs or serverless autoscaling until steady base load crosses breakeven.
  - *Common misconception:* Assumes switching to a slightly smaller open-weight model on the same idle 8-GPU node fixes low utilization.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Open-Weight Frontier Lag** (number of days earlier a closed model first matched a newly released open-weight model's benchmark score), **Utilization Breakeven** (minimum average GPU occupancy required for self-hosted token cost to undercut metered API pricing)
- **Source:** `research/deep-surveys/open-weight-lag-and-self-hosted-economics.md` (SHA-256: `d17168e24953f0f9…`)
- **What proof does not establish:** Does not prove that one fixed breakeven percentage holds across all GPU hardware prices or quantized model sizes.
