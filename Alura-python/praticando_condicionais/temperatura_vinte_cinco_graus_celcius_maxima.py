temperatura = float(input('Informe a Temperatuira em Celcius: '))
if temperatura <= 25:
    print(f'{temperatura}ºC é uma temperatura aceitavel')
elif temperatura > 25:
    print(f'Alerta! {temperatura}ºC é uma temperatura acima do limite permitido')