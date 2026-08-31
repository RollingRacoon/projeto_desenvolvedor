aluno = input("Insira o nome do aluno: ")
n1 = float(input("Insira a 1ª nota: "))
n2 = float(input("Insira a 2ª nota: "))
n3 = float(input("Insira a 3ª nota: "))
media = (n1 + n2 + n3) / 3

print("-----", aluno, "-----")
print("Média:", media)
print("---------------------")
if(media >= 6):
    print("Status: Aprovado")
else:
    print("Status: Reprovado")