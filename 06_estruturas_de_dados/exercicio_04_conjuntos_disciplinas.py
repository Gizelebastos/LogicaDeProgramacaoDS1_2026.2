"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:
alunos_banco = set ()
alunos_web = set ()

for i in range(3):
    nome_web = (input("Digite o nome de um aluno web: "))
    alunos_web.add(nome_web)

for i in range(3):
    nome_banco = (input("Digite o nome de um aluno banco; "))
    alunos_banco.add(nome_banco)


intersecao = alunos_banco & alunos_web
print(f"Alunos nas duas turmas ao mesmo tempo: {intersecao}")
diferença= alunos_web - alunos_banco
print(f"os alunos que estao na primeira turma e na outra não é: {diferença}")