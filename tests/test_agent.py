import pytest

from accounting_agent.agents import AccountingAgent


class FakeLLM:
    def complete(self, *, system: str, prompt: str) -> str:
        return f"eco: {prompt}"


def test_agent_delegates_to_llm() -> None:
    assert AccountingAgent(FakeLLM()).ask("  O que é DRE? ") == "eco: O que é DRE?"


@pytest.mark.parametrize("question", ["   ", "x" * 4_001])
def test_agent_rejects_invalid_question(question: str) -> None:
    with pytest.raises(ValueError):
        AccountingAgent(FakeLLM()).ask(question)
