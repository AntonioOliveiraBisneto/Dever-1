aluno={
    "nome": "João",
    "idade": 18,
    "nota": 9.5
}
print(aluno["idade"])

aluno["cidade"] = "São Paulo"
print(aluno.keys())

for chave, valor in aluno.items():
    print(chave, valor)

#

estoque={
"maçã": 10,
"banana": 5
}
if "laranja" not in estoque:
    estoque["laranja"]=0
print(estoque)

#

agenda={
    "contato_1": {
        "nome": "Ana",
        "telefone": "1111-1111",
        "email": "ana@email.com"
    },
    "contato2": {
        "nome": "Carlos",
        "telefone": "2222-2222",
        "email": "carlos@email.com"
    }
}
print(agenda["contato_1"]["telefone"])