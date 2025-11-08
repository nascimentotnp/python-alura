def calculator_with_lambda_function(math_operations, number_a, number_b):
    # Define as operações usando funções lambda
    math_operations = {
        '+': lambda number_a, number_b: number_a + number_b,
        '-': lambda number_a, number_b: number_a - number_b,
        '*': lambda number_a, number_b: number_a * number_b,
        '/': lambda number_a, number_b: number_a / number_b if number_b != 0 else "Erro: divisão por zero"
    }
    # Atenção na divisão por zero, é sempre um problema
    # Verifica se o operador é válido e executa a operação
    if operator in math_operations:  #  “A chave operator existe dentro do dicionário math_operations?”
        # Se existir
        # math_operations[operator] chama uma das linhas do dicionário, Isso acessa a função lambda
        # guardada dentro do dicionário.
        # Por exemplo: digitando '+'

        result = math_operations[operator](number_1, number_2)

        # math_operations['+'] -> '+': lambda number_a, number_b: number_a + number_b,
        # math_operations = {
        #         '+': lambda number_a, number_b: number_a + number_b,
        #         '-': lambda number_a, number_b: number_a - number_b,
        #         '*': lambda number_a, number_b: number_a * number_b,
        #         '/': lambda number_a, number_b: number_a / number_b if number_b != 0 else "Erro: divisão por zero"
        #     }
        # essa linha é o mesmo que result = (lambda a, b: a + b)(10, 5)
        print(f"\nResultado: {result}")
    else:
        print("\nOperador inválido! Use apenas +, -, * ou /.")


number_1 = float(input("Digite o primeiro número: "))
operator = input("Escolha a operação (+, -, * ou /): ")
number_2 = float(input("Digite o segundo número: "))
calculator_with_lambda_function(operator, number_1, number_2)

"""
Usado no código o lambda, fiz um teste de trocar os nomes das funções em math_operations
math_operations = {
        'somar': lambda number_a, number_b: number_a + number_b,
        'subtrair': lambda number_a, number_b: number_a - number_b,
        'multiplicar': lambda number_a, number_b: number_a * number_b,
        'dividir': lambda number_a, number_b: number_a / number_b if number_b != 0 else "Erro: divisão por zero"
    }
    
    Digite o primeiro número: 250
    Escolha a operação (+, -, * ou /): subtrair
    Digite o segundo número: 2
    
    Resultado: 248.0
    
    renomeei e rodou, 
    ************Atenção************
    Lambda não é dificil.
    Ele é um conceito Pythonico, use-o com moderação e destreza
"""

"""
Em Python, uma função lambda é uma maneira rápida e simples de criar uma função —
sem precisar usar o def, dar nome pra ela, nem escrever várias linhas.

Ela é chamada de função anônima, porque não tem nome (a menos que você guarde ela em uma variável).

💬 Exemplo simples

Se você normalmente faria assim:

def somar(a, b):
    return a + b


Com lambda, dá pra escrever o mesmo em uma linha só:

somar = lambda a, b: a + b

Resumindo o def some, que é usado para definir que é uma função, ela passa a ser 
a chamada do que eu preciso def somar = somar, lambda significa que estou usando 
ela para definir o que vou fazer a seguir, a, b é o parametro da função somar quando
uso def e também o parametro após o lambda a palavra return é substituida pelo ":"
e o que se deve retornar vem após ":" que é o retorno da função

Desenhando:
_______________________________________
somar = lambda a, b: a + b 
def somar = lambda (a, b) return a + b
______________________________________
E você usa igualzinho:

print(somar(3, 5))


📤 Saída:

8
⚙️ Como funciona por dentro

A estrutura é:

lambda argumentos: expressão


lambda → palavra-chave que cria a função

argumentos → os valores que ela vai receber (como em def)

: → separa os parâmetros da lógica

expressão → o que ela vai calcular e retornar

💡 A expressão sempre retorna automaticamente o valor,
ou seja, não precisa escrever return.

🧠 Exemplo: um quadrado
quadrado = lambda x: x ** 2
print(quadrado(4))


📤 Saída:

16

🚀 Onde o lambda brilha de verdade

Você pode usar lambdas dentro de outras funções ou em dicionários,
quando precisa de algo rápido, sem definir uma função inteira.

Por exemplo:

operacoes = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b,
}


📍 Aqui, cada símbolo (+, -, *, /) aponta para uma função lambda diferente.

E você pode chamar assim:

print(operacoes['*'](3, 5))


📤 Saída:

15

💡 Por que usar lambda?
Vantagem	Explicação
✍️ Código mais curto	Tudo em uma linha
⚡ Rápido de escrever	Ideal para funções simples
💾 Pode ser usado “inline”	Dentro de listas, filtros, mapas etc.
🧠 Melhora legibilidade em casos pequenos	Quando a lógica é óbvia
"""
