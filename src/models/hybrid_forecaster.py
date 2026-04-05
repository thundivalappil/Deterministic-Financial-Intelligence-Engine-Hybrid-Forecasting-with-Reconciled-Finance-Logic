import pandas as pd
from src.models.trend_model import TrendModel
from src.models.ml_model import MLModel
from src.models.sequence_model import SequenceModel

class HybridForecaster:
    def __init__(self, settings):
        self.settings = settings
        self.trend_model = TrendModel()
        self.ml_model = MLModel()
        self.sequence_model = SequenceModel()

    def run(self, df: pd.DataFrame):
        self.ml_model.fit(df)

        trend_fc = self.trend_model.forecast(df, self.settings.periods_forecast)
        ml_fc = self.ml_model.forecast(df, self.settings.periods_forecast)
        seq_fc = self.sequence_model.forecast(df, self.settings.periods_forecast)

        forecast = trend_fc.merge(ml_fc, on="Date").merge(seq_fc, on="Date")
        forecast["Revenue_Forecast"] = (
            forecast["Trend_Forecast"] * self.settings.weight_trend
            + forecast["ML_Forecast"] * self.settings.weight_ml
            + forecast["Sequence_Forecast"] * self.settings.weight_sequence
        )

        summary = {
            "hybrid_models_used": [
                "Trend-based forecasting",
                "Random forest machine learning",
                "Sequence-style forecasting layer"
            ],
            "purpose": {
                "trend_model": "captures directional growth and broad momentum",
                "ml_model": "captures structured relationships across business drivers",
                "sequence_model": "captures sequential and non-linear movement patterns",
                "hybrid": "blends strengths of multiple methods for more stable output"
            }
        }
        return forecast, summary
