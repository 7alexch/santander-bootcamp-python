nome = "cHris"

print(nome.upper())
print(nome.lower())
print(nome.title())

texto = "  Olá mundo!  "

print(texto)
print(texto.strip())
print(texto.lstrip())
print(texto.rstrip())

menu = "Python"

print(menu.center(10, "-"))
print("-".join(menu))

for letra in menu:
    print(letra, end="-")