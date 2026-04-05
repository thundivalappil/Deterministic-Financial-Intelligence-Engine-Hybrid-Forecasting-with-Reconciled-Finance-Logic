import numpy as np
import pandas as pd

class FinancialEngine:
    def __init__(self, settings):
        self.settings = settings

    def apply_financial_structure(self, df: pd.DataFrame) -> pd.DataFrame:
        data = df.copy()

        data["COGS"] = data["Revenue"] * self.settings.cogs_ratio
        data["Gross_Profit"] = data["Revenue"] - data["COGS"]
        data["Operating_Expenses"] = data["Revenue"] * self.settings.opex_ratio
        data["EBIT"] = data["Gross_Profit"] - data["Operating_Expenses"]
        data["Finance_Cost"] = data["Revenue"] * self.settings.finance_cost_ratio
        data["Profit_Before_Tax"] = data["EBIT"] - data["Finance_Cost"]
        data["Tax"] = np.where(data["Profit_Before_Tax"] > 0,
                               data["Profit_Before_Tax"] * self.settings.tax_rate, 0)
        data["Net_Income"] = data["Profit_Before_Tax"] - data["Tax"]

        daily_sales = data["Revenue"] / 30
        data["Receivables"] = daily_sales * self.settings.receivable_days
        data["Inventory"] = (data["COGS"] / 30) * self.settings.inventory_days
        data["Payables"] = (data["COGS"] / 30) * self.settings.payable_days
        data["Working_Capital"] = data["Receivables"] + data["Inventory"] - data["Payables"]

        data["Operating_Cash_Proxy"] = (
            data["Net_Income"]
            - data["Working_Capital"].diff().fillna(0)
        )
        return data
