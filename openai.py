class _Completions:
    def create(self, *args, **kwargs):
        raise NotImplementedError("OpenAI client stub: create should be mocked in tests")


class _Chat:
    def __init__(self):
        self.completions = _Completions()


class OpenAI:
    def __init__(self, api_key=None):
        self.chat = _Chat()
