saldo = 2000.0
saque = float(input("Informe o valor do saque: "))

if saldo >= saque:
    print("Saldo realizado com sucesso!")
else:
    print("Saldo insuficiente!")


# ou

opcao = int(input("Informe uma opção: [1] Sacar | [2] Extrato: "))
saldo = 2000.0
if opcao == 1:
    float(input("Digite o valor do saque: "))
    if opcao >= saldo:
        print("Saldo realizado com sucesso")
    else:
        ("Saldo insuficiente!")
if opcao == 2:
    print("Exibindo extrato...")
else:
    print("Opção inválida.")
    