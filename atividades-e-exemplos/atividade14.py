nome_produto = input("Insira o nome do produto: ")
preco_produto = float(input("Insira o preço do produto: "))
qtd_produto = int(input("Insira a quantidade de produto: "))
total = preco_produto * qtd_produto

print("-----------------------------------------")
print("Produto:", nome_produto, f"| Valor total da compra: R${total}")
print("-----------------------------------------")