def make_converter(src: str, dst: str):
    # normaliza rótulos
    aliases = {
        "c": "Celsius", "celsius": "Celsius",
        "f": "Fahrenheit", "fahrenheit": "Fahrenheit",
        "k": "Kelvin", "kelvin": "Kelvin",
    }
    src = aliases.get(src.strip().lower(), src)
    dst = aliases.get(dst.strip().lower(), dst)

    # passo 1: funções para ir até Kelvin
    to_kelvin = {
        "Celsius": lambda c: c + 273.15,
        "Fahrenheit": lambda f: (f - 32) / 1.8 + 273.15,
        "Kelvin": lambda k: k,
    }
    # passo 2: funções para sair de Kelvin
    from_kelvin = {
        "Celsius": lambda k: k - 273.15,
        "Fahrenheit": lambda k: (k - 273.15) * 1.8 + 32,
        "Kelvin": lambda k: k,
    }

    if src not in to_kelvin or dst not in from_kelvin:
        raise ValueError("Unidade inválida. Use Celsius, Fahrenheit ou Kelvin.")

    # A CLOSURE: ‘src’ e ‘dst’ ficam “lembrados” aqui dentro
    def convert(value: float) -> float:
        k = to_kelvin[src](value)
        return from_kelvin[dst](k)

    return convert


pair = input("Conversão (ex: Celsius -> Fahrenheit): ").strip()
src, dst = [p.strip() for p in pair.split("->")]
value = float(input("Valor da temperatura: "))

conv = make_converter(src, dst)
result = conv(value)
print(f"Resultado ({src} -> {dst}): {result:.2f}")
