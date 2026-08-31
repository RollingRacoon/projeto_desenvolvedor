nome_funcionario = input("Digite o nome do funcionário: ")
salario_base = float(input("Insira o valor do salário base: "))
valor_bonus = float(input("Insira o valor do bônus: "))
salario_final = salario_base + valor_bonus

print("=======================")
print("| Funcionário:", nome_funcionario, "|")
print("| Salário Final:", salario_final, "|")
print("=======================")

# ==========================================================================================================
# Ou, se for fazer com a bonificação por porcentagem:

# nome_funcionario = input("Digite o nome do Funcionário: ")
# salario_funcionario = float(input("Digite o valor do salário do funcionário: "))
# porcentagem_bonus = float(input("Digite o valor da porcentagem da bonificação(exemplo: 30 para 30%): "))
# bonus_funcionario = salario_funcionario * (porcentagem_bonus/100)

# salario_total = salario_funcionario + bonus_funcionario

# print("O salário total é de R$", salario_total)
# ==========================================================================================================