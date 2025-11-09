"""
Mariana é professora de língua portuguesa e quer um programa que conte quantas vogais há em um texto digitado pelos alunos. Isso ajudará a analisar a estrutura das palavras utilizadas.

Crie um programa que peça um texto e exiba quantas vogais (a, e, i, o, u) ele contém.

Exemplo de entrada:

Digite um texto: A linguagem Python é muito versátil.
Saída esperada:

O texto contém 13 vogais.

"""


def read_just_vowel(phrase: str):
    vowels = "aeiou"
    return "".join([character for character in phrase.lower() if character in vowels])


def count_vowel(texts):
    number_of_vowels = read_just_vowel(texts)
    return len(number_of_vowels)


text = input('Digite aqui a frase para contar vogais: ')
quantity_of_vowel_in_a_phrase = count_vowel(text)
print(quantity_of_vowel_in_a_phrase)

"""
Com closure, mais pythonico
"""

import unicodedata as ud


def _base_char(ch: str) -> str:
    # NFD separa letra base + marcas (acentos). Pegamos a primeira não-Mn.
    for c in ud.normalize("NFD", ch):
        if ud.category(c) != "Mn":  # Mn = Mark, nonspacing (acentos)
            return c
    return ch  # fallback


def make_vowel_counter(include_y: bool = False):
    vowels = set("aeiou" + ("y" if include_y else ""))

    def count(text: str) -> int:
        total = 0
        for ch in text:
            base = _base_char(ch).lower()
            # conta só letras e cuja base é vogal
            if base.isalpha() and base in vowels:
                total += 1
        return total

    return count


count_vowels = make_vowel_counter()  # ou make_vowel_counter(include_y=True)

texto = input("Digite a frase: ")
print("Total de vogais:", count_vowels(texto))

