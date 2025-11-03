#3. Notas e Média: Peça ao usuário para digitar as 4 notas de um aluno. Calcule a média
#e diga se o aluno foi aprovado (média ≥ 6) ou reprovado

notas = []
for n in range(4):
    numeros = int(input(f'Digite a {n+1} nota: '))
    notas.append(numeros)
media = sum(notas) / len(notas)
if media >= 6:
    print('Aprovado')
else:
    print('Reprovado')
