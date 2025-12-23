nome = "Fellipe"
idade = 31
profissao = "Programador"
linguagem = "Python"


print(f"Ola, me chamo {nome} Eu tenho {idade} anos de idade, trabalho como {profissao} e estou estudando o curso de {linguagem}")

print("Ola, me chamo {} Eu tenho {} anos de idade, trabalho como {} e estou estudando o curso de {}".format(nome, idade, profissao, linguagem))

print("Ola, me chamo {2} Eu tenho {3} anos de idade, trabalho como {1} e estou estudando o curso de {0}".format(linguagem, profissao, nome, idade))

print("Ola, me chamo {nome} Eu tenho {idade} anos de idade, trabalho como {profissao} e estou estudando o curso de {linguagem}".format(nome=nome, idade=idade, profissao=profissao, linguagem=linguagem))

print("Ola, me chamo %s Eu tenho %d anos de idade, trabalho como %s e estou estudando o curso de %s" % (nome, idade, profissao, linguagem))

# Saida: Ola, me chamo Fellipe. Eu tenho 31 anos de idade, trabalho como Programador e estou estudando o curso de Python 