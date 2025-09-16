def obter_numero_inteiro_seguro():
    while True:
        try:
            return int(input("Digite um número inteiro: "))
        except ValueError:
            print("Valor inválido, tente novamente.")

n = obter_numero_inteiro_seguro()
print("Você digitou:", n)