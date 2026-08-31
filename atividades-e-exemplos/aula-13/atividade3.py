valor_compra = float(input("Insira o valor da compra: R$"))
desconto = valor_compra * 0.10
valor_com_desconto = valor_compra - desconto

if valor_compra <= 199:
    print("--------------------------------", "\n   x Desconto não aplicável x", "\n--------------------------------", f"\nSubtotal: R${valor_compra}" f"\nTotal: R${valor_compra}")
else:
    print("--------------------------------", "\n     = Desconto aplicável =", "\n--------------------------------", f"\nSubtotal: R${valor_compra}", f"\nDesconto: - R${desconto}", f"\nTotal: R${valor_com_desconto}")