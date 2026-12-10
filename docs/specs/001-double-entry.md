# SPEC 001: Validação de partidas dobradas

## Objetivo
Verificar se um lançamento contábil está equilibrado.

## Regras
1. Cada partida tem conta, valor e tipo (débito ou crédito).
2. O valor é `Decimal`, finito e maior que zero.
3. O lançamento é válido quando a soma dos débitos é igual à dos créditos.
4. Lançamento sem partidas é inválido.

## Critérios de aceite
- Débitos `0.10 + 0.20` e crédito `0.30` resultam em equilibrado.
- Débito `10` e crédito `9` resultam em desequilibrado.

Testes: `tests/test_double_entry.py`.
