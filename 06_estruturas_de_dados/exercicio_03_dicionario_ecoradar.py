"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
dicionario = {}
for i in range(3):
    matricula = (input("Digite o nome da matricula: "))
    cargo = (input("Digite o cargo da matricula: "))
    dicionario[matricula] = cargo
consulta = (input("Digite a matricula que deseja consultar: "))
if consulta in dicionario:
    print(dicionario[consulta])
else:
    print(f"Matricula não encontrada!")