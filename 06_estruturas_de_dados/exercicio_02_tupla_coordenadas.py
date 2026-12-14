"""
EXERCÍCIO 02: Tupla de Coordenadas e Imutabilidade
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma tupla com as cidades ("Tianguá", "São Benedito").
Tente alterar a posição 1 e use try-except para capturar o TypeError,
exibindo uma mensagem explicativa sobre imutabilidade.
"""

# TODO: Desenvolva o algoritmo abaixo:
cidades = ("Tiangua", "São Benedito")
nova = (input("Digite uma nova cidade: "))
try:
    cidades [1] = nova #type:ignore
except TypeError as erro:
    print (f"Não foi possivel digitar uma nova cidade, pois a tupla é imutavel! Erro; {erro}")
