alunos = []
for i in range(3):
    nome = input("\nDigite o nome do aluno: ")
    print(i+1, "-", nome)
    alunos.append(nome)

print("\n====== ALUNOS ======")
for i in range(len(alunos)):
    print(i+1, "-", alunos[i])