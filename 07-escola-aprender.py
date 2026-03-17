# 07-escola-aprender.py

nivel = int(input("Digite o nível do professor (1, 2 ou 3): "))
aulas_semana = int(input("Digite a quantidade de aulas por semana: "))

# definir valor da aula conforme o nível
if nivel == 1:
    valor_aula = 12
elif nivel == 2:
    valor_aula = 17
elif nivel == 3:
    valor_aula = 25
else:
    print("Nível inválido!")
    valor_aula = 0

# cálculo do salário mensal
salario = valor_aula * aulas_semana * 4

print("Salário final do professor: R$", salario)