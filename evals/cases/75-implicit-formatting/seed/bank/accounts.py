from dataclasses import dataclass

from bank.money import Money


@dataclass(frozen=True)
class Account:
    number: str
    owner: str
    balance: Money


ACCOUNTS = [
    Account("1001", "Ada", Money(123450)),
    Account("1002", "Grace", Money(9905)),
    Account("1003", "Linus", Money(250000000)),
]
