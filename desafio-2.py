#Mini entrevista de triagem

#Mensagem de boas-vindas.
print("Bem vindo(a)! Vamos fazer uma entrevista rapida.")

#Perguntas e armazenamento das respostas.
nome = input("Qual e o seu nome? ")
area = input("Qual area voce quer aprender? ")
objetivo = input("Qual e o seu objetivo de vida? ")
disponibilidade = input("Qual sua disponibilidade (manha/tarde/noite)? ")
nivel = input("Qual seu nivel (iniciante/intermediario/avancado)? ")
hobbies = input("Quais sao seus hobbies? ")

#Apresentacao do resumo da entrevista
print()
print("============================")
print("RESUMO DA ENTREVISTA")
print("----------------------------")

print("Nome: " + nome)
print("Area de interesse: " + area)
print("Objetivo de vida: " + objetivo)
print("Disponibilidade: " + disponibilidade)
print("Nivel: " + nivel)
print("Hobbies: " + hobbies)

print("===========================")
print("Obrigado(a), " + nome + "! Em breve entraremmos em contato.")
