"""
João trabalha como garçom em um restaurante e precisa calcular a gorjeta que os clientes deixam
ao pagar a conta. O restaurante sugere uma gorjeta de 10%, mas alguns clientes podem escolher
dar mais ou menos. Para agilizar o processo, João quer um programa que receba o valor total
 da conta e a porcentagem de gorjeta desejada e exiba o valor final que o cliente deverá pagar.
Crie um programa que peça ao usuário o valor da conta e a porcentagem de gorjeta.
 O programa deve calcular e exibir o valor da gorjeta e o total a ser pago.

Exemplo de entrada: Digite o valor da conta: 120.00
                    Digite a porcentagem de gorjeta: 10

Saída esperada: valor da gorjeta: R$ 12.00
                Total a pagar: R$ 132.00
"""


def bill(value):
    def percent_value(percent):
        tip = value * percent / 100
        return value + tip

    return percent_value


bill_value = float(input('Digite o valor da conta1: '))
receive_bill_value = bill(bill_value)
tip_percent = float(input('Digite a porcentagem de gorjeta:'))
tip_value = receive_bill_value(tip_percent)

print(tip_value)
print('\n')

"""
Versão com cálculo de desconto e de gorjeta.
"""


def billed(value):
    def total(discount, tip):
        discount_value = value * (discount / 100)
        value_with_discount = value - discount_value
        tip_value = value_with_discount * (tip / 100)
        total_value = value_with_discount + tip_value

        print(f"\nResumo:")
        print(f"Valor base: R$ {value:.2f}")
        print(f"Desconto: -R$ {discount_value:.2f}")
        print(f"Gorjeta: +R$ {tip_value:.2f}")
        print(f"Total a pagar: R$ {total_value:.2f}")
        return total_value

    return total


bill_value = float(input('Digite o valor da conta2: '))
receive_bill_value = billed(bill_value)
tip_percent = float(input('Digite a porcentagem de gorjeta:'))
discount_percent = float(input('Digite a porcentagem de desconto:'))

tip_value = receive_bill_value(discount_percent, tip_percent)

print(tip_value)

"""
    Usando closure um dos estudos anteriores, 
    🧠 Entendendo o conceito de closure no seu exemplo

A função interna percent_value() captura o valor de value do escopo de bill().
Mesmo depois que bill() já terminou, o Python mantém value vivo dentro da função retornada.

🔹 Isso é o que chamamos de closure —
a função “fecha” sobre o ambiente onde foi criada e lembra valores do contexto externo.

| Vantagem           | Explicação                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------ |
| 🔁 Reuso           | Você pode criar várias funções que “sabem” o valor da conta e só precisam da porcentagem.  |
| 🧠 Clareza         | A lógica expressa o raciocínio natural: “fixei a conta, agora quero variações de gorjeta”. |
| 💡 Encapsulamento  | `value` fica protegido dentro da função — ninguém fora pode alterá-lo.                     |
| ⚙️ Extensibilidade | Você pode adicionar taxas, descontos ou impostos da mesma forma.                           |
Cada closure “lembra” seu próprio valor de conta — isso é estado local encapsulado, sem precisar de classes ou
 variáveis globais.
 
 | Termo                                | Significado no seu código                                                            |
| ------------------------------------ | ------------------------------------------------------------------------------------ |
| **Função externa (`bill`)**          | Define o contexto e o valor da conta                                                 |
| **Função interna (`percent_value`)** | Usa esse valor para calcular porcentagens                                            |
| **Closure**                          | O mecanismo que faz `percent_value` lembrar `value` mesmo depois que `bill` terminou |
| **Resultado**                        | Uma função configurada dinamicamente para um valor fixo                              |

 
"""

"""
Versão 3 — Avançada e Reutilizável (closures aninhadas)

Agora com duas closures, para modelar o problema mais declarativamente:
def bill(value):
    def with_discount(discount):
        discounted = value * (1 - discount / 100)

        def with_tip(tip):
            return discounted * (1 + tip / 100)

        return with_tip  # <-- closure dentro da closure

    return with_discount
Qual usar?

Versão 2 (uma closure com dois parâmetros) é a mais “Pythonica” para código real.
Motivos:

Legibilidade: assinatura clara total(discount, tip).

Ergonomia: chamada natural calc(10, 10).

Testabilidade: fácil de mockar e cobrir em testes.

Menos mágica: evita currying/encadeamento, mais comum em Python do que estilo funcional puro.

Versão 3 (closures aninhadas/currying) é ótima quando:

você quer configurar por etapas (ex.: with_discount = bill(100)(10) e aplicar várias gorjetas depois),

precisa compor funções (pipelines, decorators) ou criar APIs fluentes,

vai reutilizar um estágio fixo muitas vezes.

Regra prática

Produção/Equipe Python: prefira Versão 2.

Pipelines configuráveis/DSLs/demonstração de closures: use Versão 3.

Exemplo rápido (reuso que justifica V3)
with_discount = bill(200)(15)   # fixa valor e desconto
print(with_discount(10))        # aplica gorjeta 10%
print(with_discount(12))        # reaproveita desconto; muda só a gorjeta


Se a sua necessidade não exige esse reuso encadeado, vá de Versão 2.
"""
