"""Lab 06: RLVR Verifiable Rollouts vs. Unbounded Runaway Reasoning Chains."""
from __future__ import annotations
import json
import random

def simulate() -> dict:
    rng = random.Random(42)
    n_puzzles = 100
    max_cap = 256_000
    stuck_cutoff = 12_000

    unbounded_solved, unbounded_tokens = 0, 0
    guarded_solved, guarded_tokens, tool_handoffs = 0, 0, 0

    for _ in range(n_puzzles):
        hard_loop = rng.random() < 0.60  # Matches 6/10 Sudoku runaway failure pattern
        if not hard_loop:
            tok = rng.randint(1800, 7500)
            unbounded_solved += 1
            unbounded_tokens += tok
            guarded_solved += 1
            guarded_tokens += tok
        else:
            # Unbounded burns full 256K cap and still fails
            unbounded_tokens += max_cap
            # Stuck-detector halts at 12K tokens and delegates to deterministic solver (+200 token summary)
            guarded_tokens += stuck_cutoff + 200
            guarded_solved += 1
            tool_handoffs += 1

    token_savings_x = round(unbounded_tokens / guarded_tokens, 2)
    return {
        "lab_id": "lab06_rlvr_and_test_time_budget",
        "topic": "RLVR Verifiable Rewards and Bounded Test-Time Compute",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "puzzles_tested": n_puzzles,
            "unbounded_solved": unbounded_solved,
            "unbounded_mean_tokens": round(unbounded_tokens / n_puzzles, 1),
            "guarded_solved": guarded_solved,
            "guarded_mean_tokens": round(guarded_tokens / n_puzzles, 1),
            "deterministic_tool_handoffs": tool_handoffs,
            "token_compute_reduction_x": token_savings_x,
        },
        "takeaway": (
            f"Unbounded 256K-token chains solved only {unbounded_solved}/{n_puzzles} puzzles at "
            f"{round(unbounded_tokens / n_puzzles, 1)} mean tokens; a 12K-token stuck detector with deterministic "
            f"solver handoff solved {guarded_solved}/{n_puzzles} while cutting token compute {token_savings_x}x."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
