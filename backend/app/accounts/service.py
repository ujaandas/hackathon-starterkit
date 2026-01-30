from sqlmodel import Session, select
from .models import Account


def list_accounts(session: Session):
    return session.exec(select(Account)).all()


def get_account(account_id: int, session: Session):
    return session.get(Account, account_id)


def create_account(account: Account, session: Session):
    session.add(account)
    session.commit()
    session.refresh(account)
    return account


def update_balance(account_id: int, amount: float, session: Session):
    acc = session.get(Account, account_id)
    if not acc:
        return None
    acc.balance += amount
    session.add(acc)
    session.commit()
    session.refresh(acc)
    return acc
