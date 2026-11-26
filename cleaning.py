"""Q4-Q7: Clean the raw orders data and save a data-quality report."""
from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/orders_raw.csv")
CLEAN_PATH = Path("data/orders_clean.csv")
REPORT_PATH = Path("output/data_quality_report.csv")


def clean_orders(df):
    """Return a cleaned copy of the raw orders DataFrame."""
    # Q4: work on a copy so the raw data stays unchanged
    cleaned = df.copy()

    # Q4: clean extra spaces and inconsistent capitalisation
    for col in ["region", "category"]:
        cleaned[col] = cleaned[col].str.strip().str.title()

    # Q4: convert data types (bad values like 'not_available' / 'unknown' become NaT / NaN)
    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "order_value"]:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")

    # Q5: remove duplicate rows
    cleaned = cleaned.drop_duplicates()

    # Q5: remove records missing essential order details
    # (delivery_days and status are NOT essential, so they are kept even if missing)
    essential = ["order_date", "region", "category", "quantity", "unit_price", "order_value"]
    cleaned = cleaned.dropna(subset=essential)

    # Q5: keep only positive quantity, unit_price and order_value
    cleaned = cleaned[
        (cleaned["quantity"] > 0)
        & (cleaned["unit_price"] > 0)
        & (cleaned["order_value"] > 0)
    ]

    return cleaned.reset_index(drop=True)


def build_quality_report(rows_before, rows_after):
    """Q7: build the before/after/removed summary."""
    return pd.DataFrame(
        {
            "metric": ["rows_before_cleaning", "rows_after_cleaning", "rows_removed"],
            "value": [rows_before, rows_after, rows_before - rows_after],
        }
    )


if __name__ == "__main__":
    raw = pd.read_csv(RAW_PATH)
    cleaned = clean_orders(raw)  # Q6: test the function on the raw dataset

    CLEAN_PATH.parent.mkdir(exist_ok=True)
    REPORT_PATH.parent.mkdir(exist_ok=True)

    cleaned.to_csv(CLEAN_PATH, index=False)
    report = build_quality_report(len(raw), len(cleaned))
    report.to_csv(REPORT_PATH, index=False)

    print(report.to_string(index=False))
    print(f"\nSaved cleaned data to {CLEAN_PATH}")
    print(f"Saved quality report to {REPORT_PATH}")
