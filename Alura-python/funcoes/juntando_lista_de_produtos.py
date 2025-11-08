def name_and_price_for_products(names: str, prices: str):
    names = [name_inserted.strip() for name_inserted in names.split(",")]

    # A linha acima pega a escrita separada por virgulas, remove as virgulas deixando somente
    # a palavra, depois pega o nome inserido na entrada, tira os possiveis espaços digitados
    # pelo usuario, para deixar somente a palavra

    prices = [float(price_inserted.strip()) for price_inserted in prices.split(",")]

    # A linha acima pega a escrita separada por virgulas, remove as virgulas deixando somente
    # a palavra, depois pega o preço inserido na entrada, tira os possiveis espaços digitados
    # pelo usuario, para deixar somente o numero
    # strip() remove espaços em branco (espaços, tabulações e quebras de linha)
    # split() dividir uma string em uma lista de substrings com base em um delimitador especificado.

    # Cria o dicionário com zip chave e valor associado chave => nome, valor=> price
    dictionary = {k: v for k, v in zip(names, prices)}

    # Cabeçalho
    print("\nProduto".ljust(20) + "| Preço")
    print("-" * 30)

    # Exibe cada produto em ordem alfabética com formatação
    for product, value in sorted(dictionary.items()):
        print(f"{product.ljust(20)}| R$ {value:>6.2f}")

    # Se quiser ordenar pelo preço em vez do nome:
    # for produto, valor in sorted(dicionario.items(), key=lambda x: x[1]):
    #     print(f"{produto.ljust(20)}| R$ {valor:>6.2f}")

    print("-" * 30)


# Entrada do usuário
name = input("Digite os produtos separados por vírgula: ")
price = input("Digite os preços separados por vírgula: ")

name_and_price_for_products(name, price)

print('\n')

print("""
| Linha                                   | O que faz                        | Por quê                        |
| --------------------------------------- | -------------------------------- | ------------------------------ |
| `[n.strip() for n in names.split(",")]` | remove espaços extras            | evita `" banana"` ou `" pera"` |
| `float(p.strip())`                      | converte string em número real   | permite formatação numérica    |
| `sorted(dicionario.items())`            | ordena alfabeticamente pelo nome | melhora a apresentação         |
| `f"{valor:.2f}"`                        | formata com 2 casas decimais     | saída padronizada tipo preço   |

""")
print('\n')


# Usando zip() diretamente no loop (forma simples e Pythonica)
def name_and_price_for_products(names: str, prices: str):
    produtos = [n.strip() for n in names.split(",")]
    precos = [float(p.strip()) for p in prices.split(",")]

    print("\nProduto".ljust(20) + "| Preço")
    print("-" * 30)

    # percorre as duas listas ao mesmo tempo
    for produto, preco in sorted(zip(produtos, precos)):
        print(f"{produto.ljust(20)}| R$ {preco:>6.2f}")

    print("-" * 30)


# Entrada do usuário
name = input("Digite os produtos separados por vírgula: ")
price = input("Digite os preços separados por vírgula: ")

name_and_price_for_products(name, price)


"""
Por que essa versão é boa?
| Critério                            | Explicação                                                                 |
| ----------------------------------- | -------------------------------------------------------------------------- |
| ✅ **Mais simples**                  | dispensa a criação de dicionário                                           |
| ✅ **Mais eficiente**                | `zip` cria um iterador (não carrega tudo em memória)                       |
| ✅ **Mais legível**                  | fácil de entender: “para cada produto e preço”                             |
| ✅ **Evita erro de chave duplicada** | `dict` descarta duplicatas, `zip` não                                      |
| 🔸 **Limitação**                    | você perde as vantagens de um dicionário (buscas por nome, ordenação etc.) |

Quando usar cada um

| Objetivo                                       | Melhor opção                  |
| ---------------------------------------------- | ----------------------------- |
| Apenas exibir os pares                         | `zip(produtos, precos)`       |
| Precisa armazenar para reuso, busca, ordenação | `dict(zip(produtos, precos))` |


"""