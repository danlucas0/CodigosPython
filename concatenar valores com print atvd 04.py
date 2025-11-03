#4. Peça ao usuário: nome, idade e altura. Exiba os dados em formato organizado

nome = str(input('Qual seu nome?: '))
idade = int(input('Qual sua idade?: '.strip()))
altura = float(input('Qual sua altura?: '))

print(f'Olá {nome}, bem-vindo(a).Você tem {idade} anos e tem {altura} de altura.')