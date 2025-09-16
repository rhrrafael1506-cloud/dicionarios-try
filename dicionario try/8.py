aluno = {"nome": "Leo", "idade": 17}
chave = input("Digite a chave que deseja buscar (nome/idade): ")
try:
    print("Valor encontrado:", aluno[chave])
except KeyError:
    print("Chave não encontrada!")