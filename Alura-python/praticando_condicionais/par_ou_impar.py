numero_inteiro = int(input('Digite um número maior que zero e inteiro:'))

if numero_inteiro <= 0:
    print("Digite um numero valido")
elif numero_inteiro % 2 ==0:
    print(f'{numero_inteiro} é par')
elif numero_inteiro % 2 == 1:
    print(f'{numero_inteiro} é ímpar')
