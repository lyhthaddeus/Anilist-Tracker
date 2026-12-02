import httpx
from fastapi import FastAPI

from fastapi import FastAPI
from contextlib import asynccontextmanager

from backend.clients.anilist import AniListClient
from backend.api.router import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with httpx.AsyncClient(timeout=30.0) as http:
        app.state.anilist = AniListClient(http)
        yield


app = FastAPI(
    title="AniList Backend",
    lifespan=lifespan,
)


app.include_router(api_router)

@app.get("/")
async def root():
    return {"message": "AniList backend is running!"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}
