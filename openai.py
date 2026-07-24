class OpenAI:
    """Minimal compatibility stub for the lab tests.

    The exercises patch ``openai.OpenAI`` and expect the imported symbol to be
    usable inside the functions. This stub keeps the module importable without
    requiring the optional OpenAI SDK to be installed.
    """

    def __init__(self, *args, **kwargs):
        self.chat = type("Chat", (), {})()
        self.chat.completions = type("Completions", (), {})()
        self.chat.completions.create = lambda *a, **k: None
