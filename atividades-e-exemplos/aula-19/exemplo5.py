nomes = []
for i in range(5):
    nome = input("\nDigite um nome: ")
    print(i+1, "-", nome)
    nomes.append(nome)
print(f"\n{nomes}")