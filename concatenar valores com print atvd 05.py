#5. O usuário digita o nome da música, artista e o ano. Mostre uma ficha técnica
#simples.

musica = str(input('Qual nome da música?: '))
artista = str(input('Qual artista canta essa música?: '))
ano = int(input('Qual o ano do lançamento?: '))

print('\nFicha Técnica:')
print(f'Nome da Música: {musica}')
print(f'Artista: {artista}')
print(f'Ano de Lançamento: {ano}')