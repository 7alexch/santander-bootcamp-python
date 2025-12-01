nome = "Chris"
idade = 22
profissão = "Cientista de Dados"
linguagem = "Python"

dado = {"nome": "Chris", "idade": 22}
print("Nome: %s Idade: %d" % (nome, idade) )
print("Nome: {} Idade: {}".format(nome, idade))
print("Nome: {0} Idade: {1}".format(nome, idade))
print("Nome: {nome} Idade: {idade}".format(nome = nome, idade = idade))
print("Nome: {nome} Idade: {idade}".format(**dado))

print(f"Nome: {nome} idade: {idade}")