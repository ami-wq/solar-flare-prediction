"""Schema definitions for SWAN-SF multivariate time-series Parquet files."""

# 1. HARP Meta Data
HARP_META_COLUMNS: list[str] = [
    "harp_number",
    "id",
    "obs_start",
    "ll_lon",
    "ll_lat",
    "ur_lon",
    "ur_lat",
]

# 2. Magnetic Field Parameters
MAGNETIC_CORE_COLUMNS: list[str] = [
    "totfz",
    "errtotfz",
    "totfx",
    "errtotfx",
    "totfy",
    "errtotfy",
    "totbsq",
    "errtotbsq",
    "epsz",
    "errepsz",
    "epsx",
    "errepsx",
    "epsy",
    "errepsy",
    "usflux",
    "errvf",
    "meangam",
    "errgam",
    "meangbt",
    "errbt",
    "meangbz",
    "errbz",
    "meangbh",
    "errbh",
    "meanjzd",
    "errjz",
    "totusjz",
    "errusi",
    "meanalp",
    "erralp",
    "meanjzh",
    "errmih",
    "totusjh",
    "errtui",
    "absnjzh",
    "errtai",
    "savncpp",
    "errjht",
    "meanpot",
    "errmpot",
    "totpot",
    "errtpot",
    "meanshr",
    "errmsha",
    "shrgt45",
    "r_value",
]

MAGNETIC_W_EXCLUDED: set[str] = {"meanshr", "errmsha", "shrgt45"}

MAGNETIC_W_COLUMNS: list[str] = [
    f"w_{col}" for col in MAGNETIC_CORE_COLUMNS if col not in MAGNETIC_W_EXCLUDED
]

MAGNETIC_COLUMNS: list[str] = MAGNETIC_CORE_COLUMNS + MAGNETIC_W_COLUMNS

# 3. Texture Parameters
AIA_WAVELENGTHS: list[str] = [
    "94",
    "131",
    "171",
    "193",
    "211",
    "304",
    "335",
    "1600",
    "1700",
]

AIA_TEXTURE_PREFIXES: list[str] = [
    "entropy_",
    "mean_",
    "std_",
    "fractal_dim_",
    "skewness_",
    "kurtosis_",
    "uniformity_",
    "rel_smoothness_",
    "t_contrast_",
    "t_direction_",
]

AIA_TEXTURE_COLUMNS: list[str] = [
    f"{prefix}{wl}" for prefix in AIA_TEXTURE_PREFIXES for wl in AIA_WAVELENGTHS
]

# 4. Flare Meta Data
FLARE_META_COLUMNS: list[str] = [
    "start_time",
    "peak_time",
    "end_time",
    "goes_class",
    "confidence",
    "has_goes",
    "has_ssw",
    "has_xrt",
    "harp_vote",
    "max_pair_distance_deg",
]

# 5. Slicing Meta Data
SLICING_META_COLUMNS: list[str] = [
    "slice_id",
    "slice_start_time",
    "obs_end_time",
    "pred_start_time",
    "pred_end_time",
    "peak_class",
]

REQUIRED_COLUMNS: list[str] = (
    HARP_META_COLUMNS
    + MAGNETIC_COLUMNS
    + AIA_TEXTURE_COLUMNS
    + FLARE_META_COLUMNS
    + SLICING_META_COLUMNS
)

# Canonical column names for time-series slicing and target
SLICE_KEY_COL: str = "slice_id"
OBS_TIME_COL: str = "obs_start"
TARGET_LABEL_COL: str = "peak_class"
