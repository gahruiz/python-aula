#Testes de funções matemáticas

# print(3 + 2 *7)
# print((3 + 2) *7)
# print(3 + 2 + 7 - 10 / 2 )

# Declare uma função chamada somar, que recebe dois número e retorna a sima deles:

def somar(numero1, numero2):
    soma = numero1 + numero2
    return soma

soma = somar(3 , 5)
print(soma)

def multiplicar(numero1, numero2):
    resultado = numero1 * numero2
    return resultado

resultado = multiplicar(8 , 2)
print(resultado)

def comprimentar(mensagem):
    return mensagem

resultado = comprimentar("Olá, mundo!")
print(resultado)

def dividir(numero1, numero2):
    divisao = numero1 / numero2
    return divisao

divisao = dividir(6 , 2)
print(divisao)

def reduzir(numero1, numero2):
    reducao = numero1 - numero2
    return reducao

reducao = reduzir(9 , 7)
print(reducao)
