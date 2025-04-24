import json
pessoas = [
    { 'nome': 'Lucas', 'idade': 25, 'cidade': 'São Paulo'},
    { 'nome': 'Ana', 'idade': 30, 'cidade': 'Rio de Janeiro'},
    { 'nome': 'João', 'idade': 22, 'cidade': 'Belo Horizonte'},
    { 'nome': 'Maria', 'idade': 28, 'cidade': 'Curitiba'},
    { 'nome': 'Pedro', 'idade': 35, 'cidade': 'Salvador'}
]
with open('pessoas.json', 'w') as arquivo:
    json.dump(pessoas, arquivo, indent=4)