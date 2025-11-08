"""
Carlos trabalha em um cartório e precisa validar se um CPF informado pelo cliente tem o formato correto
 antes de prosseguir com o atendimento. O CPF deve conter exatamente 11 dígitos numéricos.
 Se a entrada contiver letras ou qualquer outro caractere que não seja um número, o programa deve
 exibir uma mensagem de erro.

Crie um programa que peça ao usuário um número de CPF e verifique se ele tem 11 dígitos e contém
apenas números.

Exemplo de entrada:

Digite seu CPF: 12345678901
Saída esperada:

CPF válido.
Se for inválido:

Digite seu CPF: 1234abc567
Erro: O CPF deve conter apenas números.
Se o CPF tiver um número de dígitos diferente de 11:

Digite seu CPF: 1234567
Erro: O CPF deve ter exatamente 11 dígitos.

"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class CPFValidator:
    raw: str

    def __post_init__(self):
        cleaned = self.raw.strip()
        if re.search(r"[A-Za-z]", cleaned):
            raise ValueError("❌ CPF não pode conter letras.")

        object.__setattr__(self, "raw", cleaned)

    @staticmethod
    def _digits_only(s: str) -> str:
        return re.sub(r"\D", "", s or "")

    def _normalized(self) -> str:
        return self._digits_only(self.raw)

    def validate(self) -> bool:
        cpf = self._normalized()
        if len(cpf) != 11 or cpf == cpf[0] * 11:
            return False
        for i in range(9, 11):
            soma = sum(int(cpf[num]) * ((i + 1) - num) for num in range(i))
            digito = (soma * 10 % 11) % 10
            if digito != int(cpf[i]):
                return False
        # esse validador de cpf, valida um CPF seguindo a regra oficial brasileira da Receita Federal.
        return True

    def format_cpf(self) -> str:
        cpf = self._normalized()
        if len(cpf) != 11:
            raise ValueError("CPF deve conter exatamente 11 dígitos para formatação.")
        return f"{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"


def formated_cpf(cpf: str):
    try:
        val = CPFValidator(cpf)  # letras são barradas aqui
        if val.validate():
            print("✅ CPF válido.")
            print("Formatado:", val.format_cpf())
        else:
            print("❌ CPF inválido.")
    except ValueError as e:
        print(e)


cpf = input("Digite o CPF: ")
formated_cpf(cpf)

"""
| Ponto                                | Vantagem                                      |
| ------------------------------------ | --------------------------------------------- |
| Validação no `__post_init__`         | Evita criar objetos inválidos desde o início  |
| Regex `[A-Za-z]`                     | Detecta letras em qualquer posição            |
| Mantém imutabilidade (`frozen=True`) | Segue boas práticas de dataclasses            |
| Reaproveita `_digits_only()`         | Mantém consistência para limpeza e formatação |

***************if len(cpf) != 11 or cpf == cpf[0] * 11:************************


🧩 1️⃣ Parte 1: len(cpf) != 11

Essa parte verifica o tamanho do CPF.

📖 O CPF sempre tem 11 dígitos numéricos, sem contar pontos e traços.

| Entrada          | `len(cpf)` | Resultado  |
| ---------------- | ---------- | ---------- |
| `"52998224725"`  | 11         | ✅ passa    |
| `"5299822472"`   | 10         | ❌ inválido |
| `"529982247259"` | 12         | ❌ inválido |
Se o CPF tiver menos ou mais que 11 números, ele já é automaticamente inválido, 
sem precisar calcular os dígitos verificadores.


Parte 2: cpf == cpf[0] * 11

Essa é uma verificação de repetição:

detecta se todos os dígitos são iguais.

📖 cpf[0] pega o primeiro caractere da string,
e cpf[0] * 11 repete esse mesmo caractere 11 vezes.

Exemplo:
cpf = "11111111111"
cpf[0]        # '1'
cpf[0] * 11   # '11111111111'
cpf == cpf[0] * 11  # True  → todos iguais → inválido
ou seja:
| CPF             | Comparação | Resultado            |
| --------------- | ---------- | -------------------- |
| `"11111111111"` | `'1' * 11` | ✅ inválido           |
| `"00000000000"` | `'0' * 11` | ✅ inválido           |
| `"22222222222"` | `'2' * 11` | ✅ inválido           |
| `"52998224725"` | `'5' * 11` | ❌ válido (diferente) |
Essa regra existe porque CPFs com todos os dígitos iguais são matematicamente inválidos, 
mesmo que passem pelo cálculo dos dígitos verificadores.

Traduzindo em português:

“Se o CPF não tiver 11 dígitos
ou todos os dígitos forem iguais,
então o CPF é inválido.”

| Verificação          | Objetivo                               | Exemplo que falha          |
| -------------------- | -------------------------------------- | -------------------------- |
| `len(cpf) != 11`     | Garante que tem 11 dígitos             | `"123456"`                 |
| `cpf == cpf[0] * 11` | Bloqueia CPFs com todos dígitos iguais | `"11111111111"`            |
| Juntas (`or`)        | Evitam CPFs obviamente inválidos       | qualquer um dos dois casos |

"""
