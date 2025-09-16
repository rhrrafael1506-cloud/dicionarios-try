palavra = input("Digite uma palavra: ")
try:
    idx = int(input("Digite o índice do caractere: "))
    print("Caractere:", palavra[idx])
except IndexError:
    print("Posição fora da palavra!")
except ValueError:
    print("Digite apenas números.")