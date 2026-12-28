from langchain_ollama import ChatOllama

from .config import MODEL


class ChatOllamaRails(ChatOllama):
    """Repris du notebook : replace temperature / max_tokens dans `options` pour Ollama."""

    def _chat_params(self, messages, stop=None, **kwargs):
        extra = {k: kwargs.pop(k) for k in ("temperature", "max_tokens") if k in kwargs}
        params = super()._chat_params(messages, stop, **kwargs)
        if "temperature" in extra:
            params["options"] = {**(params["options"] or {}), "temperature": extra["temperature"]}
        if "max_tokens" in extra:
            params["options"] = {**(params["options"] or {}), "num_predict": extra["max_tokens"]}
        return params


def make_llm():
    return ChatOllamaRails(model=MODEL, temperature=0, reasoning=False, num_ctx=8192)
