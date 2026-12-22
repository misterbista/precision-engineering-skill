REFUNDS = [
    {"order": "A1", "kind": "full", "amount": 5000, "void": True},
    {"order": "A1", "kind": "partial", "amount": 1200, "void": False},
    {"order": "A1", "kind": "partial", "amount": 300, "void": False},
    {"order": "A1", "kind": "partial", "amount": 700, "void": True},
    {"order": "B2", "kind": "full", "amount": 2500, "void": False},
]


def refunds_for(order):
    return [refund for refund in REFUNDS if refund["order"] == order]
