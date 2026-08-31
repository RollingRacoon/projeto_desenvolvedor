lista_produtos = []

# Pode ser feito com for assim:
# for i in range(3):
#     produto = input("Insira um produto: ")
#     lista_produtos.append(produto)

prod1 = str(input("\nDigite o nome do primeiro produto: "))
prod2 = str(input("\nDigite o nome do segundo produto: "))
prod3 = str(input("\nDigite o nome do terceiro produto: "))
lista_produtos.append(prod1)
lista_produtos.append(prod2)
lista_produtos.append(prod3)

print("\n======== LISTA DE COMPRAS ========")
print("Produtos:", lista_produtos)
print("Quantidade de produtos:", len(lista_produtos))
print("Primeiro produto:", lista_produtos[0])
print("Últimos produto:", lista_produtos[len(lista_produtos)-1])