from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_items():
    return [
        {"id": 1, "name": "First"},
        {"id": 2, "name": "Second"},
    ]
