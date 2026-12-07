"""Integration and derived-variable functions for the CRM Sales Opportunities project."""
import pandas as pd

CLOSED_STAGES = ["Won", "Lost"]


def merge_tables(pipeline: pd.DataFrame, products: pd.DataFrame,
                 teams: pd.DataFrame, accounts: pd.DataFrame) -> pd.DataFrame:
    """Add product, sales-team and account information to every opportunity."""
    return (
        pipeline
        .merge(products, on="product", how="left", validate="many_to_one")
        .merge(teams, on="sales_agent", how="left", validate="many_to_one")
        .merge(accounts, on="account", how="left", validate="many_to_one")
    )


def add_deal_features(deals: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the deals with derived variables used in the analysis."""
    out = deals.copy()
    out["is_closed"] = out["deal_stage"].isin(CLOSED_STAGES)
    out["is_won"] = out["deal_stage"].eq("Won")
    out["sales_cycle_days"] = (out["close_date"] - out["engage_date"]).dt.days
    out["close_month"] = out["close_date"].dt.to_period("M")
    out["price_ratio"] = (out["close_value"] / out["sales_price"]).where(out["is_won"])
    return out




def win_rate_by(deals: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Closed deals, won deals, win rate and won revenue for each value of group_col."""
    closed = deals[deals["is_closed"]]
    return (
        closed.groupby(group_col, observed=True)
        .agg(
            closed_deals=("is_won", "size"),
            won_deals=("is_won", "sum"),
            win_rate=("is_won", "mean"),
            revenue_usd=("close_value", "sum"),
        )
        .sort_values("win_rate", ascending=False)
    )