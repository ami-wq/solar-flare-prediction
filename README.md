# Solar Flare Prediction (SWAN-SF-V2)

End-to-end machine learning pipeline for forecasting solar flares (`M`/`X` vs. `C`/`B`/`NF`) from multivariate
space-weather time series in the **SWAN-SF-V2** (Space Weather Analytics for Solar Flares) dataset.

> **Project Status:** Stage 1 complete — data validation, slice auditing, and window-level feature extraction. Model
> training, validation, and evaluation modules are in progress.

## Roadmap

* [x] **Data Ingestion & Schema Validation:** Parquet discovery, strict column contract enforcement, and slice integrity
  checks.
* [x] **Baseline Feature Engineering:** Window-level statistical aggregation (`mean`, `std`, `last`) across photospheric
  magnetic and coronal AIA texture series.
* [ ] **Modeling & Validation:** Partition-aware cross-validation (to prevent temporal leakage) and baseline
  classifiers.
* [ ] **Evaluation & Error Analysis:** Flare-forecasting metrics (TSS, HSS, PR-AUC) and threshold calibration.

## Project Structure

```text
solar-flare-prediction/
├── data/
│   ├── raw/                  # Raw SWAN-SF partitions (ignored by git)
│   └── processed/            # Generated feature tables (.parquet)
├── scripts/
│   ├── inspect_slices.py     # Diagnostics for slice lengths, cadence, and label consistency
│   └── build_features.py     # CLI script for generating tabular features from time windows
├── src/
│   ├── data/
│   │   ├── loader.py         # Discovery and schema validation for Parquet files
│   │   └── schema.py         # SWAN-SF column contract (magnetic fields, AIA textures, metadata)
│   └── features/
│       └── windows.py        # Window aggregation (mean, std, last) and target encoding
├── .env.example              # Environment variable template
├── .gitignore                # Rules excluding data artifacts, environments, and cache files
├── pyproject.toml            # Dependencies and linter configuration
└── README.md
```

## Quick Start

### 1. Install Dependencies

Using a Python 3.14+ virtual environment is recommended:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# .venv\Scripts\Activate.ps1  # Windows PowerShell

pip install -e .
```

*(If not installing in editable mode, run scripts from the repository root via `python -m scripts.<script_name>`).*

### 2. Configure Environment

Copy `.env.example` to `.env` and set the path to your SWAN-SF Parquet directory:

```bash
cp .env.example .env
```

Example `.env`:

```env
SWAN_DATA_ROOT=D:/datasets/swan_sf
```

### 3. Run Current Pipeline

**Inspect time-series slices (EDA / sanity check):**

```bash
python -m scripts.inspect_slices
```

**Build the window-level feature table:**

```bash
python -m scripts.build_features --output data/processed/features_xm_vs_cbn.parquet
```

## Current Feature Set & Target

* **Input series (`171` raw features):**
    * `81` photospheric magnetic field parameters (`MAGNETIC_COLUMNS`, including `r_value`-weighted `w_*` variants).
    * `90` coronal texture features (`AIA_TEXTURE_COLUMNS`: 10 statistics across 9 AIA wavelengths).
* **Window aggregation (`slice_id`):** computes `mean`, `std`, and `last` for each series (`513` numeric features plus
  partition and slice length metadata).
* **Target variable (`y`):** binary label derived from `peak_class` (`1` for `M` and `X` flares, `0` for `C`, `B`, and
  `NF`).

# Data Source

This project uses the **SWAN-SF-V2** (Space Weather Analytics for Solar Flares) benchmark dataset by Kempton et al. (
2026),
*Scientific Data* (`DOI: 10.48550/arXiv.2610.04591`). The raw dataset is not distributed in this repository.

## Copyright & Usage

Copyright © 2026 [@ami-wq](https://github.com/ami-wq). All rights reserved.

This repository is publicly available for viewing, educational reference, and forking on GitHub.