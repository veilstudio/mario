"""Programa simples para trabalhar com números.

Funcionalidades:
1) Mostrar números de 1 até N.
2) Mostrar pares e ímpares de 1 até N.
3) Calcular soma de 1 até N.
"""


def ler_inteiro_positivo(mensagem: str) -> int:
    """Lê um número inteiro positivo digitado pelo usuário."""
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
            if valor > 0:
                return valor
            print("Digite um número maior que zero.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def mostrar_numeros_ate_n(n: int) -> None:
    numeros = list(range(1, n + 1))
    print(f"Números de 1 até {n}: {numeros}")


def mostrar_pares_e_impares(n: int) -> None:
    pares = [numero for numero in range(1, n + 1) if numero % 2 == 0]
    impares = [numero for numero in range(1, n + 1) if numero % 2 != 0]

    print(f"Pares de 1 até {n}: {pares}")
    print(f"Ímpares de 1 até {n}: {impares}")


def somar_ate_n(n: int) -> None:
    soma = sum(range(1, n + 1))
    print(f"Soma de 1 até {n}: {soma}")


def main() -> None:
    print("=== Programa de Números Simples ===")
    n = ler_inteiro_positivo("Digite um número inteiro positivo: ")

    mostrar_numeros_ate_n(n)
    mostrar_pares_e_impares(n)
    somar_ate_n(n)


if __name__ == "__main__":
    main()
