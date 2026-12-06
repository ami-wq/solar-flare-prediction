"""Diagnostic script to inspect SWAN-SF time-series slice structure and integrity."""

import logging

import pandas as pd
from dotenv import load_dotenv

from src.data.loader import get_valid_parquet_files, partition_of, read_swan_file
from src.data.schema import (
    OBS_TIME_COL,
    REQUIRED_COLUMNS,
    SLICE_KEY_COL,
    TARGET_LABEL_COL,
)

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    load_dotenv()

    files = get_valid_parquet_files(REQUIRED_COLUMNS)
    logger.info("Valid Parquet files found: %d", len(files))

    # 1. Inspect slice sizes and label consistency on the first file
    df = read_swan_file(
        files[0], columns=[SLICE_KEY_COL, OBS_TIME_COL, TARGET_LABEL_COL]
    )
    sizes = df.groupby(SLICE_KEY_COL).size()
    print("\nRows per slice (first file):")
    print(sizes.describe())
    print(sizes.value_counts().head(10))
    print(
        f"Single label per slice: {df.groupby(SLICE_KEY_COL)[TARGET_LABEL_COL].nunique().eq(1).all()}"
    )

    # 2. Check whether any slice spans multiple files within a partition
    parts = []
    for fp in files:
        ids = read_swan_file(fp, columns=[SLICE_KEY_COL])[
            SLICE_KEY_COL
        ].drop_duplicates()
        parts.append(
            pd.DataFrame(
                {"partition": partition_of(fp), "file": fp.name, SLICE_KEY_COL: ids}
            )
        )
    ids_all = pd.concat(parts, ignore_index=True)

    n_files = ids_all.groupby(["partition", SLICE_KEY_COL])["file"].nunique()
    print(f"\nTotal unique (partition, slice_id) pairs: {len(n_files):,}")
    print(f"Slices split across >1 file: {(n_files > 1).sum():,}")

    # 3. Inspect temporal resolution and duration on full 61-step slices
    full_slices = sizes[sizes == 61].index
    sub = df[df[SLICE_KEY_COL].isin(full_slices)].sort_values(
        [SLICE_KEY_COL, OBS_TIME_COL]
    )

    print(
        "Duplicate timestamps in full slices:",
        sub.duplicated([SLICE_KEY_COL, OBS_TIME_COL]).sum(),
    )
    span = sub.groupby(SLICE_KEY_COL)[OBS_TIME_COL].agg(lambda s: s.max() - s.min())
    print("\nSlice duration summary:")
    print(span.describe())
    print("\nTop timestamp intervals:")
    print(
        sub.groupby(SLICE_KEY_COL)[OBS_TIME_COL]
        .apply(lambda s: s.diff().dropna().value_counts().head(3))
        .head(10)
    )

    # 4. Verify whether duplicate timestamps are exact row duplicates
    print("Exact duplicates across all columns:", sub.duplicated(keep="first").sum())


if __name__ == "__main__":
    main()
