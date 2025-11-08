def calcula_idade(nascimento: int, atual: int):
    return atual - nascimento


ano_atual = int(input('Em que anos estamos? somente ano ex: 2025: '))
ano_nascimento = int(input('Qual ano você nasceu? ex:1986'))
idade = calcula_idade(ano_nascimento, ano_atual)
print(idade)
