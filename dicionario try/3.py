try:
    c = float(input("Digite a temperatura em Celsius: "))
    f = c * 9/5 + 32
    print(f"{c}°C = {f:.2f}°F")
except ValueError:
    print("Temperatura inválida!")