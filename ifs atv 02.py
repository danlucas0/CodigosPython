#2.	Faça um Programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever: F - Feminino, M - Masculino, Sexo Inválido.

sexo = str(input('Qual seu sexo? F ou M?: '))
if sexo.lower() == 'm':
    print('Você é do sexo masculino. ')
elif sexo.lower() == 'f':
    print('Você é do sexo feminino. ')
else:
    print('Sexo Invalido. ')
