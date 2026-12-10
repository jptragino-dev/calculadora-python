"""Calculadora de terminal com as quatro operações básicas."""

OPERACOES = {
    "a": ("Adição", lambda x, y: x + y),
    "s": ("Subtração", lambda x, y: x - y),
    "m": ("Multiplicação", lambda x, y: x * y),
    "d": ("Divisão", lambda x, y: x / y),
}


def calcular(num1: float, num2: float, operacao: str) -> float:
    """Aplica a operação escolhida aos dois números.

    Lança ValueError para operação inválida e ZeroDivisionError para divisão por zero.
    """
    operacao = operacao.strip().lower()
    if operacao not in OPERACOES:
        raise ValueError(f"Operação inválida: {operacao!r}")
    if operacao == "d" and num2 == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return OPERACOES[operacao][1](num1, num2)


def ler_numero(mensagem: str) -> float:
    """Pede um número até o usuário digitar um valor válido."""
    while True:
        valor = input(mensagem).replace(",", ".")
        try:
            return float(valor)
        except ValueError:
            print("Valor inválido. Digite um número (ex.: 10 ou 2.5).")


def formatar(resultado: float) -> str:
    """Mostra inteiros sem casas decimais (10 em vez de 10.0)."""
    return str(int(resultado)) if float(resultado).is_integer() else f"{resultado:.4g}"


def main() -> None:
    print("=== Calculadora ===")
    while True:
        num1 = ler_numero("Primeiro número: ")
        num2 = ler_numero("Segundo número: ")
        opcoes = "  ".join(f"({k}) {nome}" for k, (nome, _) in OPERACOES.items())
        operacao = input(f"Operação -> {opcoes}: ")

        try:
            print(f"Resultado: {formatar(calcular(num1, num2, operacao))}")
        except (ValueError, ZeroDivisionError) as erro:
            print(f"Erro: {erro}")

        if input("Calcular de novo? (s/n): ").strip().lower() != "s":
            print("Até mais!")
            break


if __name__ == "__main__":
    main()
