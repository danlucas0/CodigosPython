#4.	O aluno pode sair se não estiver chovendo e não tiver prova amanhã.

chovendo = str(input('Esta chovendo s/n?: ')).lower().strip()
prova = str(input('Tem prova amanhã? s/n?: ')).lower().strip()

if chovendo == 'n' and prova == 'n':
    print('Você pode sair.')
else:
    print('Você deve ficar em casa.')