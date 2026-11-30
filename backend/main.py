from backend.api.history_routes import router as history_router
from fastapi import FastAPI
from backend.api.routes import router
from backend.auth.routes import router as auth_router


app = FastAPI(
    title="ClaimGuard AI",
    description=(
        "AI-Native Multi-Agent Claim Verification "
        "and Evidence Intelligence System"
    ),
    version="1.0.0"
)

app.include_router(router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to ClaimGuard AI",
        "status": "Backend is running",
        "version": "1.0.0"
    }

app.include_router(history_router)
