from refunds.ledger import refunds_for


def refunded(order):
    return sum(refund["amount"] for refund in refunds_for(order) if not refund["void"])
