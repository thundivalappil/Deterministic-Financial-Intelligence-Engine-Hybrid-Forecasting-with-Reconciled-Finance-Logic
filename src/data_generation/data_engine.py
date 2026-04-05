import numpy as np
import pandas as pd

class DataEngine:
    def __init__(self, settings):
        self.settings = settings
        self.rng = np.random.default_rng(42)

    def build_operating_series(self) -> pd.DataFrame:
        periods = self.settings.periods_history
        dates = pd.date_range(self.settings.start_date, periods=periods, freq="ME")

        trend = np.linspace(1.0, 1.45, periods)
        seasonal_pattern = 1 + 0.12 * np.sin(np.arange(periods) * 2 * np.pi / 12)
        event_uplift = np.where(np.isin(np.arange(periods) % 12, [9, 10, 11]), 1.08, 1.00)
        noise = self.rng.normal(0, 0.025, periods)

        revenue = self.settings.base_revenue * trend * seasonal_pattern * event_uplift * (1 + noise)

        product_mix = np.clip(0.55 + self.rng.normal(0, 0.03, periods), 0.48, 0.65)
        region_index = np.clip(1.00 + self.rng.normal(0, 0.04, periods), 0.90, 1.12)
        pricing_index = np.clip(1.00 + self.rng.normal(0, 0.02, periods), 0.95, 1.08)
        volume_index = revenue / revenue.mean()

        df = pd.DataFrame({
            "Date": dates,
            "Revenue": revenue,
            "Product_Mix_Index": product_mix,
            "Region_Index": region_index,
            "Pricing_Index": pricing_index,
            "Volume_Index": volume_index,
        })
        return df
