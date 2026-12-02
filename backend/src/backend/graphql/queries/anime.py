ANIME_LIST = """
query ($userId: Int!, $type: MediaType!) {
    MediaListCollection(
        userId: $userId,
        type: $type
    ) {
        lists {
            name
            entries {
                id
                status
                progress
                score
                media {
                    id
                    title {
                        romaji
                        english
                    }
                    episodes
                    coverImage {
                        medium
                    }
                }
            }
        }
    }
}
"""
