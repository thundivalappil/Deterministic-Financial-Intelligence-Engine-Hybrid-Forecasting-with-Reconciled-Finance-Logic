from pathlib import Path
import pandas as pd

class ReportBuilder:
    def __init__(self, settings):
        self.settings = settings

    def save_outputs(self, historical_df, forecast_df, scenario_outputs, summary):
        output = Path(self.settings.output_excel)
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            historical_df.to_excel(writer, sheet_name="Historical", index=False)
            forecast_df.to_excel(writer, sheet_name="Forecast", index=False)
            for name, df in scenario_outputs.items():
                df.to_excel(writer, sheet_name=name[:31], index=False)
            pd.DataFrame([
                {"Section": "Hybrid Models", "Details": ", ".join(summary["hybrid_models_used"])},
                {"Section": "Purpose", "Details": str(summary["purpose"])}
            ]).to_excel(writer, sheet_name="Model_Summary", index=False)
