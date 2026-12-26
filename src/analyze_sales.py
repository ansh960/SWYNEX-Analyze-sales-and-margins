from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "input" / "task01-clean-transactions.csv"
OUTPUT = ROOT / "output"

def validate_rows(df):
    required = {"order_id", "date", "region", "category", "quantity", "unit_price", "unit_cost", "returned"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    invalid = df["quantity"].le(0)
    if invalid.any():
        raise ValueError(f"Non-positive quantity found in {int(invalid.sum())} row(s)")
    if not df["returned"].isin([0, 1]).all():
        raise ValueError("returned must contain only 0 or 1")

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Required Task 01 clean input not found: {INPUT}")
    df = pd.read_csv(INPUT)
    if df.empty:
        raise ValueError("Input file is empty")
    validate_rows(df)
    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["net_sales"] = np.where(df["returned"].eq(0), df["quantity"] * df["unit_price"], 0.0)
    cost = np.where(df["returned"].eq(0), df["quantity"] * df["unit_cost"], 0.0)
    df["gross_profit"] = df["net_sales"] - cost
    OUTPUT.mkdir(exist_ok=True)

    def summarize(keys):
        result = df.groupby(keys).agg(
            transaction_count=("order_id", "size"),
            returned_transactions=("returned", "sum"),
            net_sales=("net_sales", "sum"),
            gross_profit=("gross_profit", "sum")
        ).reset_index()
        result["gross_margin_pct"] = np.where(
            result["net_sales"].ne(0),
            result["gross_profit"] / result["net_sales"] * 100,
            np.nan
        )
        result["return_rate_pct"] = (
            result["returned_transactions"] / result["transaction_count"] * 100
        )
        return result

    df.to_csv(OUTPUT / "cleaned-analysis-data.csv", index=False)
    summarize(["month"]).to_csv(OUTPUT / "monthly-kpis.csv", index=False)
    summarize(["category"]).to_csv(OUTPUT / "category-kpis.csv", index=False)
    summarize(["region", "category"]).to_csv(OUTPUT / "region-category-kpis.csv", index=False)

if __name__ == "__main__":
    main()
