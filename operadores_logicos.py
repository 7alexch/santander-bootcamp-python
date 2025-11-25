saldo = 1000
saque = 200
limite = 100
conta_especial = True

print(saldo >= saque and saque <= limite)

# >>> False

print(saldo >= saque or saque <= limite)

# >>> True
limite = 200

print(saldo >= saque and saque <= limite)

# >>> True

print(saldo >= saque and saque <= limite or conta_especial and saldo >= saque)

# >>> True