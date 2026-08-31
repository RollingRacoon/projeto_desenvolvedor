mes = int(input("Digite um número de 1-12 para verificar o mês: "))

match mes:
    case 1:
        print("\n|| Janeiro ||")
    case 2:
        print("\n|| Fevereiro ||")
    case 3:
        print("\n|| Março ||")
    case 4:
        print("\n|| Abril ||")
    case 5:
        print("\n|| Maio ||")
    case 6:
        print("\n|| Junho ||")
    case 7:
        print("\n|| Julho ||")
    case 8:
        print("\n|| Agosto ||")
    case 9:
        print("\n|| Setembro ||")
    case 10:
        print("\n|| Outubro ||")
    case 11:
        print("\n|| Novembro ||")
    case 12:
        print("\n|| Dezembro ||")
    case _:
        print("\n|| Mês Inválido! ||")