from fastapi import FastAPI
from app.api.items import router as items_router

app = FastAPI(title="Hackathon API")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(items_router, prefix="/api/items", tags=["items"])
