from accounting_agent.llm import LLMClient

SYSTEM_PROMPT = (
    "Você é um assistente contábil. Responda com objetividade, "
    "não invente valores e informe quando faltar dado."
)
MAX_QUESTION_LENGTH = 4_000


class AccountingAgent:
    def __init__(self, llm: LLMClient) -> None:
        self._llm = llm

    def ask(self, question: str) -> str:
        question = question.strip()
        if not question:
            raise ValueError("A pergunta não pode ser vazia.")
        if len(question) > MAX_QUESTION_LENGTH:
            raise ValueError(f"A pergunta excede {MAX_QUESTION_LENGTH} caracteres.")
        return self._llm.complete(system=SYSTEM_PROMPT, prompt=question)
