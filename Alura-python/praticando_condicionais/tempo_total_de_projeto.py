atividade_a = int(input('Informe os dias da atividade A: '))
atividade_b = int(input('Informe os dias da atividade B: '))
atividade_c = int(input('Informe os dias da atividade C: '))

if atividade_a < 0 or atividade_b < 0 or atividade_c < 0:
    print(f'Os dias não pódem ser negativos. atividade A {atividade_a},'
          f' atividade B {atividade_b}, atividade C {atividade_c}')
else:
    print(atividade_c + atividade_b + atividade_a)