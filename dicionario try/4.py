try:
    nota = float(input("Digite uma nota de 0 a 10: "))
    if 0 <= nota <= 10:
        print("Nota válida:", nota)
    else:
        print("Nota fora do intervalo válido!")
except ValueError:
    print("Valor inválido!")