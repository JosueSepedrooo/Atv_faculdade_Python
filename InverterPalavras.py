# Este programa foi feito por Josué Pereira Sepedro Guimarães
def inverter_palavras_na_frase(frase):
    """
    Recebe uma frase e retorna uma nova frase
    com cada palavra invertida.
    """

    # 1. Quebra a frase em uma lista de palavras
    palavras = frase.split()

    palavras_invertidas = []

    # 2. Itera sobre a lista de palavras
    for palavra in palavras:
        # 3. Inverte cada palavra usando slicing [::-1]
        palavra_invertida = palavra[::-1]

        # 4. Adiciona a palavra invertida na nova lista
        palavras_invertidas.append(palavra_invertida)

    # 5. Junta a lista de palavras invertidas em uma nova frase
    nova_frase = " ".join(palavras_invertidas)

    return nova_frase


# --- Programa Principal ---
frase_original = input("Digite uma frase: ")

frase_processada = inverter_palavras_na_frase(frase_original)

print(f"\nFrase original: {frase_original}")
print(f"Frase invertida: {frase_processada}")

# Exemplo rápido:
# Entrada: "Ola mundo"
# Saída: "alO odnum"