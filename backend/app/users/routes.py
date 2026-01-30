from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.database import get_session
from .models import User
from .service import list_users, get_user, create_user, delete_user

router = APIRouter()


@router.get("/", response_model=list[User])
def route_list_users(session: Session = Depends(get_session)):
    return list_users(session)


@router.get("/{user_id}", response_model=User)
def route_get_user(user_id: int, session: Session = Depends(get_session)):
    user = get_user(user_id, session)
    if not user:
        raise HTTPException(404, "User not found")
    return user


@router.post("/", response_model=User)
def route_create_user(user: User, session: Session = Depends(get_session)):
    return create_user(user, session)


@router.delete("/{user_id}")
def route_delete_user(user_id: int, session: Session = Depends(get_session)):
    if not delete_user(user_id, session):
        raise HTTPException(404, "User not found")
    return {"status": "deleted"}
