#1.	O sistema deve validar a senha digitada pelo usuário. A senha correta é "1234".

senha = int(input('Digite sua senha: '))
if senha == 1234:
    print('Senha Correta. ')
else:
    print('Senha Incorreta. ')