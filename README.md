# Solar Flare Prediction (SWAN-SF-V2)

End-to-end machine learning pipeline for forecasting solar flares (`M`/`X` vs. `C`/`B`/`NF`) from multivariate
space-weather time series in the **SWAN-SF-V2** (Space Weather Analytics for Solar Flares) dataset.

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

# Data Source

This project uses the **SWAN-SF-V2** (Space Weather Analytics for Solar Flares) benchmark dataset by Kempton et al. (
2026),
*Scientific Data* (`DOI: 10.48550/arXiv.2610.04591`). The raw dataset is not distributed in this repository.

## Copyright & Usage

Copyright © 2026 [@ami-wq](https://github.com/ami-wq). All rights reserved.

This repository is publicly available for viewing, educational reference, and forking on GitHub.