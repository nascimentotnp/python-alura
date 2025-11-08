peso = float(input('Digite seu peso em (Kg): '))
altura = float(input('Digite a sua altura em (m): '))
imc = peso / (altura ** 2)
if imc < 18.5:
    print(f'Está abaixo do peso ({imc} < 18.5)')
elif 18.5 <= imc < 25:
    print(f'Peso normal (18.5 <= {imc} < 25)')
elif imc >= 25:
    print(f'Você está acima do peso ({imc} >= 25)')
