import pandas as pd

class DataPreprocessor:
    def prepare(self, df: pd.DataFrame) -> pd.DataFrame:
        data = df.copy()
        data["Month"] = data["Date"].dt.month
        data["Quarter"] = data["Date"].dt.quarter
        data["Year"] = data["Date"].dt.year
        data["Lag_1_Revenue"] = data["Revenue"].shift(1)
        data["Lag_3_Revenue"] = data["Revenue"].shift(3)
        data["Rolling_3M_Revenue"] = data["Revenue"].rolling(3).mean()
        data["Rolling_6M_Revenue"] = data["Revenue"].rolling(6).mean()
        data = data.dropna().reset_index(drop=True)
        return data
