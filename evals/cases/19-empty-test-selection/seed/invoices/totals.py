from decimal import ROUND_HALF_EVEN, Decimal


def format_total(amount):
    return str(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN))
