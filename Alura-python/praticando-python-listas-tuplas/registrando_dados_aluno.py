qtd_alunos = int(input('Quantos alunos tem para cadastrar? '))
alunos = []

i = 1
while i <= qtd_alunos:
    nome = input('Nome do aluno: ')
    idade = int(input('Idade do aluno: '))
    nota = float(input('Nota do aluno: '))

    tupla = (nome, idade, nota)
    alunos.append(tupla)

    i += 1

print("\nLista de alunos cadastrados:")
print(alunos)
