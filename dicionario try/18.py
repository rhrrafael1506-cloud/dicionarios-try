def fazer_operacao(num1, num2, operacao):
    try:
        if operacao == "soma":
            return num1 + num2
        elif operacao == "divisao":
            return num1 / num2
        else:
            return "Operação inválida."
    except ZeroDivisionError:
        return "Erro: divisão por zero!"

print(fazer_operacao(10, 5, "soma"))
print(fazer_operacao(10, 0, "divisao"))
