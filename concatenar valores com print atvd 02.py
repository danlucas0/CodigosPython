#2. O usuário informa o nome do lanche, a quantidade e o valor unitário. Exiba o resumo
#do pedido com cálculo total

nome_do_lanche = str(input('Qual lanche você quer?: '))
quantidade = float(input(f'Quantos(a),{nome_do_lanche} você quer?: '))
valor = float(input(f'Qual o valor? do(a): {nome_do_lanche}: '))
pagar = quantidade * valor

print(f'Seu pedido foi {quantidade} {nome_do_lanche}, o valor a pagar ficou de R$:{pagar} ')