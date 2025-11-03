#Imagine que você está desenvolvendo um sistema simples de consulta de preços para uma
#loja de eletrônicos. Os atendentes querem digitar o nome de um produto no sistema e saber
#o preço imediatamente, sem precisar consultar tabelas extensas ou planilhas.
#O dono da loja te entregou um dicionário com os produtos mais vendidos, e sua tarefa é
#implementar um sistema de busca inteligente, que funcione mesmo que o usuário digite o
#nome do produto em letras maiúsculas, minúsculas ou mistas.
#Nº Nome do Produto Preço (R$)
#1 Tablet Samsung 1800
#2 Mesa digitalizadora 1200
#3 Fone de Ouvido JBL 600
#4 Monitor LG 2000
#5 Notebook Acer 3500
#1 Modificação
#O dono da loja gostou do seu sistema de consulta de preços e agora quer adicionar uma
#funcionalidade: calcular o valor total da compra com base na quantidade informada pelo
#atendente.
#Modifique o sistema para que, após digitar o nome do produto, o usuário também informe a
#quantidade desejada. O programa deve mostrar o valor unitário e o valor total da compra.

#2 Modificação
#Alguns atendentes estão digitando nomes de produtos que não existem no sistema e ficam
#frustrados com o erro. Para facilitar, o dono quer que o sistema mostre todos os produtos
#disponíveis, antes da busca.
#Antes de pedir que o usuário digite um produto, exiba uma lista com todos os nomes
#disponíveis no dicionário (use dic_precos.keys()). Depois, continue normalmente com a
#busca.

# Dicionário com os produtos e preços
produtos = {'Tablet Samsung': 1800, 'Mesa digitalizadora': 1200,
            'Fone de Ouvido JBL': 600, 'Monitor LG': 2000,
            'Notebook Acer': 3500}
print('\nProdutos disponíveis:')
for produto in produtos.keys():
    print(f'- {produto}')

consultar = input('Qual produto deseja ver o preço?: ').strip().lower()


for produto, preco in produtos.items():
    if consultar == produto.lower():
        print(f'O valor do {produto} é R${preco:.2f}.')
        break
else:
    print('Produto não encontrado.')

quantidade = int(input(f'Quantos {produto} você vai querer?: '))
valor = preco * quantidade
print(f'A sua compra de {quantidade} {produto} ficou de R${valor}. ')
