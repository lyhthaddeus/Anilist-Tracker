from fastapi import APIRouter, HTTPException, Request

from backend.services.anime import get_anime_list

router = APIRouter(tags=["Anime"])


@router.get("/anime-list")
async def anime_list(request: Request):
    try:
        return await get_anime_list(request.app.state.anilist)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
