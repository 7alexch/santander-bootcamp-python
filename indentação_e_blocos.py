saldo = 500

def sacar(valor: float):
    global saldo

    if saldo >= valor: 
        print("Valor sacado!")
        print("Retire o dinheiro na boca de caixa.")
        saldo -= valor

    print("Obrigado por ser nosso cliente, tenha um bom dia!")



sacar(150)
print(f"Seu saldo é igual a: R${saldo}")



