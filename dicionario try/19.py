usuario_correto = "admin"
senha_correta = "1234"
tentativas = 0

while tentativas < 3:
    try:
        u = input("Usuário: ")
        s = input("Senha: ")
        if u == usuario_correto and s == senha_correta:
            print("Login bem-sucedido!")
            break
        else:
            print("Usuário ou senha incorretos.")
    except Exception:
        print("Erro inesperado.")
    tentativas += 1
else:
    print("Login bloqueado.")
