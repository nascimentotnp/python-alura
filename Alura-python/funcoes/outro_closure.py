def criar_saudacao(texto: str):
    def saudacao(nome: str):
        return f"{texto}, {nome}!"

    return saudacao


ola = criar_saudacao("Olá")
texto = ola('Thiago')
print(texto)
