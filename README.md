#!/usr/bin/env python3
import argparse
import logging
import sys
import pandas as pd
import numpy as np

def configure_logging(level_name: str):
    logger = logging.getLogger()
    logger.setLevel(level_name.upper())

    formatter = logging.Formatter("%(levelname)s: %(message)s")

    stdout_handler = logging.StreamHandler(sys.stdout)
    stdout_handler.setLevel(logging.INFO)
    stdout_handler.addFilter(lambda record: record.levelno <= logging.INFO)
    stdout_handler.setFormatter(formatter)

    stderr_handler = logging.StreamHandler(sys.stderr)
    stderr_handler.setLevel(logging.ERROR)
    stderr_handler.setFormatter(formatter)

    logger.handlers = []
    logger.addHandler(stdout_handler)
    logger.addHandler(stderr_handler)

def parse_arguments():
    parser = argparse.ArgumentParser(description="Sales summary aggregation")
    parser.add_argument("--input", default="/data/raw_sales.csv", help="Path to input CSV file")
    parser.add_argument("--output", default="/data/sales_summary.csv", help="Path to output CSV file")
    parser.add_argument("--log-level", default="INFO", choices=["INFO", "DEBUG", "ERROR"], help="Logging level")
    return parser.parse_args()

def aggregate_sales(df: pd.DataFrame) -> pd.DataFrame:
    agg_df = (
        df.groupby(["region", "product_category"], as_index=False)
        .agg(
            total_sales=pd.NamedAgg(column="sales_amount", aggfunc="sum"),
            average_quantity=pd.NamedAgg(column="quantity", aggfunc="mean"),
            transaction_count=pd.NamedAgg(column="sales_amount", aggfunc="size"),
        )
    )
    return agg_df

def main():
    args = parse_arguments()
    configure_logging(args.log_level)

    logger = logging.getLogger()
    try:
        logger.info("Starting sales summary job")
        df = pd.read_csv(args.input)
        logger.info(f"Read {len(df)} records from {args.input}")

        if not {"region", "product_category", "sales_amount", "quantity"}.issubset(df.columns):
            missing = {"region", "product_category", "sales_amount", "quantity"} - set(df.columns)
            raise ValueError(f"Input file is missing required columns: {', '.join(missing)}")

        summary_df = aggregate_sales(df)
        summary_df.to_csv(args.output, index=False)
        logger.info(f"Aggregated data written to {args.output}")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error during processing: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
