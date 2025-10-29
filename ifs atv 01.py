#1.	Faça um Programa que peça dois números e imprima o maior deles
n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
if n1 > n2:
    print('{} é maior que {}.'.format(n1,n2))
elif n2 > n1:
    print('{} é maior que {}.'.format(n2,n1))
else:
    print('Os numeros são iguais. ')