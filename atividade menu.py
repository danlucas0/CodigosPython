#Desenvolva um programa em Python que apresente o seguinte menu de opções para o
#usuário e permita a navegação entre as funcionalidades:
#=== MENU PRINCIPAL ===
#1. Cadastro
#2. Consultas
#3. Relatórios
#4. Configurações
#5. Sair
#Escolha uma opção:
#Atenção
#• O programa deve exibir o menu acima e aguardar a entrada do usuário (número de
#1 a 5).
#• Após a seleção, exiba uma mensagem indicando a opção escolhida (ex: "Você
#selecionou 'Cadastro'").
#• Se a opção for 5 (Sair), o programa deve encerrar com a mensagem "Sistema
#finalizado.".
#• Caso o usuário insira uma opção inválida, mostre "Opção inválida. Tente
#novamente." e retorne ao menu.
#• Use estruturas de controle como while, if-elif-else e tratamento de entrada para
#garantir funcionamento correto. (Pesquisar)

while True:
    print("=== MENU PRINCIPAL ===")
    print("1. Cadastro")
    print("2. Consultas")
    print("3. Relatórios")
    print("4. Configurações")
    print("5. Sair")
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print('Entrada Invalída. Tente Novamente.')
        continue


    if opcao == 1:
        print("Você selecionou 'Cadastro'.")
    elif opcao == 2:
        print("Você selecionou 'Consultas'.")
    elif opcao == 3:
        print("Você selecionou 'Relatórios'.")
    elif opcao == 4:
        print("Você selecionou 'Configurações'.")
    elif opcao == 5:
        print("Sistema finalizado.")
        break
    else:
        print("Opção inválida. Tente novamente.")
