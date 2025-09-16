def ler_nomes_do_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as f:
            return [linha.strip() for linha in f]
    except FileNotFoundError:
        print("Arquivo não encontrado!")
        return []

lista_nomes = ler_nomes_do_arquivo("nomes.txt")
print("Nomes lidos:", lista_nomes)