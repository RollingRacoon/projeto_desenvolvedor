nomes = ["Gimli","Légolas","Aragorn"]
pesquisa = "Légolas"
encontrado = False
for i in range(len(nomes)):
    if (nomes[i] == pesquisa):
        encontrado = True
        print("Encontrado:", pesquisa)