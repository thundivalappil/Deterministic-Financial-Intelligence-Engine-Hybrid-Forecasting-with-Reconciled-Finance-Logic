from dataclasses import dataclass, field

@dataclass
class Settings:
    base_revenue: float = 1200000.0
    periods_history: int = 60
    periods_forecast: int = 12
    start_date: str = "2020-01-01"

    # Financial ratios
    cogs_ratio: float = 0.62
    opex_ratio: float = 0.18
    finance_cost_ratio: float = 0.02
    tax_rate: float = 0.25

    # Working capital assumptions
    receivable_days: int = 45
    payable_days: int = 30
    inventory_days: int = 35

    # Scenario assumptions
    optimistic_revenue_uplift: float = 0.12
    conservative_revenue_downside: float = 0.08

    # Model weights
    weight_trend: float = 0.35
    weight_ml: float = 0.35
    weight_sequence: float = 0.30

    output_excel: str = "final_outputs.xlsx"
