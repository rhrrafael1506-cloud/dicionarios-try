try:
    numero = int(input("Digite um número: "))
    print("Resultado:", 100 / numero)
except ZeroDivisionError:
    print("LOG: Tentativa de divisão por zero!")
else:
    print("Divisão bem-sucedida.")
finally:
    print("Processamento de dados encerrado.")