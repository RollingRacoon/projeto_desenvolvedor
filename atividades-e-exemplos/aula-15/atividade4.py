print("|--- Menu de Ações ---|\n| 1 - Saldo           |\n| 2 - Saque           |\n| 3 - Depósito        |\n| 4 - PIX             |\n| 5 - Sair            |")
menu_caixa = int(input("\nDigite um número de 1-5 para selecionar a ação desejada: "))
saldo = float(input("Digite o saldo em conta: R$"))

match menu_caixa:
    case 1:
        print(f"\n| Saldo em conta: R${saldo} |")
    case 2:
        saque = float(input("\nDigite o valor de saque desejado: R$"))
        if saque > saldo:
            print("\n| Saldo Indisponível! |")
        else:
            saldo -= saque
            print("| Saque concluído! |")
            print(f"\n| Saldo em conta: R${saldo} |")
    case 3:
        deposito = float(input("Digite o valor a ser depositado: R$"))
        deposito += saldo
        print(f"\n| Saldo em conta: R${deposito} |")
    case 4:
        print("\n| 4 - PIX |")
    case 5:
        print("\n| 5 - Sair |")
    case _:
        print("\n| x Ação inválida ou não mapeada! x |")