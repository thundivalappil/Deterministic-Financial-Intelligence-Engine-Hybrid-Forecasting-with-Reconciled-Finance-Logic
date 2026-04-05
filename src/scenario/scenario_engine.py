import pandas as pd

class ScenarioEngine:
    def __init__(self, settings):
        self.settings = settings

    def generate(self, forecast_df: pd.DataFrame):
        base = forecast_df.copy()
        optimistic = forecast_df.copy()
        conservative = forecast_df.copy()

        optimistic["Revenue_Forecast"] *= (1 + self.settings.optimistic_revenue_uplift)
        conservative["Revenue_Forecast"] *= (1 - self.settings.conservative_revenue_downside)

        return {
            "Base": base,
            "Optimistic": optimistic,
            "Conservative": conservative,
        }
