import pandas as pd

from ticket_tools.metrics import hours_to_resolve


def _tickets(rows):
    return pd.DataFrame(rows, columns=["opened_at", "resolved_at"]).astype(
        "datetime64[ns]"
    )


def test_same_day_resolution():
    df = _tickets([("2024-03-01 09:00", "2024-03-01 15:30")])
    assert hours_to_resolve(df).tolist() == [6.5]


def test_resolution_over_several_days():
    df = _tickets([("2024-03-01 09:00", "2024-03-02 15:00")])
    assert hours_to_resolve(df).tolist() == [30.0]


def test_unresolved_ticket_is_nan():
    df = _tickets([("2024-03-01 09:00", None)])
    assert hours_to_resolve(df).isna().all()
