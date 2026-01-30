from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.database import get_session
from .models import Account
from .service import list_accounts, get_account, create_account, update_balance

router = APIRouter()


@router.get("/", response_model=list[Account])
def route_list_accounts(session: Session = Depends(get_session)):
    return list_accounts(session)


@router.get("/{account_id}", response_model=Account)
def route_get_account(account_id: int, session: Session = Depends(get_session)):
    acc = get_account(account_id, session)
    if not acc:
        raise HTTPException(404, "Account not found")
    return acc


@router.post("/", response_model=Account)
def route_create_account(account: Account, session: Session = Depends(get_session)):
    return create_account(account, session)


@router.post("/{account_id}/deposit", response_model=Account)
def route_deposit(
    account_id: int, amount: float, session: Session = Depends(get_session)
):
    acc = update_balance(account_id, amount, session)
    if not acc:
        raise HTTPException(404, "Account not found")
    return acc
