"""
EXERCÍCIO 03: Gerador de Alertas da Cagece
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Desenvolva um procedimento `emitir_alerta_fatura(nome_cliente, valor, data_vencimento)`
que imprima a mensagem:
"Prezado(a) [nome], sua fatura da Cagece no valor de R$ [valor] vence no dia [data]."
"""

# TODO: Desenvolva o procedimento abaixo:
def emetir_alerta_fatura(nome, valor, data_vencimento):
    print (f"Prezado(a) {nome}, sua fatura da Cagece no valor de R$ {valor} vence no dia {data_vencimento}")
    
nome = str (input("Digite o nome do cliente: "))
valor = float (input("Digite o valor da fatura: "))
data_vencimento = int (input("Digite a data de vencimento: "))

emetir_alerta_fatura (nome, valor, data_vencimento)
