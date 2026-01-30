from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.database import get_session
from .models import LoginRequest, Token
from .service import authenticate_user, create_access_token

router = APIRouter()


@router.post("/login", response_model=Token)
def login(data: LoginRequest, session: Session = Depends(get_session)):
    user = authenticate_user(data.email, data.password, session)
    if not user:
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({"sub": str(user.id)})
    return Token(access_token=token)
