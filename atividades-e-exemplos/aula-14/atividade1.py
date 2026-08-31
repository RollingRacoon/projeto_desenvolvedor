idade = int(input("Digite sua idade: "))
possui_ingresso = input("Possui ingresso? (y/n): ")

if(idade >= 12 and possui_ingresso == "y"):
    print("Entrada liberada.")
else:
    print("Entrada não liberada.")     