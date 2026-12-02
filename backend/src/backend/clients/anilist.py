import httpx

class AniListClient:
    BASE_URL = "https://graphql.anilist.co"

    def __init__(self, http: httpx.AsyncClient):
        self.http = http

    async def execute(
        self,
        query: str,
        variables: dict | None = None,
        access_token: str | None = None,
    ):
        headers = {}

        if access_token:
            headers["Authorization"] = f"Bearer {access_token}"

        response = await self.http.post(
            self.BASE_URL,
            json={
                "query": query,
                "variables": variables or {},
            },
            headers=headers,
        )

        response.raise_for_status()

        result = response.json()

        if "errors" in result:
            raise Exception(result["errors"])

        return result["data"]
