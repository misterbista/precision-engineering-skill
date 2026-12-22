def balances(accounts):
    return "\n".join(f"{account.owner}: {account.balance}" for account in accounts)
