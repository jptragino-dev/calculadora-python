import pytest

from calculadora import calcular, formatar


@pytest.mark.parametrize(
    "a, b, op, esperado",
    [(2, 3, "a", 5), (10, 4, "s", 6), (3, 5, "m", 15), (9, 2, "d", 4.5), (2, 3, " A ", 5)],
)
def test_operacoes(a, b, op, esperado):
    assert calcular(a, b, op) == esperado


def test_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        calcular(1, 0, "d")


def test_operacao_invalida():
    with pytest.raises(ValueError):
        calcular(1, 2, "x")


def test_formatar():
    assert formatar(10.0) == "10"
    assert formatar(4.5) == "4.5"
