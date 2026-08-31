nome_funcionário = input("Insira o nome do funcionário: ")
salario_base = float(input("Insira o Salário Base: "))
hora_extra = float(input("Insira o valor da hora extra: "))
desconto = float(input("Insira o valor de desconto: "))
salario_final = (salario_base + hora_extra) - desconto

print("--------------------------------------------------------------")
print("| Funcionário:", nome_funcionário, f"| Salário Final: R$", salario_final, "|")
print("--------------------------------------------------------------")