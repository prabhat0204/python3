import sys
import logging
from pathlib import Path

import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_CSV_PATH = (BASE_DIR / "data" / "input_sales.csv").resolve()
OUTPUT_CSV_PATH = (BASE_DIR / "data" / "output_sales_summary.csv").resolve()
EXPECTED_COLUMNS = ["revenue", "cost", "region", "profit_margin"]


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def load_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.is_file():
        raise FileNotFoundError(f"Input CSV file not found: {csv_path}")
    df = pd.read_csv(csv_path)
    required = {"revenue", "cost", "region"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns in input data: {missing}")
    return df


def clean_and_transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["revenue"] = df["revenue"].fillna(0)
    profit_margin = (df["revenue"] - df["cost"]) / df["revenue"]
    profit_margin = profit_margin.replace([np.inf, -np.inf], np.nan)
    df["profit_margin"] = profit_margin
    return df


def aggregate_data(df: pd.DataFrame) -> pd.DataFrame:
    agg_funcs = {
        "revenue": ["count", "mean", "sum"],
        "cost": ["count", "mean", "sum"],
        "profit_margin": ["count", "mean", "sum"],
    }
    grouped = df.groupby("region").agg(agg_funcs)
    grouped = grouped.reset_index()
    new_columns = []
    for col in grouped.columns:
        if isinstance(col, tuple):
            new_columns.append(f"{col[0]}_{col[1]}")
        else:
            new_columns.append(col)
    grouped.columns = new_columns
    return grouped


def export_data(df: pd.DataFrame, csv_path: Path) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False)


def main() -> int:
    try:
        configure_logging()
        logging.info("Loading data from %s", INPUT_CSV_PATH)
        raw_df = load_data(INPUT_CSV_PATH)

        logging.info("Cleaning and transforming data")
        cleaned_df = clean_and_transform(raw_df)

        logging.info("Aggregating data by region")
        summary_df = aggregate_data(cleaned_df)

        logging.info("Exporting summary to %s", OUTPUT_CSV_PATH)
        export_data(summary_df, OUTPUT_CSV_PATH)

        logging.info("Process completed successfully")
        return 0
    except Exception as e:
        logging.error("An error occurred: %s", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())