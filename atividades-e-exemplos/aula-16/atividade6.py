calcular_notas = True
media = 0
contador = 0

while calcular_notas:
    print("\n| 1 - Adicionar notas |\n| 2 - Sair            |")
    opcao = int(input("\nDigite uma opção entre 1 e 2: "))
    if opcao == 1:
        nota = float(input("\nDigite a nota do aluno: "))
        media += nota
        contador += 1
    elif opcao == 2:
        print("\nSaindo, até mais!")
        print(f"\n >| Média da turma: {media / contador} |<")
        calcular_notas = False
    else:
        print("\nDígito Inválido!\n>> Digite uma opção entre 1 e 2! <<\n")