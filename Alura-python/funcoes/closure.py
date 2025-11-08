def multiplicador(n):
    def multiplica(x):
        return x * n

    return multiplica


triplo = multiplicador(3)
calculo = triplo(5)
print(calculo)
