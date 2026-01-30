from fastapi import FastAPI
from app.users.routes import router as users_router
from app.accounts.routes import router as accounts_router

app = FastAPI(title="Hackathon API")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(users_router, prefix="/api/users", tags=["users"])
app.include_router(accounts_router, prefix="/api/accounts", tags=["accounts"])
