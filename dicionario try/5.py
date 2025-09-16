try:
    preco = float(input("Digite o preço do produto: "))
    print(f"Preço registrado: R$ {preco:.2f}")
except ValueError:
    print("Preço inválido!")