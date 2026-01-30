from .models import Account

_fake_accounts: list[Account] = [
    Account(id=1, user_id=1, balance=100.0),
    Account(id=2, user_id=2, balance=50.0),
]


def list_accounts() -> list[Account]:
    return _fake_accounts


def get_account(account_id: int) -> Account | None:
    return next((a for a in _fake_accounts if a.id == account_id), None)


def create_account(account: Account) -> Account:
    _fake_accounts.append(account)
    return account


def update_balance(account_id: int, amount: float) -> Account | None:
    acc = get_account(account_id)
    if acc:
        acc.balance += amount
    return acc
