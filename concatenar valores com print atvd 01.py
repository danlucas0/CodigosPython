#1. Peça ao usuário para digitar o nome do jogo, ano de lançamento e preço. Mostre
#os dados com print() usando f-strings.

jogo = str(input('Qual nome do jogo? '))
ano = int(input('Qual ano do lançamento do jogo? '))
preco = int(input('Qual preço do jogo? '))

print(f'Nome do jogo é: {jogo}')
print(f'Ano do lançamento do jogo é: {ano}')
print(f'O preço do jogo é: {preco}')
