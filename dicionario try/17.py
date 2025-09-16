def buscar_info_aluno(dicionario_aluno, chave_info):
    try:
        return dicionario_aluno[chave_info]
    except KeyError:
        return f"Informação {chave_info} não encontrada."

aluno = {"nome": "Leo", "idade": 17}
print(buscar_info_aluno(aluno, "nome"))
print(buscar_info_aluno(aluno, "cidade"))