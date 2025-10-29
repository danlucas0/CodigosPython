#2.	Usuário informa dois números e uma operação (+, -, *, /). O programa realiza o cálculo.

n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
operacao = str(input('Digite uma operação dessas +, -, *, /: '))

if operacao == '+':
    resultado = n1 + n2

elif operacao == '-':
    resultado = abs(n1 - n2)

elif operacao == '*':
    resultado = n1 * n2

elif operacao == '/':
    if n2 != 0:
        resultado = n1 / n2
    else:
        resultado = "Error: não é possivel dividir por zero."

else:
    resultado = "Operador inválido."

print("O resultado do número {} e do número {} com a operação {} é: {}. ".format(n1,n2,operacao,resultado))




