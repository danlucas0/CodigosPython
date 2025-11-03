nome = "Daniel"
profissao = "Atleta"
salario = 2000
horas_extras = 10
valor_hora_extra = 35.00

pagamento_extra = horas_extras * valor_hora_extra
salario_total = salario + pagamento_extra



print("Nome:", nome)
print("Profissão:", profissao)
print("Salário:", salario)
print(nome,"fez $", pagamento_extra, "extras esse mês")
print("O pagamento final de", nome, "é $", salario_total)

