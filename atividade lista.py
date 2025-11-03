#1. Somando Números da Lista: Peça ao usuário para digitar 5 números inteiros.
#Armazene esses números em uma lista. Depois, some todos os valores e exiba o
#total

numeros = []
soma = 0
for n in range(5):
    numero = int(input(f'Digite {n+1} numero: '))
    numeros.append(numero)
    soma  += numero
print(f'A soma de todos os números cadastrados é: {soma}')