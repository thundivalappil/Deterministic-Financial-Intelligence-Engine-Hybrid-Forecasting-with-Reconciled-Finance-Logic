import pandas as pd
import numpy as np

class SequenceModel:
    def forecast(self, df: pd.DataFrame, periods: int) -> pd.DataFrame:
        series = df["Revenue"].values
        last_date = df["Date"].iloc[-1]
        out = []
        rolling_mean = series[-6:].mean()
        momentum = (series[-1] / series[-6] - 1) / 5 if series[-6] != 0 else 0.01

        for i in range(1, periods + 1):
            next_rev = rolling_mean * (1 + momentum * i) * (1 + 0.04 * np.sin(i * 2 * np.pi / 12))
            out.append({"Date": last_date + pd.offsets.MonthEnd(i), "Sequence_Forecast": next_rev})
        return pd.DataFrame(out)
