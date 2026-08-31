print("\n| --- Ações --- |\n-----------------\n| 1 - Cadastro  |\n| 2 - Consulta  |\n| 3 - Sair      |")
opcao = int(input("\nDigite a ação desejada: "))

match opcao:
    case 1:
        print("\n>> Cadastro <<")
    case 2:
        print("\n>> Consulta <<")
    case 3:
        print("\n>> Sair <<")
    case _:
        print("\n>> Sair <<")
print("\n| x Programa encerrado x |")