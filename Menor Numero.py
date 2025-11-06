# Este programa foi feito por Josué Pereira Sepedro Guimarães

print("--- Descobrir o Menor de Três Números ---")

try:
    print("Digite três números inteiros:")
    n1 = int(input("Primeiro número: "))
    n2 = int(input("Segundo número: "))
    n3 = int(input("Terceiro número: "))

    # A função min() do Python retorna o menor item de uma sequência
    menor = min(n1, n2, n3)

    print(f"\nO menor número entre {n1}, {n2} e {n3} é: {menor}")

except ValueError:
    print("Erro: Por favor, digite números inteiros válidos.")