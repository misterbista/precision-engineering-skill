def balances(accounts):
    return "\n".join(f"{account.owner}: {grouped(account.balance)}" for account in accounts)


def grouped(money):
    return f"{money.cents // 100:,}.{money.cents % 100:02}"
