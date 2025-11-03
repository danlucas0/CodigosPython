salario_fixo = 3500
nome = "Daniel"
cargo = "Programador"
valor_desconto = 0.05

desconto = salario_fixo * valor_desconto
salario_liquido_com_desconto = salario_fixo - desconto


print("Nome do funcionario:", nome)
print("Cargo na empresa:", cargo)
print("Salario:", salario_fixo)
print("5% de desconto sobre impostos e ausências.")
print("Valor descontado:", desconto)
print("Salário liquido com desconto:", salario_liquido_com_desconto)