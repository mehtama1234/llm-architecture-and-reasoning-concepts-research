"""Lab 07: Open-Weight 3-to-6-Month Lag vs. Self-Hosted Cost Per Million Tokens."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Proprietary API ($10/1M blended) vs. Self-hosted open-weight on 8xGPU node ($24/hr)
    api_cost_per_m_tok = 10.0
    node_cost_per_hr = 24.0
    node_peak_tok_s = 2400.0  # 8-GPU served throughput
    monthly_hours = 730.0

    # Low utilization (5% avg) vs. Production utilization (45% avg)
    low_m_tok_per_hr = (node_peak_tok_s * 0.05 * 3600.0) / 1_000_000.0
    prod_m_tok_per_hr = (node_peak_tok_s * 0.45 * 3600.0) / 1_000_000.0

    low_self_cost_per_m = round(node_cost_per_hr / low_m_tok_per_hr, 2)
    prod_self_cost_per_m = round(node_cost_per_hr / prod_m_tok_per_hr, 2)

    # Monthly spend at production volume (prod_m_tok_per_hr * 730)
    monthly_m_tok = prod_m_tok_per_hr * monthly_hours
    monthly_api_usd = round(monthly_m_tok * api_cost_per_m_tok, 2)
    monthly_self_usd = round(node_cost_per_hr * monthly_hours, 2)
    monthly_savings_pct = round((1.0 - monthly_self_usd / monthly_api_usd) * 100.0, 2)
    breakeven_util_pct = round((node_cost_per_hr / (api_cost_per_m_tok * (node_peak_tok_s * 3600.0 / 1_000_000.0))) * 100.0, 2)

    return {
        "lab_id": "lab07_open_weight_lag_economics",
        "topic": "Open-Weight Frontier Lag and Self-Hosted Economics",
        "fundamental_limit": "sample_support",
        "metrics": {
            "open_weight_lag_days_range": "71-177",
            "api_cost_per_m_tokens_usd": api_cost_per_m_tok,
            "self_hosted_5pct_util_usd_per_m": low_self_cost_per_m,
            "self_hosted_45pct_util_usd_per_m": prod_self_cost_per_m,
            "breakeven_utilization_pct": breakeven_util_pct,
            "monthly_api_spend_usd": monthly_api_usd,
            "monthly_self_hosted_spend_usd": monthly_self_usd,
            "monthly_cost_savings_pct": monthly_savings_pct,
        },
        "takeaway": (
            f"At 5% utilization self-hosting costs ${low_self_cost_per_m}/1M tokens (more expensive than ${api_cost_per_m_tok} API), "
            f"but above {breakeven_util_pct}% utilization open weights break even—cutting monthly spend by {monthly_savings_pct}% "
            f"at 45% utilization (${monthly_self_usd} vs. ${monthly_api_usd})."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
