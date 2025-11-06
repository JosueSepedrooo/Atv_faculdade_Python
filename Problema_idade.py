# Este programa foi feito por Josué  Pereira Sepedro Guimarães
def calcular_idade_formatada(total_dias):
    """
    Converte uma idade expressa em dias para anos, meses e dias.
    Assume como padrão: 1 ano = 365 dias, 1 mês = 30 dias.
    """

    # Calcula os anos
    anos = total_dias // 365

    # Calcula os dias restantes após tirar os anos
    dias_restantes = total_dias % 365

    # Calcula os meses a partir dos dias restantes
    meses = total_dias // 30

    # Calcula os dias finais
    dias = total_dias % 30

    return anos, meses, dias


# --- Programa Principal ---
print("--- Calculadora de Idade (Anos, Meses, Dias) ---")

try:
    dias_input = int(input("Digite a idade expressa em dias: "))

    if dias_input < 0:
        print("Erro: Por favor, digite um valor positivo.")
    else:
        anos, meses, dias = calcular_idade_formatada(dias_input)

        print(f"\nResultado para {dias_input} dias:")
        print(f"{anos} ano(s)")
        print(f"{meses} mes(es)")
        print(f"{dias} dia(s)")

except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")