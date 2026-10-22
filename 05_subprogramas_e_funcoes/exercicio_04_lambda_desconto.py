"""
EXERCÍCIO 04: Função Lambda de Desconto Casas Paulino
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Escreva uma função anônima (lambda) que receba o valor de um produto
e retorne o valor com 15% de desconto à vista aplicado.
"""

# TODO: Desenvolva a expressão lambda e teste-a abaixo:
valor_produto = lambda valor: (valor - 0.15)
valor = float (input("Digite o valor do produto"))
desconto = valor * 0.15
valor_final = valor - desconto
print (f"O valor final do prosuto com desconto é {valor_final}")