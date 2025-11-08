def create_costumers():
    voluntarios = []

    while True:
        nome = input("Digite o nome do voluntário (ou 'sair' para encerrar): ")
        if nome.lower() == 'sair':
            break
        voluntarios.append(nome)

    print("\nVoluntários registrados:", voluntarios)


create_costumers()
