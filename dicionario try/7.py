frutas = ["Maçã", "Banana", "Uva"]
try:
    indice = int(input("Digite o índice da fruta (0 a 2): "))
    print("Fruta escolhida:", frutas[indice])
except IndexError:
    print("Índice inválido! Essa posição não existe.")
except ValueError:
    print("Digite apenas números.")