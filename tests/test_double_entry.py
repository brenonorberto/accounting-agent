from decimal import Decimal

import pytest

from accounting_agent.tools import Entry, EntryType, is_balanced


def entry(amount: str, kind: EntryType) -> Entry:
    return Entry("Caixa", Decimal(amount), kind)


def test_balanced_entries_with_cents() -> None:
    entries = [
        entry("0.10", EntryType.DEBIT),
        entry("0.20", EntryType.DEBIT),
        entry("0.30", EntryType.CREDIT),
    ]
    assert is_balanced(entries)


def test_unbalanced_entries() -> None:
    assert not is_balanced([entry("10", EntryType.DEBIT), entry("9", EntryType.CREDIT)])


def test_empty_is_not_balanced() -> None:
    assert not is_balanced([])


@pytest.mark.parametrize("amount", ["0", "-1", "NaN", "Infinity"])
def test_invalid_amount_is_rejected(amount: str) -> None:
    with pytest.raises(ValueError):
        entry(amount, EntryType.DEBIT)
