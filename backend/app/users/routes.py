from fastapi import APIRouter, HTTPException
from .models import User
from .service import list_users, get_user, create_user, delete_user

router = APIRouter()


@router.get("/", response_model=list[User])
def route_list_users():
    return list_users()


@router.get("/{user_id}", response_model=User)
def route_get_user(user_id: int):
    user = get_user(user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return user


@router.post("/", response_model=User)
def route_create_user(user: User):
    return create_user(user)


@router.delete("/{user_id}")
def route_delete_user(user_id: int):
    if not delete_user(user_id):
        raise HTTPException(404, "User not found")
    return {"status": "deleted"}
