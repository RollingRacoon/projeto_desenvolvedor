codigo = int(input("Digite o código: "))

match codigo:
    case 200:
        print("Sucesso!")
    case 300:
        print("Erro!")
    case _:
        print("Código não está dentro das especificações!")
print("\nPrograma encerrado.")