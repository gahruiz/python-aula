#Mini Cadastro - EX04

#Solicite o nome do usuário.
nome = input("Digite seu nome: ")

#Solicite a idade e converta para inteiro.
idade = int(input("Digite sua idade: "))

#Solicite a altura e converta para decimal.
altura = float(input("Digite sua altura: "))

#Solicite a cidade do usuário.
cidade = input("Digite sua cidade: ")

#Pergunte se está trabalhando (1 para sim e 0 para não).
trabalhando = bool(int(input("Está trabalhando? 1 para sim, 0 para não: ")))

#Apresente o resumo do cadastro.
print("Nome: " + str(nome) + " " + str(type(nome)))
print("Idade: " + str(idade) + " " + str(type(idade)))
print("Altura: " + str(altura) + " " + str(type(altura)))
print("Cidade: " + str(cidade) + " " + str(type(cidade)))
print("Trabalhando: " + str(trabalhando) + " " + str(type(trabalhando)))
