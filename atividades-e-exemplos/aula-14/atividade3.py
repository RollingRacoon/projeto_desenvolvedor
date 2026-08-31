valor_compra = float(input("Insira o valor da compra: R$"))
desconto1 = valor_compra * 0.10
desconto2 = valor_compra * 0.20
total_1 = valor_compra - desconto1
total_2 = valor_compra - desconto2

if valor_compra >= 1000:
    print("--------------------------------", "\n     = 20% OFF aplicado =", "\n--------------------------------", f"\nSubtotal: R${valor_compra}", f"\nDesconto: - R${desconto2}", f"\nTotal: R${total_2}")
elif valor_compra >= 500:
    print("--------------------------------", "\n     = 10% OFF aplicado =", "\n--------------------------------", f"\nSubtotal: R${valor_compra}", f"\nDesconto: - R${desconto1}", f"\nTotal: R${total_1}")
else:
    print("--------------------------------", "\n   x Desconto não aplicável x", "\n--------------------------------", f"\nSubtotal: R${valor_compra}" f"\nTotal: R${valor_compra}")