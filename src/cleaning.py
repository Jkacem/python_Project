"""Loading and cleaning functions for the CRM Sales Opportunities project."""
from pathlib import Path

import pandas as pd

TABLE_NAMES = ["sales_pipeline", "accounts", "products", "sales_teams"]


def load_raw_tables(raw_dir: Path) -> dict[str, pd.DataFrame]:
    """Read the four raw CSV files and return them in a dict keyed by table name."""
    return {name: pd.read_csv(raw_dir / f"{name}.csv") for name in TABLE_NAMES}