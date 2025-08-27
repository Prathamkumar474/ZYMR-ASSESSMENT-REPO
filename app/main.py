# app/main.py
from fastapi import FastAPI
from app.routers.movies import router as movies_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Movie Management API",
)

@app.get("/")
def health():
    return {"status": "ok"}

app.include_router(movies_router, prefix="/movies", tags=["movies"])
