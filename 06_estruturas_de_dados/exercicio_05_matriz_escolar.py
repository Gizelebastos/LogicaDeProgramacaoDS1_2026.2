"""
EXERCÍCIO 05: Matriz Bidimensional Escolar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma matriz com 3 alunos [nome, nota1, nota2].
Percorra a matriz, calcule a média de cada um e exiba:
"Aluno: [Nome] | Média: [Média] | Situação: [Aprovado / Prova Final]"
(Critério: Média >= 6.0 aprovado).
"""

# TODO: Desenvolva o algoritmo abaixo:
nome = str (input("Digite o nome do aluno"))
nota1 = float (input("Digite a primeira nota"))
nota2 = float (input("Digite a segunda nota"))

matriz = [
    "nome", {nome},
    "nota 1", {nota1},
    "nota 2", {nota2} 
]

print("\nBoletim da Turma:")
for linha in matriz:
    nome = linha[0]
    n1 = linha[1]
    n2 = linha[2]
    media = (n1 + n2) / 2
    print(f"Aluno: {nome} | Média: {media:.1f}")

if media >= 7:
    print (f"Situação: Aprovado/prova final")
else:
    print (f"Reprovado")
