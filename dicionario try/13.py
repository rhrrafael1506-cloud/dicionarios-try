try:
    print("Baixando arquivo...")
    raise FileNotFoundError("Arquivo não encontrado")  # simulando erro
except FileNotFoundError:
    print("Falha no download!")
else:
    print("Download concluído com sucesso!")
finally:
    print("Limpando recursos.")