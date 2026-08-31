print("| ---- Cardápio ----  |\n| 1 - Pastel de Frango | R$12,90 |\n| 2 - Pastel de Queijo e Presunto | R$10,90 |\n| 3 - Pastel de Carne | R$11,90 |\n")
opcao = int(input("Insira a opção: "))

match opcao:
    case 1:
        print("\n| Pastel de Frango selecionado! |")
    case 2:
        print("\n| Pastel de Queijo e Presunto selecionado! |")
    case 3:
        print("\n| Pastel de Carne selecionado! |")

# A partir daqui eu fiz extra além do que o exemplo propunha

print("\n| --- Formas de Pagamento --- |\n| 1 - PIX |\n| 2 - Crédito |\n| 3 - Débito |")
forma_pagamento = int(input("\nEscolha a forma de pagamento: "))

match forma_pagamento:
    case 1:
        print("\n| Aguarde o QR code... |")
    case 2:
        print("\n| Crédito selecionado! | Insira ou aproxime o cartão. |")
    case 3:
        print("\n| Débito selecionado! | Insira ou aproxime o cartão. |")