def criar_saudacao(texto: str):
    def saudacao(nome: str):
        return f"{texto}, {nome}!"

    return saudacao


def valida_hora(hora, nome):
    bom_dia = criar_saudacao("Bom dia")
    boa_tarde = criar_saudacao("Boa tarde")
    boa_noite = criar_saudacao("Boa noite")

    if 5 <= hora < 12:
        texto = bom_dia(nome)
        print(texto)
    elif 12 <= hora < 18:
        texto = boa_tarde(nome)
        print(texto)
    elif 18 >= hora < 5:
        texto = boa_noite(nome)
        print(texto)


hora = float(input('Que horas são? Somente a hora 00 às 23: '))
nome = input('Qual o seu nome?')
valida_hora(hora, nome)
