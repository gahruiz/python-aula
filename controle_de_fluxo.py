# Operadores de comparação
# == , => , =<, !=, <, >,

# print(10 == 10)
# print(10 != 10)
# print(10 > 11)
# print(10 < 11)
# print(10 <= 15)
# print(10 >= 15)
# print("Gabriel" == "Gabriel")
# print(10 == "Gabriel")

# Condicionais
# if else elif
# print(bool(1))

# if 10 != 10 :
#    print("Entrou no if.")

# elif 10 == 10 : 
#    print("entrou no elif!")
    
# else:
#    print("Entre no else.")

# Cinema e o filme é para 18 anos
# Se tiver 18 anos, pode entrar
# Se não tiver 18 anos, somente com acompanhante
# Não pode entrar.
idade = 17
acompanhante = False

if idade >= 18 :
    print("Liberado sem acompanhante")

elif idade <= 17 :
    print("Consegue chamar o acompanhante?")

else :
    print("Não pode entrar")
    