lista = ['Ana', 'Carlos', 'Pedro']
while True:
    incorrect_name = input('Digite o nome incorreto:')

    if incorrect_name in lista:
        index_name = lista.index(incorrect_name)
        correct_name = input('Digite o nome correto:')
        lista.remove(incorrect_name)
        lista.insert(index_name, correct_name)
    print(lista)
