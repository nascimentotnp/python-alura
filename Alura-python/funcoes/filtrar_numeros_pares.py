#____________________________________________________________________________________________________
def just_even(number: int):
    if number % 2 == 0:
        return number


print("🧩 1️⃣ Versão com função que retorna número (e tratamento com None)")
for even_or_odd in range(100):  # -> comparando com list comprehension -> for item in iterável
    if just_even(even_or_odd) is not None:  # -> comparando com list comprehension -> if condição
        # is not None é necessário para o retorno do zero, Agora o if não avalia “verdadeiro/falso”
        # — ele verifica se não é None, então o 0 entra normalmente.
        print(even_or_odd, end=" ")  # -> comparando com list comprehension -> expressão even_or_odd

print('\n')
#____________________________________________________________________________________________________

print("🧩 2️⃣ Versão tradicional com for")


def just_even(number: int):
    return number % 2 == 0  # retorna True/False


for even_or_odd in range(100):  # → for item in iterável
    if just_even(even_or_odd):  # → if condição
        print(even_or_odd, end=" ")  # → expressão

# mais Pythonico
print('\n')
#____________________________________________________________________________________________________

print("🧩 3️⃣ Versão equivalente com list comprehension")


def just_even(number: int):
    return number % 2 == 0  # retorna True/False


# List comprehension [expressão for item in iterável if condição]
even = [even_or_odd for even_or_odd in range(100) if just_even(even_or_odd)]
print(*even, sep=" ")
#____________________________________________________________________________________________________
print('\n')
#____________________________________________________________________________________________________
print("""
      | Versão             | Estrutura                                      | Retorno da função | Filtro usado      | 0 aparece? |
| ------------------ | ---------------------------------------------- | ----------------- | ----------------- | ---------- |
| Com `None`         | `for + if just_even(even_or_odd) is not None]` | `n` ou `None`     | `is not None`     | ✅          |
| Tradicional        | `for` + `if`                                   | `bool`            | `if just_even(x)` | ✅          |
| List comprehension | `[x for x in ... if just_even(x)]`             | `bool`            | `if just_even(x)` | ✅          |

""")
