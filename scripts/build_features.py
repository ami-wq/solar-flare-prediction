"""Entrypoint script to generate aggregated window-level features from SWAN-SF."""

import argparse
import logging
from pathlib import Path

from dotenv import load_dotenv

from src.features.windows import build_feature_table

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

DEFAULT_OUT = Path("data/processed/features_xm_vs_cbn.parquet")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build window-level feature table from SWAN-SF Parquet files."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUT,
        help=f"Output Parquet path (default: {DEFAULT_OUT})",
    )
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()

    table = build_feature_table()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    table.to_parquet(args.output, index=False)
    logger.info(
        "Saved: %s (%s rows, %d columns)",
        args.output,
        f"{len(table):,}",
        table.shape[1],
    )


if __name__ == "__main__":
    main()
