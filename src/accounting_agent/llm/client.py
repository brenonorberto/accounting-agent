"""Porta (interface) de acesso ao LLM, independente de provedor."""

from typing import Protocol


class LLMClient(Protocol):
    def complete(self, *, system: str, prompt: str) -> str:
        """Retorna a resposta do modelo para o prompt informado."""
        ...
