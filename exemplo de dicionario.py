#Adicionei o dicionário

dic_precos = {'Celular':1500, 'Camera': 1000,
              'Fone de ouvido':800, 'Monitor': 2000
}
dic_precos['Celular'] = 3000
print(dic_precos)
dic_precos['Iphone'] = 4500
print(dic_precos)
dic_precos.pop('Iphone')
print(dic_precos)
print(len(dic_precos)) #len mostra tamanho 

