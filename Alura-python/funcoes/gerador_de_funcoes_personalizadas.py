def criar_calculadora_desconto(porcentagem):
    # Função externa que define o desconto
    def aplicar_desconto(valor):
        desconto = valor * (porcentagem / 100)
        return valor - desconto

    return aplicar_desconto


# Entrada do usuário
desconto_usuario = float(input("Digite a porcentagem de desconto: "))
valor_compra = float(input("Digite o valor da compra: "))

# Cria a função de desconto personalizada
calculadora = criar_calculadora_desconto(desconto_usuario)

# Usa a closure para calcular o preço final
preco_final = calculadora(valor_compra)

print(f"\nPreço final com desconto: {preco_final:.2f}")

# def criar_calculadora_desconto(porcentagem):
#     return lambda valor: valor - (valor * porcentagem / 100)
#
#
# desconto15 = criar_calculadora_desconto(15)
# print(desconto15(200))  # 170.0

"""
Por que isso existe?

Porque no Python:

Funções são objetos → podem ser guardadas em variáveis, passadas como argumento, retornadas de outras funções;

O Python mantém um ambiente léxico (chamado enclosing scope) que armazena as variáveis locais da função externa;

Quando a função interna é retornada, ela leva junto uma referência para esse ambiente.

🔍 Tecnicamente, isso é o lexical closure — o ambiente “fechado” com as variáveis capturadas.

| Etapa                            | Ação                     | O que o Python faz                              |
| -------------------------------- | ------------------------ | ----------------------------------------------- |
| `criar_calculadora_desconto(10)` | Chama a função externa   | Cria uma função interna (`aplicar_desconto`)    |
|                                  |                          | Guarda que `porcentagem = 10`                   |
| `return aplicar_desconto`        | Retorna a função interna | Ela carrega consigo o valor `10`                |
| `desconto10(200)`                | Executa a função interna | Usa `porcentagem = 10` que ficou “fechada” nela |

| Caso de uso                                       | Exemplo                                 |
| ------------------------------------------------- | --------------------------------------- |
| 🔁 Quando você quer gerar funções personalizadas  | descontos, multiplicadores, validadores |
| 🔐 Quando quer esconder uma lógica interna        | deixar a API do código mais limpa       |
| 💾 Quando quer guardar um estado sem usar classes | contador, cache simples, etc.           |


E o SOLID, onde entra nisso?

Vamos revisar rapidamente o que cada letra do SOLID significa e ver se há conflito:

| Princípio                       | Descrição                                               | Closure viola?                                                                                        |
| ------------------------------- | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| **S** — *Single Responsibility* | Cada função deve ter uma única responsabilidade         | ❌ Não — closures podem reforçar isso, encapsulando comportamentos pequenos e bem definidos            |
| **O** — *Open/Closed*           | Aberto para extensão, fechado para modificação          | ❌ Não — closures podem ajudar a estender comportamento dinamicamente (ex: gerar funções configuradas) |
| **L** — *Liskov Substitution*   | Subtipos devem ser substituíveis pelos tipos-base       | ❌ Não — closures não afetam hierarquia de tipos                                                       |
| **I** — *Interface Segregation* | Interfaces pequenas e específicas são melhores          | ❌ Não — closures ajudam a manter funções enxutas                                                      |
| **D** — *Dependency Inversion*  | Módulos de alto nível não devem depender de baixo nível | ❌ Não — closures podem até ajudar a injetar comportamentos dinamicamente                              |

Quando closures são preferíveis

Closures são muito úteis em casos como:

🔹 Configuração de comportamento

Gerar funções customizadas a partir de parâmetros:

def aplicar_taxa(taxa):
    return lambda valor: valor + (valor * taxa)

taxa_servico = aplicar_taxa(0.1)
print(taxa_servico(100))  # 110.0


→ A closure guarda a taxa, sem precisar criar uma classe só pra isso.

🔹 Encapsulamento leve (sem classe)

Manter estado entre chamadas:

def contador():
    total = 0
    def incrementar():
        nonlocal total
        total += 1
        return total
    return incrementar


→ Equivalente a um objeto com um atributo interno, mas mais simples.

🔹 Decoradores

Quase todos os decoradores em Python são closures:

def log(func):
    def wrapper(*args, **kwargs):
        print(f"Executando {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log
def soma(a, b):
    return a + b


✅ wrapper é uma closure que “lembra” da função func.

⚠️ 4️⃣ Quando não usar closures

Evite closures quando:

a função interna fica muito complexa (com várias condições, loops, etc.);

você precisa armazenar muito estado → aí uma classe é mais apropriada;

você precisa serializar ou testar separadamente a função interna (porque closures dificultam o acesso direto a variáveis internas).

🔧 Regra prática:

Se você precisa explicar muito o que uma closure faz, talvez ela esteja fazendo demais.
Use uma classe pequena ou função nomeada.

"""


# Comparando com uma classe (conceito equivalente)
# Closure
def criar_calculadora_desconto(porcentagem):
    return lambda valor: valor - valor * porcentagem / 100


# Classe equivalente
class CalculadoraDesconto:
    def __init__(self, porcentagem):
        self.porcentagem = porcentagem

    def aplicar(self, valor):
        return valor - valor * self.porcentagem / 100


desconto15 = CalculadoraDesconto(15)  #primeiro eu crio o desconto, usando a clasee
desconto25 = CalculadoraDesconto(25)

print(desconto15.aplicar(300))  # 255.0 depois aplico o desconto chamando a função closure
print(desconto25.aplicar(300))
