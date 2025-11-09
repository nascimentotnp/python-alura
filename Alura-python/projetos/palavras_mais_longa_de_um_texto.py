"""

Sofia é revisora de textos e precisa identificar palavras muito longas em um parágrafo.
Textos mais fáceis de ler costumam ter palavras curtas, então ela quer um programa que encontre
palavras que tenham mais de 10 letras e as exiba em destaque.

Crie um programa que receba um texto e exiba todas as palavras que possuem mais de 10 letras.
Caso nenhuma palavra longa seja encontrada, o programa deve avisar o usuário.

Exemplo de entrada:

Digite um texto: A programação estruturada facilitou o desenvolvimento de grandes sistemas computacionais
Saída esperada:

Palavras longas encontradas: programação, estruturada, desenvolvimento, computacionais
Se nenhum palavra longa for encontrada:

Nenhuma palavra longa foi encontrada no texto.
"""

import re

import re


def find_longest_words(texto):
    # Captura todas as palavras (sem pontuação)
    words = re.findall(r'\w+', texto.lower())

    # Filtra apenas as com mais de 10 letras
    long_word = [p for p in words if len(p) > 10]

    return long_word


# Entrada do usuário
text = input("Digite um texto: ")

result = find_longest_words(text)

if result:
    print(f"\nPalavras longas encontradas ({len(result)}): {', '.join(result)}")
else:
    print("\nNenhuma palavra longa foi encontrada no texto.")


def palavras_longas(texto, limite=10):
    return [p for p in re.findall(r'\w+', texto.lower()) if len(p) > limite]


txt = input("Digite um texto: ")
longas = palavras_longas(txt)
print(", ".join(longas) if longas else "Nenhuma palavra longa foi encontrada.")

import re


def make_word_filter(limit=10):
    """
    Cria uma função que encontra palavras com mais de 'limit' letras.
    """

    def find_long_words(text):
        words = re.findall(r'\w+', text.lower())
        return [p for p in words if len(p) > limit]

    return find_long_words


# cria uma função que só considera palavras com mais de 10 letras
filter_long_words = make_word_filter(10)

texto = input("Digite um texto: ")

palavras_longas = filter_long_words(texto)

if palavras_longas:
    print(f"\nPalavras longas encontradas ({len(palavras_longas)}): {', '.join(palavras_longas)}")
else:
    print("\nNenhuma palavra longa foi encontrada no texto.")


"""
| Parte                                      | O que faz                                                                                         |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| `def make_word_filter(limit=10):`          | Função externa que define o limite mínimo de letras.                                              |
| `def find_long_words(text):`               | Função interna que realmente filtra as palavras.                                                  |
| `find_long_words` **usa** `limit`          | Isso cria uma **closure** — `limit` fica “lembrado” mesmo após o término de `make_word_filter()`. |
| `return find_long_words`                   | Retorna a função configurada.                                                                     |
| `filter_long_words = make_word_filter(10)` | Agora `filter_long_words` é uma função que “sabe” que o limite é 10.                              |

"""