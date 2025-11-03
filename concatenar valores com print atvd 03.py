#3. O usuário informa o destino, número de dias e o valor médio por dia. Exiba os dados
#e o valor total estimado da viagem.

destino = str(input('Qual o seu destino?: '))
dias = int(input('Quantos dias?: '))
numero = float(input('Qual valor médio por dia?: '))


print(f'Opa seu destino é {destino}, vai passar {dias} dias né viagante. O valor total estimado para essa viagem é R${numero*dias}.')
