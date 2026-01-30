from fastapi import FastAPI
from app.config import settings
from app.database import init_db
from app.users.routes import router as users_router
from app.accounts.routes import router as accounts_router
from app.auth.routes import router as auth_router

app = FastAPI(title="Hackathon API", debug=(settings.ENV == "dev"))


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.ENV}


app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(users_router, prefix="/api/users", tags=["users"])
app.include_router(accounts_router, prefix="/api/accounts", tags=["accounts"])
