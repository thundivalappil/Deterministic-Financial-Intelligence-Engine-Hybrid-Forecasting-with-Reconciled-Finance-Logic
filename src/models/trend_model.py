import pandas as pd
import numpy as np

class TrendModel:
    def forecast(self, df: pd.DataFrame, periods: int) -> pd.DataFrame:
        hist = df.copy()
        growth = hist["Revenue"].pct_change().dropna().tail(12).mean()
        last_rev = hist["Revenue"].iloc[-1]
        last_date = hist["Date"].iloc[-1]
        out = []
        for i in range(1, periods + 1):
            next_rev = last_rev * ((1 + growth) ** i)
            out.append({"Date": last_date + pd.offsets.MonthEnd(i), "Trend_Forecast": next_rev})
        return pd.DataFrame(out)
