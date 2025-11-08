def soma_recursiva(n):
    print(f"Entrando em soma_recursiva({n})")
    if n == 1:
        print("→ Caso base, retornando 1")
        return 1
    else:
        parcial = soma_recursiva(n - 1)
        total = n + parcial
        print(f"← Voltando de soma_recursiva({n - 1}) = {parcial}, somando {n} → total = {total}")
        return total


print(f"Resultado final: {soma_recursiva(6)}")


"""
“Se a função começa com n, por que o resultado parece começar por 1 + 2 e não por n + (n-1)?”

Vamos destrinchar isso com calma — o segredo está em como o Python empilha e depois “desempilha” as chamadas recursivas.

🧠 1️⃣ Primeira coisa importante: a função não soma “de cima pra baixo”

Quando você chama:

soma_recursiva(5)


A função ainda não sabe o valor de soma_recursiva(4) — ela precisa esperar o resultado dessa chamada antes de somar.

Então o Python vai criando uma cadeia de chamadas, uma dentro da outra:

soma_recursiva(5)
→ 5 + soma_recursiva(4)
→ 5 + (4 + soma_recursiva(3))
→ 5 + (4 + (3 + soma_recursiva(2)))
→ 5 + (4 + (3 + (2 + soma_recursiva(1))))
→ 5 + (4 + (3 + (2 + 1)))


🔹 A soma só é feita de verdade depois que o último soma_recursiva(1) retorna.
Ou seja, a ordem de execução vai “descendo” primeiro, e as somas acontecem na volta.

⚙️ 2️⃣ O Python executa recursão como uma pilha (stack)

Imagine a recursão como uma pilha de tarefas:

cada vez que a função se chama de novo, uma nova “tarefa” é empilhada;

o Python espera a última tarefa terminar pra voltar resolvendo as anteriores.

💡 Ou seja:

Primeiro ele vai até o fundo (1), depois volta resolvendo as somas: 1+2, depois +3, depois +4...

📦 3️⃣ Vamos visualizar o que o Python faz
Etapa	A função chamada	O que ela retorna
1️⃣	soma_recursiva(1)	1
2️⃣	soma_recursiva(2)	2 + 1 = 3
3️⃣	soma_recursiva(3)	3 + 3 = 6
4️⃣	soma_recursiva(4)	4 + 6 = 10
5️⃣	soma_recursiva(5)	5 + 10 = 15

💬 Repare:
As somas acontecem de baixo pra cima — ou seja, começam com 1 + 2, e não com 10 + 9.

📉 4️⃣ O que parece “inverter a ordem”

É porque a recursão trabalha “de trás pra frente”:

Chamadas indo:

soma_recursiva(5) chama soma_recursiva(4)

chama soma_recursiva(3)

chama soma_recursiva(2)

chama soma_recursiva(1)
(parou — caso base)

Chamadas voltando:

soma_recursiva(1) devolve 1

soma_recursiva(2) soma 2 + 1 = 3

soma_recursiva(3) soma 3 + 3 = 6

soma_recursiva(4) soma 4 + 6 = 10

soma_recursiva(5) soma 5 + 10 = 15

💡 Então, o resultado final é igual a 1 + 2 + 3 + 4 + 5,
mas a execução ocorre na ordem inversa (porque as chamadas “voltam” da base pro topo).

Analogia visual (pilha de escada)
↓ Descendo (chamadas recursivas)
soma(5)
 └ soma(4)
     └ soma(3)
         └ soma(2)
             └ soma(1)

↑ Subindo (resolvendo)
1 → 1+2 → 3+3 → 6+4 → 10+5 → 15
🔹 Quando “desce”, ele só empilha.
🔹 Quando “sobe”, ele realmente soma.


Em uma frase:

A recursão começa do topo (n),
mas o cálculo acontece de baixo pra cima (1 + 2 + ... + n)
porque o Python precisa voltar das chamadas internas antes de poder somar.
"""