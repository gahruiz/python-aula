nome = "Ana"
idade = 28
cidade = "Salvador"

pessoa = {
    "nome" : "Ana",
    "idade" : 28,
    "cidade" : "Salvador",
    "profissao" : "Desenvolvedora"
}

print(pessoa)
print(pessoa["nome"])

pessoa["cidade"] = "São Paulo"
print(pessoa["cidade"])

pessoa["profissao"] = "Operador de Data Center"
print(pessoa["profissao"])
