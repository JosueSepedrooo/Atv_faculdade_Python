# Este programa foi feito por Josué Pereira Sepedro Guimarães

def verifica_triangulo(a, b, c):
    """
    Verifica se três lados formam um triângulo usando a desigualdade triangular.
    """
    # Para formar um triângulo, a soma de quaisquer dois lados
    # deve ser maior que o terceiro lado.
    return (a < b + c) and (b < a + c) and (c < a + b)


def calcular_area_triangulo(a, b, c):
    """
    Calcula a área de um triângulo usando a Fórmula de Heron.
    """
    # Calcula o semi-perímetro (s)
    s = (a + b + c) / 2

    # Calcula a área.
    # (s * (s - a) * (s - b) * (s - c)) ** 0.5 é o mesmo que a raiz quadrada
    try:
        area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
        return area
    except ValueError:
        # Isso pode acontecer em casos de arredondamento
        return 0.0


# --- Programa Principal ---
print("--- Verificador de Triângulo e Cálculo de Área ---")

try:
    print("Digite os três valores inteiros e positivos (a, b, c):")
    a = int(input("Valor de a: "))
    b = int(input("Valor de b: "))
    c = int(input("Valor de c: "))

    # Verifica se os valores são positivos
    if a <= 0 or b <= 0 or c <= 0:
        print("\nErro: Os valores devem ser inteiros e positivos.")

    # Verifica a condição de triângulo
    elif verifica_triangulo(a, b, c):
        area = calcular_area_triangulo(a, b, c)
        print(f"\nOs valores {a}, {b} e {c} formam um triângulo.")
        # Formata a área para 2 casas decimais
        print(f"A área deste triângulo é: {area:.2f}")

    else:
        print(f"\nOs valores lidos não formam um triângulo.")
        print(f"Valores: a={a}, b={b}, c={c}")

except ValueError:
    print("Erro: Por favor, digite números inteiros válidos.")