try:
    num = float(input("Digite o numerador: "))
    den = float(input("Digite o denominador: "))
    print("Resultado da divisão:", num / den)
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero!")
except ValueError:
    print("Entrada inválida! Digite apenas números.")