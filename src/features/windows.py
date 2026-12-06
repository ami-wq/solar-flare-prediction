"""Window-level time-series aggregation and target encoding for SWAN-SF."""

import logging
from pathlib import Path

import pandas as pd

from src.data.loader import get_valid_parquet_files, partition_of, read_swan_file
from src.data.schema import (
    AIA_TEXTURE_COLUMNS,
    MAGNETIC_COLUMNS,
    OBS_TIME_COL,
    REQUIRED_COLUMNS,
    SLICE_KEY_COL,
    TARGET_LABEL_COL,
)

logger = logging.getLogger(__name__)

FEATURE_COLUMNS: list[str] = MAGNETIC_COLUMNS + AIA_TEXTURE_COLUMNS
STATS = ["min", "mean", "std", "last", "max"]


def deduplicate_observations(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Drop duplicate observations for the same slice and timestamp."""
    before = len(df)
    deduped = df.drop_duplicates(subset=[SLICE_KEY_COL, OBS_TIME_COL], keep="first")
    return deduped, before - len(deduped)


def make_target(peak_class: pd.Series) -> pd.Series:
    """Encode binary target: 1 for major flares (M, X), 0 for minor/quiet (C, B, NF)."""
    first_letter = peak_class.astype(str).str.strip().str.upper().str[0]
    return first_letter.isin(["M", "X"]).astype("int8")


def aggregate_windows(
    df: pd.DataFrame, partition: str, source_file: str
) -> pd.DataFrame:
    """Aggregate each time-series slice into a single tabular row with summary statistics."""
    df[FEATURE_COLUMNS] = df[FEATURE_COLUMNS].astype("float32")
    df = df.sort_values([SLICE_KEY_COL, OBS_TIME_COL])

    grouped = df.groupby(SLICE_KEY_COL, sort=False)
    agg = grouped[FEATURE_COLUMNS].agg(STATS)
    agg.columns = [f"{c}__{s}" for c, s in agg.columns]

    meta = grouped.agg(
        peak_class=(TARGET_LABEL_COL, "first"),
        n_rows=(OBS_TIME_COL, "size"),
    )
    meta["y"] = make_target(meta["peak_class"])
    meta["partition"] = partition
    meta["source_file"] = source_file

    out = pd.concat([meta.reset_index(), agg.reset_index(drop=True)], axis=1)
    return out


def build_feature_table(files: list[Path] | None = None) -> pd.DataFrame:
    """Build a unified feature table across all valid SWAN-SF Parquet partitions."""
    files = files or get_valid_parquet_files(REQUIRED_COLUMNS)
    columns = [SLICE_KEY_COL, OBS_TIME_COL, TARGET_LABEL_COL] + FEATURE_COLUMNS

    parts: list[pd.DataFrame] = []
    for i, fp in enumerate(files, 1):
        df = read_swan_file(fp, columns=columns)
        df, n_dups = deduplicate_observations(df)
        part_df = aggregate_windows(df, partition_of(fp), fp.name)
        parts.append(part_df)
        logger.info(
            "[%d/%d] %s: %s windows (dropped %d duplicate rows)",
            i,
            len(files),
            fp.name,
            f"{len(part_df):,}",
            n_dups,
        )

    return pd.concat(parts, ignore_index=True)
