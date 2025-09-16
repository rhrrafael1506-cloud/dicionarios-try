usuario = input("Digite o nome de usuário: ")
try:
    senha = input("Digite a senha: ")
    int(senha)  # forçando erro artificial se senha for só texto
except ValueError:
    print("Login bem-sucedido!")
else:
    print("Login bem-sucedido!") 