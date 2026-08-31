nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura(m): "))
peso = float(input("Digite seu peso(kg): "))
imc = peso / (altura ** 2) # X * X é a mesma coisa que X ** Y. O duplo asterísco (**) serve pra multiplicar o número por um expoente. Então, por exemplo, 2 ao quadrado seria: 2 ** 2. Mesma coisa que 2 * 2.

print("\n|", nome, "|", idade, "anos |")
print("| Seu IMC é:", imc, "|")
print("\n| IMC            | Classificação      |")
if imc <= 18.5:
    print("| Menor que 18,5 | Abaixo do peso     |")
elif imc <= 24.9:
    print("| 18,5 a 24,9    | Peso ideal         |")
elif imc <= 29.9:
    print("| 25 a 29,9      | Sobrepeso          |")
elif imc >= 30:
    print("| 30 a 34,9      | Obesidade          |")