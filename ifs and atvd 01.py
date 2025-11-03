#1.	Peça a idade do usuário. Ele só pode entrar em um evento se tiver 18 anos ou mais e estiver com ingresso.

ingresso = input('Deseja comprar ingresso para o evento? s/n? ').strip().lower()
idade = int(input('Qual sua idade?: '))


if idade >= 18 and ingresso == 's':
    print('Você pode entrar no evento.')
else:
    print('Você não pode entrar no evento.')