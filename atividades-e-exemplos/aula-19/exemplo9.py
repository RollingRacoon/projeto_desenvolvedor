nomes = ["Aragorn","Gimli","Légolas"]
pesquisa = "Légolas"
posicao = -1
for i in range(len(nomes)):
    if (nomes[i] == pesquisa):
        posicao = i
print(posicao)