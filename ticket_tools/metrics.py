import pandas as pd


def hours_to_resolve(tickets: pd.DataFrame) -> pd.Series:
    """Hours between ``opened_at`` and ``resolved_at`` for each ticket.

    Both columns hold timestamps (datetime64). Tickets that are not resolved
    yet have ``resolved_at`` set to NaT and must yield NaN.
    """
    elapsed = tickets["resolved_at"] - tickets["opened_at"]
    return elapsed.dt.seconds / 3600
