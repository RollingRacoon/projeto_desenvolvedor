conta_bancária = input("Insira o número da conta: ")
saldo = 1279.20
saque = float(input("Insira a quantia desejada para saque: R$"))
saldo_atual = saldo - saque

if saque <= saldo:
    print("Saque Autorizado! Aguarde um momento...")
    print(f"Seu saldo atual é de: R$", saldo_atual)
else:
    print("Saldo Insuficiente!")
    print(f"Seu saldo atual é de: R$", saldo)