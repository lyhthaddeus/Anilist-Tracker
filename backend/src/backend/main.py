from fastapi import FastAPI

app = FastAPI(title="AniList Backend")


@app.get("/")
async def root():
    return {"message": "AniList backend is running!"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}
