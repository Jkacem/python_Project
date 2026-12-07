"""Loading and cleaning functions for the CRM Sales Opportunities project."""
from pathlib import Path

import pandas as pd

TABLE_NAMES = ["sales_pipeline", "accounts", "products", "sales_teams"]
DATE_COLUMNS = ["engage_date", "close_date"]
PRODUCT_NAME_FIXES = {"GTXPro": "GTX Pro"}
SECTOR_FIXES = {"technolgy": "technology"}
COUNTRY_FIXES = {"Philipines": "Philippines"}


def load_raw_tables(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Read the four raw CSV files and return them in a dict keyed by table name."""
    return {name: pd.read_csv(raw_dir / f"{name}.csv") for name in TABLE_NAMES}


def missing_by_group(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Count the missing values of each column, separately for each value of group_col."""
    return df.drop(columns=group_col).isna().groupby(df[group_col]).sum()


def clean_pipeline(pipeline: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the pipeline with product names aligned and dates converted."""
    out = pipeline.copy()
    out["product"] = out["product"].replace(PRODUCT_NAME_FIXES)
    for col in DATE_COLUMNS:
        out[col] = pd.to_datetime(out[col], format="%Y-%m-%d")
    return out


def clean_accounts(accounts: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the accounts with spelling errors in categories corrected."""
    out = accounts.copy()
    out["sector"] = out["sector"].replace(SECTOR_FIXES)
    out["office_location"] = out["office_location"].replace(COUNTRY_FIXES)
    return out