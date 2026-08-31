dia_da_semana = int(input("Digite um número de 1-7 para verificar o dia da semana: "))

match dia_da_semana:
    case 1:
        print("\n|| Domingo ||")
    case 2:
        print("\n|| Segunda_Feira ||")
    case 3:
        print("\n|| Terça_Feira ||")
    case 4:
        print("\n|| Quarta_Feira ||")
    case 5:
        print("\n|| Quinta_Feira ||")
    case 6:
        print("\n|| Sexta_Feira ||")
    case 7:
        print("\n|| Sábado ||")
    case _:
        print("\n|| Dia Inválido! ||")