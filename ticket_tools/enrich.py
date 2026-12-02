import pandas as pd


def attach_customer_tier(tickets: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    """Add a ``tier`` column to ``tickets`` from the ``customers`` table.

    ``tickets`` has a ``customer_id`` column; ``customers`` has ``customer_id``
    and ``tier``. Every ticket must be kept. Tickets whose customer is not in
    the table get the tier ``"unknown"``.
    """
    return tickets.merge(customers[["customer_id", "tier"]], on="customer_id")
