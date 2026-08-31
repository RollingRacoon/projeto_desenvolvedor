velocidade_veiculo = float(input("Informe a sua velocidade atual: "))

if(velocidade_veiculo <= 60):
    print("Você está dentro da velocidade permitida!")
elif(velocidade_veiculo <= 80):
    print("Atenção! Você está ultrapassando o limite de velocidade!")
elif(velocidade_veiculo >= 81):
    print("Você está acima da velocidade permitida! Multa aplicada!")