from fastapi import APIRouter, HTTPException
from .models import Account
from .service import list_accounts, get_account, create_account, update_balance

router = APIRouter()


@router.get("/", response_model=list[Account])
def route_list_accounts():
    return list_accounts()


@router.get("/{account_id}", response_model=Account)
def route_get_account(account_id: int):
    acc = get_account(account_id)
    if not acc:
        raise HTTPException(404, "Account not found")
    return acc


@router.post("/", response_model=Account)
def route_create_account(account: Account):
    return create_account(account)


@router.post("/{account_id}/deposit", response_model=Account)
def route_deposit(account_id: int, amount: float):
    acc = update_balance(account_id, amount)
    if not acc:
        raise HTTPException(404, "Account not found")
    return acc
