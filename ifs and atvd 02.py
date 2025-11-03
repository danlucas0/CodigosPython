#2.	Verifique se a pessoa pode dirigir. Ela precisa ter 18 anos ou mais ou ter autorização especial.

idade = int(input('Qual sua idade? '))
autorizaçao = input('Tem autorização especial? s/n? ').lower().strip()

if idade >= 18 and autorizaçao == 's':
    print('Você está apto a dirigir.')
else:
    print('Você não pode dirigir.')