"""
EXERCÍCIO 02: Modularizando Relatório de Viagem
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie duas funções:
1. `calcular_custo_transporte(distancia_km, consumo_kml, preco_combustivel)`
2. `calcular_custo_alimentacao(qtd_pessoas, dias, diaria_alimentacao)`

No programa principal, leia os dados, execute as funções e mostre o custo total da viagem.
"""

# TODO: Desenvolva as funções e o programa principal abaixo:
def calcular_custo_transporte (distancia, consumo, combustivel):
    custo = (distancia/consumo)*combustivel
    return custo
def calcular_custo_alimentação (qtd_pessoas, dias, diaria_alimentação):
    alimentação = diaria_alimentação*dias*qtd_pessoas
    return alimentação
distancia  =  float (input("Digite a distancia de quilometro que foi percorrida na viagem: "))
consumo  = float (input("Digite o consumo de kml que foi percorrida na viagem: "))
combustivel  = float (input("Digite o preco gasto que foi percorrida na viagem: "))
qtd_pessoas = int (input("Digite a quantidade de pessoas presentes na viagem: "))
dias = int (input("Quantas dia durou a viagem? "))
diaria_alimentação = float (input("Digite o valor da diaria"))
custo_final= calcular_custo_transporte (distancia, consumo, combustivel)
custo_final2= calcular_custo_alimentação (qtd_pessoas, dias, diaria_alimentação)
custo_total= custo_final + custo_final2
print (f"O valor do transporte foi {custo_final}, o valor final do custo de alimentação foi de {custo_final2} e o valor final da viagem é de {custo_total}")

