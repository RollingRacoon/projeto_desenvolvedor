aluno = int(input("Digite a quantidade de alunos na sala de aula: "))
total = 0

for i in range(aluno + 1):
    nota = float(input("Digite a nota dos alunos: "))
    total = nota / aluno
print("Média da nota da turma:", total/aluno)