idade = int(input("Qual sua idade? "))
autorizacao = input("Você possui autorização? (s/n): ")

if(autorizacao == "s" or autorizacao == "n"):
    if(idade >= 16 or autorizacao == "s"):
        print("Acesso permitido.")
    else:
        print("Acesso negado.")
else:
    print("Resposta inválida!")