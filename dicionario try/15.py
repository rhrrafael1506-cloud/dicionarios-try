entrada = input("Digite um número: ")
try:
    num_int = int(entrada)
    num_float = float(num_int)
except ValueError:
    print("Não foi possível converter para número.")
else:
    print("Número convertido:", num_float)