"""Partidas dobradas: o total de débitos deve ser igual ao de créditos."""

from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum


class EntryType(StrEnum):
    DEBIT = "debit"
    CREDIT = "credit"


@dataclass(frozen=True, slots=True)
class Entry:
    account: str
    amount: Decimal
    type: EntryType

    def __post_init__(self) -> None:
        if not self.account.strip():
            raise ValueError("A conta é obrigatória.")
        if not isinstance(self.amount, Decimal):
            raise TypeError("Valores monetários devem usar Decimal.")
        if not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("O valor deve ser positivo e finito.")


def is_balanced(entries: Sequence[Entry]) -> bool:
    if not entries:
        return False
    debits = sum((e.amount for e in entries if e.type is EntryType.DEBIT), Decimal(0))
    credits = sum((e.amount for e in entries if e.type is EntryType.CREDIT), Decimal(0))
    return debits == credits
