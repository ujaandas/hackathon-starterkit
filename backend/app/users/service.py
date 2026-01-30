from .models import User

_fake_users: list[User] = [
    User(id=1, name="Alice", email="alice@example.com"),
    User(id=2, name="Bob", email="bob@example.com"),
]


def list_users() -> list[User]:
    return _fake_users


def get_user(user_id: int) -> User | None:
    return next((u for u in _fake_users if u.id == user_id), None)


def create_user(user: User) -> User:
    _fake_users.append(user)
    return user


def delete_user(user_id: int) -> bool:
    global _fake_users
    before = len(_fake_users)
    _fake_users = [u for u in _fake_users if u.id != user_id]
    return len(_fake_users) < before
