import os
import secrets
from urllib.parse import urlencode

from backend.graphql.queries.user import VIEWER
from fastapi import APIRouter, HTTPException, Request
from backend.services.session import session
from dotenv import load_dotenv
from fastapi.responses import RedirectResponse
import httpx

router = APIRouter(prefix="/auth", tags=["Authentication"])

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

AUTH_URL = "https://anilist.co/api/v2/oauth/authorize"
TOKEN_URL = "https://anilist.co/api/v2/oauth/token"

access_token = None
oauth_states = {}

@router.get("/login")
async def login(redirect_url: str = "/anime-list"):
    state = secrets.token_urlsafe(32)
    oauth_states[state] = redirect_url
    params = {
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "state": state,
    }

    login_url = f"{AUTH_URL}?{urlencode(params)}"
    return RedirectResponse(login_url)

@router.get("/callback")
async def auth_callback(code: str, state: str, request: Request):
    redirect_url = oauth_states.pop(state, None)

    if redirect_url is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired OAuth state",
        )

    payload = {
        "grant_type": "authorization_code",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "redirect_uri": REDIRECT_URI,
        "code": code,
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(TOKEN_URL, json=payload)

    if response.status_code != 200:
        raise HTTPException(
            status_code=400,
            detail="Token exchange failed"
        )

    token = response.json()["access_token"]

    anilist = request.app.state.anilist

    result = await anilist.execute(
            query=VIEWER,
            access_token=token,
        )
    
    session.access_token = token
    session.user = result["Viewer"]

    return RedirectResponse(redirect_url)