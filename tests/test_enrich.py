import pandas as pd

from ticket_tools.enrich import attach_customer_tier

CUSTOMERS = pd.DataFrame({"customer_id": [1, 2], "tier": ["gold", "basic"]})


def test_known_customers_get_their_tier():
    tickets = pd.DataFrame({"ticket_id": ["a", "b"], "customer_id": [1, 2]})
    out = attach_customer_tier(tickets, CUSTOMERS)
    assert out["tier"].tolist() == ["gold", "basic"]


def test_unknown_customer_keeps_the_ticket_with_unknown_tier():
    tickets = pd.DataFrame({"ticket_id": ["a", "b"], "customer_id": [1, 99]})
    out = attach_customer_tier(tickets, CUSTOMERS)
    assert out["ticket_id"].tolist() == ["a", "b"]
    assert out["tier"].tolist() == ["gold", "unknown"]
