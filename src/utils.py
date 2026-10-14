"""Small helper functions used by several notebooks.

Each notebook imports these with:
    from src.utils import get_api_key, profile, iqr_outliers
"""
import os

import pandas as pd
from dotenv import load_dotenv

from src.config import PROJECT_ROOT, TIMEFRAME


def get_api_key(name):
    """Read an API key from the .env file in the project folder.
    """
    env_file = PROJECT_ROOT / ".env"
    load_dotenv(env_file)          # loads the lines in .env as environment variables
    key = os.getenv(name, "")      # returns "" if the key is not there
    key = key.strip()

    if key == "":
        raise RuntimeError(f"{name} is empty. Paste your key into {env_file}")
    return key


def profile(df, name=""):
    """Print a summary of a table and return one row per column.

    The returned table shows, for every column:
      - dtype       : the data type (number, text, date ...)
      - n_missing   : how many values are empty (NaN)
      - pct_missing : the same, as a percent of all rows
      - n_unique    : how many different values the column has
    """
    n_rows = len(df)
    n_cols = df.shape[1]
    n_duplicates = df.duplicated().sum()
    print(f"{name}: {n_rows:,} rows, {n_cols} columns, {n_duplicates:,} duplicate rows")

    summary = pd.DataFrame()
    summary["dtype"] = df.dtypes.astype(str)
    summary["n_missing"] = df.isna().sum()
    summary["pct_missing"] = (df.isna().mean() * 100).round(2)
    summary["n_unique"] = df.nunique()
    return summary


def iqr_outliers(values, k=1.5):
    """Flag outliers with the IQR rule.

    A value is an outlier if it is below  Q1 - 1.5 * IQR
    or above Q3 + 1.5 * IQR, where IQR = Q3 - Q1.
    Returns a True/False Series the same length as `values`.
    """
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - k * iqr
    upper_limit = q3 + k * iqr

    is_outlier = (values < lower_limit) | (values > upper_limit)
    return is_outlier


def get_regime(date):
    """Return "pre", "disruption" or "post" for one date, using TIMEFRAME in config.py."""
    month = pd.Timestamp(date).strftime("%Y-%m")     # e.g. "2018-07"
    for regime_name, (first_month, last_month) in TIMEFRAME.items():
        if first_month <= month <= last_month:       # "YYYY-MM" text sorts like dates
            return regime_name
    return None
