import pandas as pd
from sklearn.ensemble import RandomForestRegressor

class MLModel:
    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=150, max_depth=6, random_state=42
        )
        self.features = [
            "Month", "Quarter", "Product_Mix_Index", "Region_Index",
            "Pricing_Index", "Volume_Index", "Lag_1_Revenue", "Lag_3_Revenue",
            "Rolling_3M_Revenue", "Rolling_6M_Revenue"
        ]

    def fit(self, df: pd.DataFrame):
        self.model.fit(df[self.features], df["Revenue"])

    def forecast(self, history_df: pd.DataFrame, periods: int) -> pd.DataFrame:
        rows = []
        work = history_df.copy()
        last_date = work["Date"].iloc[-1]

        for i in range(1, periods + 1):
            next_date = last_date + pd.offsets.MonthEnd(i)
            row = {
                "Date": next_date,
                "Month": next_date.month,
                "Quarter": next_date.quarter,
                "Product_Mix_Index": work["Product_Mix_Index"].tail(6).mean(),
                "Region_Index": work["Region_Index"].tail(6).mean(),
                "Pricing_Index": work["Pricing_Index"].tail(6).mean(),
                "Volume_Index": work["Volume_Index"].tail(6).mean(),
                "Lag_1_Revenue": work["Revenue"].iloc[-1],
                "Lag_3_Revenue": work["Revenue"].iloc[-3],
                "Rolling_3M_Revenue": work["Revenue"].tail(3).mean(),
                "Rolling_6M_Revenue": work["Revenue"].tail(6).mean(),
            }
            pred = float(self.model.predict(pd.DataFrame([row])[self.features])[0])
            row["Revenue"] = pred
            work = pd.concat([work, pd.DataFrame([row])], ignore_index=True)
            rows.append({"Date": next_date, "ML_Forecast": pred})
        return pd.DataFrame(rows)
