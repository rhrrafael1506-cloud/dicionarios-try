notas = []
while True:
    entrada = input("Digite uma nota ou 'sair': ")
    if entrada.lower() == "sair":
        break
    try:
        notas.append(float(entrada))
    except ValueError:
        print("Valor inválido, digite um número.")

try:
    media = sum(notas) / len(notas)
    print("Média das notas:", media)
except ZeroDivisionError:
    print("Nenhuma nota foi digitada!")
