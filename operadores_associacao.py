curso = "Curso de Python"
frutas = ["laranja", "uva", "maçã"]
saques = [1000, 150]

"Python" in curso
# >>> True

"maçã" not in frutas 
# >>> False

200 in saques
# >>> False

print("limão" in curso or 1000 in saques)
# >>> True, pois se algum dos dois for verdade será verdadeiro