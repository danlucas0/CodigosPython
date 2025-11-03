#5.	A promoção só é válida se o cliente for maior de idade ou estiver acompanhado por um responsável. Teste os dois casos.

idade = int(input('Quantos anos você tem?: '))
responsavel = (input('Caso for menor de idade, tem acompanhante maior de idade? s/n?: ' )).lower().strip()

if idade >= 18 or responsavel == 's':
    print('A promoção é valida para você.' )
else:
    print('Não é valido para você.' )