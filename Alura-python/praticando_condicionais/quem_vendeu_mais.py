valor_1 = int(input('Digite a quantidade de Maças vendidas'))
valor_2 = int(input('Digite a quantidade de Bananas vendidas'))

if valor_1 == valor_2:
    print(f'As frutas tiveram a mesma quantidade de Vendas{valor_1, valor_2}')
elif valor_1 > valor_2:
    print(f'As fruta A Vendeu{valor_1}')
elif valor_2 > valor_1:
    print(f'As fruta B Vendeu{valor_2}')
else:
    print("Entre com um valor valido")

