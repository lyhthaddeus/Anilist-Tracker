class Session:
    def __init__(self):
        self.access_token: str | None = None
        self.user: dict | None = None

    @property
    def is_authenticated(self):
        return self.access_token is not None


session = Session()