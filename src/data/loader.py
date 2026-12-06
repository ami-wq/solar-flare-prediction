"""Utilities for discovering, validating, and reading SWAN-SF Parquet files."""

import logging
import os
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

logger = logging.getLogger(__name__)


def get_valid_parquet_files(
    expected_columns: list[str], env_var_name: str = "SWAN_DATA_ROOT"
) -> list[Path]:
    """Recursively find Parquet files matching the expected column schema."""
    dir_path_str = os.getenv(env_var_name)
    if not dir_path_str:
        raise OSError(
            f'Data directory path is not set: environment variable "{env_var_name}" is missing or empty.'
        )

    root_dir = Path(dir_path_str)
    if not root_dir.exists():
        raise FileNotFoundError(
            f'Directory does not exist at path: "{root_dir}" (from "{env_var_name}").'
        )
    if not root_dir.is_dir():
        raise NotADirectoryError(
            f'Expected a directory path, but got a file: "{root_dir}" (from "{env_var_name}").'
        )

    all_parquet_files = sorted(root_dir.rglob("*.parquet"))
    valid_files: list[Path] = []
    expected_set = set(expected_columns)

    for file_path in all_parquet_files:
        try:
            schema = pq.read_schema(file_path)
            actual_columns = schema.names

            if (
                len(actual_columns) == len(expected_columns)
                and set(actual_columns) == expected_set
            ):
                valid_files.append(file_path)
            else:
                logger.warning('Skipped "%s": schema mismatch.', file_path.name)

        except Exception as exc:
            logger.warning('Failed to read metadata for "%s": %s', file_path, exc)

    if not valid_files:
        raise FileNotFoundError(
            f'No valid Parquet files matching the expected schema were found in "{root_dir}"'
        )

    return valid_files


def read_swan_file(fp: Path, columns: list[str] | None = None) -> pd.DataFrame:
    """Read selected columns from a SWAN-SF Parquet file."""
    return pd.read_parquet(fp, columns=columns, engine="pyarrow")


def partition_of(fp: Path) -> str:
    """Extract partition name (parent directory) from a file path."""
    return fp.parent.name
