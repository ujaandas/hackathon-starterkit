from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class Item(BaseModel):
    id: int
    name: str


fake_items = [
    Item(id=1, name="First"),
    Item(id=2, name="Second"),
]


@router.get("/", response_model=list[Item])
def list_items():
    return fake_items


@router.post("/", response_model=Item)
def create_item(item: Item):
    fake_items.append(item)
    return item
