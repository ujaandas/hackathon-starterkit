from sqlmodel import SQLModel, Field


class Account(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    balance: float = 0.0
