#3.	Um aluno só é aprovado se tiver nota maior ou igual a 7 e frequência acima de 75%.

nota = int(input('Qual sua nota: '))
aulas_praticadas = int(input('Quantas aulas praticadas? '))
total_aulas = int(input('Quantas aulas no total foram dadas? '))
frenquencia = (aulas_praticadas / total_aulas ) * 100
if nota >= 7 and frenquencia >= 75:
    print('Você foi aprovado! ')
else:
    print('Você não foi aprovado.')
