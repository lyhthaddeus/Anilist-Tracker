from backend.graphql.queries.anime import ANIME_LIST
from backend.services.session import session
from backend.clients.anilist import AniListClient


async def get_anime_list(client: AniListClient):
    if not session.access_token or not session.user:
        raise ValueError("Not authenticated")

    return await client.execute(
        query=ANIME_LIST,
        variables={
            "userId": session.user["id"],
            "type": "ANIME",
        },
        access_token=session.access_token,
    )
