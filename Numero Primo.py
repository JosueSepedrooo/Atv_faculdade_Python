# Este programa foi feito por Josué Pereira Sepedro Guimarães
def eh_primo(numero):
    """
    Retorna Verdadeiro se o número for primo, Falso caso contrário.
    """
    # Primos devem ser maiores que 1
    if numero < 2:
        return False

    # 2 é o único primo par
    if numero == 2:
        return True

    # Otimização: verifica se é par (exceto o 2)
    if numero % 2 == 0:
        return False

    # Otimização: Só precisamos verificar divisores até a raiz quadrada do número
    # Verificamos apenas os números ímpares (passo 2)
    limite = int(numero ** 0.5) + 1

    for i in range(3, limite, 2):
        if numero % i == 0:
            # Encontrou um divisor, não é primo
            return False

    # Se o loop terminar sem encontrar divisores, é primo
    return True


# --- Programa Principal (Testando de 1 a 100) ---
print("Testando números primos de 1 a 100:\n")

for num in range(1, 101):
    if eh_primo(num):
        print(f"{num} -> é primo")
    # else:
    #     print(f"{num} -> não é primo") # Descomente se quiser ver todos