resposta_passaporte = input('Você tem passaporte? (sim/não): ').strip().lower()
resposta_rg = input('Tem RG? (sim/não): ').strip().lower()

# Verifica se as respostas são válidas
respostas_validas = ['sim', 'não']

if resposta_passaporte not in respostas_validas or resposta_rg not in respostas_validas:
    print('Resposta inválida. Documentação incompleta.')
else:
    tem_passaporte = resposta_passaporte == 'sim'
    tem_rg = resposta_rg == 'sim'

    if tem_passaporte or tem_rg:
        print('Pode viajar dentro do país')
    else:
        print('Documentação incompleta')