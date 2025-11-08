import unicodedata


def remover_acentos(texto):
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )


def verificar_item():
    lista = ['Feijão', 'Arroz', 'Macarrão', 'Banana', 'Maçã', 'Café']
    lista_normalizada = [remover_acentos(item).upper() for item in lista]

    item = input('Digite o item que você quer verificar: ')
    item_normalizado = remover_acentos(item).upper()

    if item_normalizado in lista_normalizada:
        print(f'O item "{item.upper()}" tem na despensa.')
    else:
        print(f'O item "{item.upper()}" precisa ser comprado.')


verificar_item()