"""
Pedro está desenvolvendo um sistema de cadastro e precisa gerar senhas seguras para os usuários.
Ele quer um programa que crie senhas aleatórias com letras maiúsculas, minúsculas, números e
caracteres especiais.

Crie um programa que gere uma senha aleatória de 12 caracteres, contendo pelo menos uma letra maiúscula,
 uma minúscula, um número e um caractere especial. Exiba a senha gerada.

Saída esperada:

Senha gerada: A1b@C3d$E5f&

"""

# import random
# import string
#
#
# def make_password_generator(length=12, use_symbols=True):
#     # conjuntos fixos lembrados pela closure
#     base_chars = string.ascii_letters + string.digits
#     if use_symbols:
#         base_chars += string.punctuation
#
#     def generate():
#         # garante pelo menos uma letra maiúscula, minúscula, número e símbolo (se permitido)
#         upper = random.choice(string.ascii_uppercase)
#         lower = random.choice(string.ascii_lowercase)
#         digit = random.choice(string.digits)
#         symbol = random.choice(string.punctuation) if use_symbols else ''
#
#         mandatory = upper + lower + digit + symbol
#         remaining = ''.join(random.choice(base_chars) for _ in range(length - len(mandatory)))
#
#         password_list = list(mandatory + remaining)
#         random.shuffle(password_list)
#         return ''.join(password_list)
#
#     return generate
#
#
# # cria uma função geradora já configurada
# secure_12 = make_password_generator(12, use_symbols=True)
# simple_8 = make_password_generator(8, use_symbols=False)
#
# # gera senhas conforme a configuração
# print("Senha complexa:", secure_12())
# print("Senha simples:", simple_8())
# print("Senha complexa 2:", secure_12())

"""
| Passo                                           | O que faz                                                              |
| ----------------------------------------------- | ---------------------------------------------------------------------- |
| `upper = random.choice(string.ascii_uppercase)` | Garante 1 letra maiúscula obrigatória.                                 |
| `lower = random.choice(string.ascii_lowercase)` | Garante 1 letra minúscula obrigatória.                                 |
| `digit = random.choice(string.digits)`          | Garante 1 número obrigatório.                                          |
| `special = random.choice(string.punctuation)`   | Garante 1 símbolo obrigatório.                                         |
| `remaining`                                     | Preenche o resto da senha com caracteres variados.                     |
| `random.shuffle()`                              | Embaralha a ordem final (para não começar sempre com as obrigatórias). |
"""

"""
Explicando o que é closure aq
| Parte                       | Função                                                                                      |
| --------------------------- | ------------------------------------------------------------------------------------------- |
| `make_password_generator()` | Função externa (fábrica de geradores).                                                      |
| `length`, `use_symbols`     | Variáveis **lembradas** pela closure.                                                       |
| `generate()`                | Função interna que usa essas variáveis mesmo depois que `make_password_generator` terminou. |
| `return generate`           | Retorna a função pronta, que lembra suas configurações.                                     |

"""

import string
import secrets
from dataclasses import dataclass


@dataclass
class PasswordGenerator:
    length: int = 12
    use_symbols: bool = True
    require_upper: bool = True
    require_lower: bool = True
    require_digit: bool = True
    require_symbol: bool = True
    symbols: str = string.punctuation  # personalize se quiser

    def __post_init__(self):
        if self.length < sum(
                [self.require_upper, self.require_lower, self.require_digit, self.require_symbol and self.use_symbols]):
            raise ValueError("length insuficiente para cumprir os requisitos mínimos.")
        if self.require_symbol and not self.use_symbols:
            raise ValueError("require_symbol=True mas use_symbols=False.")

        self._rng = secrets.SystemRandom()
        self._pool = string.ascii_letters + string.digits + (self.symbols if self.use_symbols else "")

    def _pick(self, choices: str) -> str:
        return self._rng.choice(choices)

    def generate(self) -> str:
        mandatory = []
        if self.require_upper:  mandatory.append(self._pick(string.ascii_uppercase))
        if self.require_lower:  mandatory.append(self._pick(string.ascii_lowercase))
        if self.require_digit:  mandatory.append(self._pick(string.digits))
        if self.require_symbol and self.use_symbols:
            mandatory.append(self._pick(self.symbols))

        remaining_len = self.length - len(mandatory)
        remaining = [self._pick(self._pool) for _ in range(remaining_len)]

        password = mandatory + remaining
        self._rng.shuffle(password)
        return "".join(password)

    # açucar: permitir chamar o objeto como função
    def __call__(self) -> str:
        return self.generate()

    # gerar várias de uma vez
    def batch(self, n: int) -> list[str]:
        return [self.generate() for _ in range(n)]


gen_secure = PasswordGenerator(length=12, use_symbols=True)
print("Senha:", gen_secure.generate())
print("Outra:", gen_secure())              # __call__
print("Lote:", gen_secure.batch(3))

# exemplo sem símbolos, mas com requisitos mínimos
gen_simple = PasswordGenerator(length=12, use_symbols=False, require_symbol=False)
print("Simples:", gen_simple.generate())

# personalizando símbolos (evitar confusos, p.ex. aspas/space)
safe_symbols = "!@#$%^&*()-_=+[]{}<>?"
gen_safe = PasswordGenerator(length=14, use_symbols=True, symbols=safe_symbols)
print("Safe:", gen_safe.generate())
