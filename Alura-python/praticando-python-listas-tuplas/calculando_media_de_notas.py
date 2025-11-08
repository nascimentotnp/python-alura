from typing import List

notas = [8.5, 7.0, 9.2, 6.8]


def calcula_media(notas):
    qtd = len(notas)
    soma = sum(notas)
    return soma / qtd


media = calcula_media(notas)
print(f"Média final da turma: {media:.2f}")