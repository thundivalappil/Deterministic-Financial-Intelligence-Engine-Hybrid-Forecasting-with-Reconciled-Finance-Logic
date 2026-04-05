from src.config.settings import Settings
from src.data_generation.data_engine import DataEngine
from src.preprocessing.data_prep import DataPreprocessor
from src.finance_logic.financial_engine import FinancialEngine
from src.models.hybrid_forecaster import HybridForecaster
from src.scenario.scenario_engine import ScenarioEngine
from src.reporting.report_builder import ReportBuilder

def main():
    settings = Settings()

    data_engine = DataEngine(settings)
    base_df = data_engine.build_operating_series()

    prep = DataPreprocessor()
    model_df = prep.prepare(base_df)

    finance = FinancialEngine(settings)
    enriched_df = finance.apply_financial_structure(model_df)

    forecaster = HybridForecaster(settings)
    forecast_df, summary = forecaster.run(enriched_df)

    scenario_engine = ScenarioEngine(settings)
    scenario_outputs = scenario_engine.generate(forecast_df)

    reporter = ReportBuilder(settings)
    reporter.save_outputs(enriched_df, forecast_df, scenario_outputs, summary)

    print("\n" + "="*60)
    print("   FINANCIAL INTELLIGENCE ENGINE - PIPELINE COMPLETE")
    print("="*60)
    print(f"\n  Historical Periods  : {settings.periods_history} months")
    print(f"  Forecast Periods    : {settings.periods_forecast} months")
    print(f"  Base Revenue        : ${settings.base_revenue:,.0f}")
    print(f"  COGS Ratio          : {settings.cogs_ratio*100:.0f}%")
    print(f"  Tax Rate            : {settings.tax_rate*100:.0f}%")
    print(f"\n  Hybrid Models Used:")
    for m in summary['hybrid_models_used']:
        print(f"    - {m}")
    print(f"\n  Scenarios Generated : Base | Optimistic (+{settings.optimistic_revenue_uplift*100:.0f}%) | Conservative (-{settings.conservative_revenue_downside*100:.0f}%)")
    print(f"  Output File         : {settings.output_excel}")
    print("\n" + "="*60)
    print("  STATUS: All outputs saved successfully.")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
    
    