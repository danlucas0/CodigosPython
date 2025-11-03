#2. Procurar um Nome na Lista: Usar listas e a estrutura de decisão if. Peça ao usuário
#para digitar 5 nomes. Em seguida, pergunte por um nome e diga se ele está ou não
#na lista.
nomes = []
for n in range(5):
    nome = str(input(f'Digite {n+1} nome: '))
    nomes.append(nome)
perguntar_nome = str(input(f'Me pergunte um nome: '))
if perguntar_nome in nomes:
    print('Este nome está na lista.')
else:
    print('Este nome não está na lista.')