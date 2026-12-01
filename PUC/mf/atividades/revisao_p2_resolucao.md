# Métodos Formais — Revisão para P2, passo a passo
## [01-12-26][mvfm]
[Enunciado](../provas/p2/revisao_p2.pdf) · [Gabarito oficial](./revisao_p2_gabarito.pdf) · [Guia da P2](../materiais/P2.md) · [Mapa de provas](../materiais/mapa-provas.md)
---
### Como usar
- O [gabarito oficial](./revisao_p2_gabarito.pdf) só traz as **respostas**. Aqui está o **caminho** até cada uma, passo a passo, no formato que a prova corrige.
- Cada questão abre com o quadro **📖 No guia**, que aponta a seção do [guia da P2](../materiais/P2.md) com a regra ou a receita usada. As referências "§x.y" são as seções do guia.
- A versão curta destas soluções está na [seção 6 do guia](../materiais/P2.md). Este documento é a versão longa : todas as regras nomeadas, todas as implicações provadas.
- Notação : a revisão escreve $⟦P⟧\ C\ ⟦Q⟧$ e os slides $(\!|P|\!)\ C\ (\!|Q|\!)$. É a mesma coisa (guia, "O formato da prova").
- Tudo conferido : os tableaux à mão, as invariantes por força bruta ($x = 1..50$, arrays aleatórios) e o modelo de Kripke percorrendo os caminhos.

| # | Tema | Seções do guia |
|---|---|---|
| 1 | Pré mais fraca de Hoare + implicações | §1, §1.1, §1.2, §1.4 |
| 2 | `sqr` : estado, pré/pós, invariante, variante, cauda | §2, §2.1, §2.3, §3.2 |
| 3 | `pertence` : especificar, algoritmo, invariante, variante | §2.4, §2.1, §3.2 |
| 4 | Kripke + LTL | §5.1, §5.2, §5.4 |
| 5 | Português → CTL | §5.3 |

As questões 4 e 5 têm, logo antes, uma seção **"Antes da Questão…"** com exemplos de cada operador (LTL e CTL) no próprio modelo da Q4.

---
## Questão 1 — Pré-condição mais fraca e implicações

> [!info] 📖 No guia
> - **§1 "Por que se trabalha de trás para frente"** : a pré mais fraca se calcula empurrando a pós **para cima**.
> - **§1.1 As regras** : Atribuição, Composição, Condicional1, PreForte.
> - **§1.2 Receita do tableau** : os 5 passos usados abaixo.
> - **§1.4 Exemplo executado — `if` sem `else`** : o mesmo formato da letra (b).

### (a) $⟦x > 2 \land y > 3⟧\ \ x := x + 1;\ y := y + x\ \ ⟦y > 6⟧$

**Passo 1 — pós embaixo de tudo** (§1.2, passo 1). O programa é uma **composição** de duas atribuições. Escrevemos $y > 6$ no fim e vamos subir.

**Passo 2 — subir pelo último comando, `y := y + x`** (regra da **Atribuição**, §1.1). A regra diz : na fórmula de baixo, troque **toda** ocorrência de $y$ por $y + x$.
$$Q = (y > 6) \quad\Longrightarrow\quad Q[y / y + x] = (y + x > 6)$$

**Passo 3 — subir por `x := x + 1`** (Atribuição de novo). Agora a fórmula de baixo é $y + x > 6$; troque **todo** $x$ por $x + 1$ :
$$(y + x > 6)[x / x + 1] = (y + (x + 1) > 6) = (y + x + 1 > 6)$$
É a **Composição** (§1.1) que costura os dois passos : a pré calculada para `y := y + x` virou a pós de `x := x + 1`.

> [!danger] Erro comum (§1.2)
> Processar `x := x + 1` primeiro, "executando" o programa. Ao subir, o **último** comando é o primeiro a ser tratado. Se fizesse ao contrário, chegaria em $y + x > 6$ com o $x$ errado.

**Passo 4 — o tableau completo**, com o nome da regra à direita de cada linha, como nos slides :
```
(| x > 2 ∧ y > 3 |)          PreForte
(| y + x + 1 > 6 |)          Atribuição
x := x + 1;
(| y + x > 6 |)              Atribuição
y := y + x;
(| y > 6 |)
```

**Passo 5 — a implicação que sobra** (§1.2, passo 3, regra **PreForte**). A pré dada não é, sintaticamente, a pré calculada. Sobra provar :
$$\boxed{x > 2 \land y > 3 \ \Rightarrow\ y + x + 1 > 6}$$

**Passo 6 — provar a implicação.** Suponha $x > 2$ e $y > 3$. Somando as duas desigualdades, $x + y > 5$. Somando 1, $x + y + 1 > 6$. ✔ (Vale até nos reais; em inteiros dá até folga, pois $x \ge 3$ e $y \ge 4$ dão $x + y + 1 \ge 8$.)

✅ **Gabarito :** pré mais fraca $y + x + 1 > 6$; provar $x > 2 \land y > 3 \Rightarrow y + x + 1 > 6$.

### (b) $⟦x < 7⟧\ \ \texttt{if}\ (x \ge 5)\ \texttt{then}\ x := 1\ \ ⟦x < 5⟧$

**Passo 1 — reconhecer a regra.** É um `if` **sem `else`** : regra **Condicional1** (§1.1, §1.4). A pré tem a forma
$$(B \to \varphi_1) \land (\lnot B \to Q)$$
onde $B$ é a condição, $\varphi_1$ é $Q$ empurrada pelo ramo `then`, e o segundo conjunto usa a **própria $Q$**, porque quando $B$ é falso nada é executado.

**Passo 2 — empurrar $Q$ pelo ramo `then`** (Atribuição). Em $x < 5$, troque $x$ por $1$ :
$$\varphi_1 = (x < 5)[x / 1] = (1 < 5)$$

**Passo 3 — montar a Condicional1**, com $B = (x \ge 5)$ :
$$(x \ge 5 \to 1 < 5) \land (\lnot(x \ge 5) \to x < 5)$$

**Passo 4 — o tableau** :
```
(| x < 7 |)                                       PreForte
(| (x ≥ 5 → 1 < 5) ∧ (¬(x ≥ 5) → x < 5) |)         Condicional1
if (x ≥ 5) {
    (| 1 < 5 |)          Atribuição
    x := 1;
    (| x < 5 |)
}
(| x < 5 |)
```

**Passo 5 — a implicação que sobra** (PreForte) :
$$\boxed{x < 7 \ \Rightarrow\ \big((x \ge 5 \to 1 < 5) \land (\lnot(x \ge 5) \to x < 5)\big)}$$

**Passo 6 — provar.** Os dois conjuntos valem **para qualquer $x$** :
- $x \ge 5 \to 1 < 5$ : o consequente $1 < 5$ é sempre verdadeiro, então a implicação é verdadeira.
- $\lnot(x \ge 5) \to x < 5$ : $\lnot(x \ge 5)$ **é** $x < 5$. Fica $x < 5 \to x < 5$, uma tautologia.

Logo a implicação vale. ✔

> [!tip] Observação que vale ponto
> A pré mais fraca aqui é equivalente a $\top$ : a tripla vale para **qualquer** $x$, e a hipótese $x < 7$ nem é usada. Repare : se $x \ge 5$, o programa põe $x = 1$; se $x < 5$, nada muda. Em ambos os casos acaba com $x < 5$. É o mesmo raciocínio do exemplo `if x<0 {x := -x}` da §1.4.

> [!danger] Erro comum (§1.2)
> Esquecer o $B \to$ na frente de cada ramo. Sozinho, $x < 5$ não é implicado por $x < 7$ (pense em $x = 6$). É a condição $\lnot(x \ge 5)$ que o torna verdadeiro.

✅ **Gabarito :** provar $(x < 7) \Rightarrow ((x \ge 5 \Rightarrow 1 < 5) \land (\lnot(x \ge 5) \Rightarrow x < 5))$.

---
## Questão 2 — O algoritmo `sqr`

```c
int sqr(int x) {
    int i = 1;
    int j = 1;
    while (i < x) {
        j = j + 2*i + 1;
        i = i + 1;
    }
    return j;
}
```

> [!info] 📖 No guia
> - **§2.3 Estado, sequências de computação e recursão na cauda** : itens (a) e (d).
> - **§2.4 Especificar** e **§1 "O que é uma tripla"** : item (b).
> - **§2.1 Receita para provar um `while`** e **§3.2 Receita de terminação** : item (c).

**A ideia do algoritmo antes de tudo.** $(i+1)^2 = i^2 + 2i + 1$. O laço vai de quadrado em quadrado somando o "ímpar seguinte" $2i + 1$ : $1 \to 4 \to 9 \to 16 \dots$ Guardar isso ajuda em todas as letras.

### (a) Estado e sequências de computação

**Passo 1 — o estado** (§2.3) é a tupla de **todas** as variáveis : $s \triangleq \langle x, i, j \rangle$. O $x$ entra mesmo sem mudar, porque a condição do laço depende dele.

**Passo 2 — a função de transição** (uma volta do laço). Atenção à ordem do corpo : `j` é atualizado **com o $i$ antigo**, e só depois `i` cresce :
$$\langle x, i, j \rangle \to \langle x,\ i + 1,\ j + 2i + 1 \rangle \quad \text{se } i < x$$

**Passo 3 — duas sequências.** O guia (§2.3) recomenda uma em que o laço **não roda** (caso de borda) e outra em que roda várias vezes.

| $x = 1$ (laço não roda) | | |
|---|---|---|
| $x$ | $i$ | $j$ |
| 1 | 1 | 1 |

$1 < 1$ é falso logo de cara : devolve $j = 1 = 1^2$.

| $x = 3$ | | | |
|---|---|---|---|
| $x$ | $i$ | $j$ | por quê |
| 3 | 1 | 1 | inicialização |
| 3 | 2 | 4 | $1 < 3$ : $j = 1 + 2 \cdot 1 + 1$ |
| 3 | 3 | 9 | $2 < 3$ : $j = 4 + 2 \cdot 2 + 1$ |

$3 < 3$ é falso : devolve $9 = 3^2$. Em linha : $\langle 3,1,1 \rangle \to \langle 3,2,4 \rangle \to \langle 3,3,9 \rangle$.

✅ **Gabarito :** as duas tabelas acima ($x = 1$ e $x = 3$).

### (b) Pré e pós

**Passo 1 — pré : o que a entrada precisa cumprir.** O enunciado diz "inteiro positivo maior ou igual a 1". Além disso, com $x \le 0$ o laço não roda e o algoritmo devolve 1, que **não** é $x^2$ para $x = 0$ ou $x = -3$. Então a restrição é necessária :
$$\text{Pré} : x \ge 1$$

**Passo 2 — pós : relacionar o resultado com a entrada.**
$$\text{Pós} : sqr(x) = x^2$$

Nada além disso : é o "mínimo completo" (§2.4, quadro "Qualidade da especificação").

✅ **Gabarito :** Pré $x \ge 1$; Pós $sqr(x) = x^2$.

### (c) Invariante e variante

**Passo 1 — achar a invariante pela tabela de estados** (§2.1, passo 1). Na tabela de $x = 3$, a relação entre colunas que **não muda** é $j = i^2$ ($1 = 1^2$, $4 = 2^2$, $9 = 3^2$). É a pós "pela metade" : troque $x$ pelo contador $i$ (guia, §2 "A ideia").

**Passo 2 — fortalecer com o limite** (§2.1, passo 5, e o quadro "Por que o passo 5 quase sempre aparece"). Na saída, a condição falsa dá só $\lnot(i < x)$, isto é, $i \ge x$. Para concluir $i = x$ é preciso $i \le x$ **dentro** da invariante. E $1 \le i$ garante que $i$ começa e fica no lugar certo :
$$Inv : 1 \le i \le x \land j = i^2$$

**Passo 3 — provar as três obrigações** (§2.1) :

*Inicialização* (pré ⇒ $Inv$ depois de `i = 1; j = 1`). Com $i = 1$, $j = 1$ : $1 \le 1 \le x$ vale porque a pré dá $x \ge 1$; e $1 = 1^2$. ✔ (Aqui a pré é usada : sem $x \ge 1$, a invariante falharia na entrada.)

*Preservação* ($Inv \land i < x$ ⇒ $Inv$ depois do corpo). Empurrando $Inv$ para cima pelo corpo, com a Atribuição (§1.1) :
```
(| 1 ≤ i ≤ x ∧ j = i² ∧ i < x |)                  PreForte
(| 1 ≤ i+1 ≤ x ∧ j + 2i + 1 = (i+1)² |)           Atribuição
j := j + 2*i + 1;
(| 1 ≤ i+1 ≤ x ∧ j = (i+1)² |)                    Atribuição
i := i + 1;
(| 1 ≤ i ≤ x ∧ j = i² |)
```
Provar a PreForte de dentro do laço :
- $1 \le i + 1$ : vem de $1 \le i$.
- $i + 1 \le x$ : vem de $i < x$ em inteiros.
- $j + 2i + 1 = (i+1)^2$ : como $j = i^2$, fica $i^2 + 2i + 1 = (i+1)^2$, que é o produto notável. ✔

*Saída* ($Inv \land \lnot(i < x)$ ⇒ pós, regra **PosFraco**). De $i \le x$ e $i \ge x$ vem $i = x$; então $j = i^2 = x^2$, e o algoritmo devolve $j$. ✔

**Passo 4 — a variante** (§3.2, e a tabela de padrões : "`i < n` com `i++` → $n - i$") :
$$V = x - i$$
- *Está em $\mathbb{N}$* : pela invariante, $i \le x$, logo $x - i \ge 0$. (É a invariante que garante o $\ge 0$ — §3.2, "Erro comum".)
- *Decresce estritamente* : cada volta faz $i := i + 1$ e $x$ não muda, então $V$ cai exatamente 1.

Com invariante + variante, temos **correção total** (§3) : o programa termina e devolve $x^2$.

✅ **Gabarito :** Variante $x - i$; Invariante $1 \le i \le x \land j = i^2$.

### (d) Versão recursiva na cauda

**Receita** (§2.3, "Receita da versão recursiva na cauda") :
1. Os **argumentos** são o **estado** do laço : $\langle x, i, j \rangle$.
2. **Caso base** : a condição do laço é falsa ($i = x$, dado que $i \le x$) → devolva o resultado $j$.
3. **Caso recursivo** : a condição vale ($i < x$) → chame com o **próximo estado**, a transição do item (a).
4. A função de fora chama a da cauda com os **valores de antes do laço** : $i = 1$, $j = 1$.

$$tail\_sqr : \mathbb{N} \times \mathbb{N} \times \mathbb{N} \to \mathbb{N}$$
$$tail\_sqr(x, i, j) = \begin{cases} j & \text{se } i = x \\ tail\_sqr(x,\ i + 1,\ j + 2i + 1) & \text{se } i < x \end{cases}$$
$$sqr : \mathbb{N} \to \mathbb{N}, \qquad sqr(x) = tail\_sqr(x, 1, 1)$$

**Conferência com $x = 3$** — a recursão percorre **a mesma sequência de estados** do item (a) :
$$sqr(3) = tail\_sqr(3,1,1) = tail\_sqr(3,2,4) = tail\_sqr(3,3,9) = 9$$

**Como explicar o uso** (a questão pede) : $sqr$ só "dá a partida" com os valores iniciais do laço. Cada chamada de $tail\_sqr$ é uma volta do laço, e a chamada recursiva é a **última** coisa que a função faz (por isso "na cauda" : não sobra conta pendente na volta, como o laço). Ela termina pela mesma variante $x - i$ (§2.3, quadro "Variante da versão na cauda").

> [!danger] Erro comum (§2.3)
> - Esquecer a função de fora, $sqr(x) = tail\_sqr(x, 1, 1)$.
> - Escrever $tail\_sqr(x, i+1, j + 2(i+1) + 1)$, usando o $i$ **já atualizado**. O próximo estado se calcula inteiro a partir do **atual**, como na transição.

✅ **Gabarito :** as equações acima.

---
## Questão 3 — `pertence` : especificar, programar, provar

> [!info] 📖 No guia
> - **§2.4 Especificar e escrever o algoritmo iterativo** : a receita de 5 passos usada aqui.
> - **§2.4, quadro "Padrão 'o que já olhei'"** : a invariante das buscas.
> - **§3.2 Receita de terminação** : a variante $|a| - i$.

O enunciado chama o número de $n$; o gabarito usa $x$. Abaixo, $x$.

### (a) Pré e pós em lógica de predicados

**Passo 1 — assinatura** (§2.4, passo 1), já dada : $pertence : \mathbb{N} \times Array(\mathbb{N}) \to \{true, false\}$.

**Passo 2 — pré** (passo 2). Qualquer número e qualquer array servem, inclusive o vazio. Os tipos já estão na assinatura. Sem restrição :
$$\text{Pré} : \top$$

**Passo 3 — pós** (passo 3). "Está presente" = existe uma posição **válida** do array com o valor $x$. O quantificador precisa de **limites**, senão $a[i]$ fala de posições que não existem :
$$\text{Pós} : pertence(x, a) \leftrightarrow \exists i \in \mathbb{Z}.\ (0 \le i < |a| \land a[i] = x)$$

Por que $\leftrightarrow$ e não $\to$ : com $\to$, a função poderia devolver sempre `false` e cumprir a pós. O $\leftrightarrow$ amarra os **dois** sentidos : `true` só se está, e `false` só se não está.

✅ **Gabarito :** Pré $\top$; Pós $pertence(x, a) \leftrightarrow \exists i \in \mathbb{Z}\,(0 \le i < |a| \land a[i] = x)$.

### (b) Algoritmo iterativo

**Passo 4 da receita** : um laço com contador de 0 até $|a|$ — busca linear.
```
pertence(x, a) {
    i = 0
    enquanto (i < |a|) {
        se (a[i] == x) retorne true
        i = i + 1
    }
    retorne false
}
```

**Conferência no papel** com $a = [4, 7, 2]$ :
- $x = 7$ : $i = 0$, $a[0] = 4 \ne 7$; $i = 1$, $a[1] = 7$ → `true`.
- $x = 5$ : $i = 0, 1, 2$, nenhum é 5; $i = 3 = |a|$, sai do laço → `false`.
- $a = []$ : $0 < 0$ é falso, devolve `false` direto. ✔ (pós : não existe $i$ com $0 \le i < 0$).

### (c) Invariante e variante

**Passo 1 — invariante = a pós restrita ao trecho já percorrido** (§2.4, passo 5). Em buscas, o que vale a cada volta é "**o que já olhei não é $x$**" (quadro "Padrão 'o que já olhei'"). Mais o limite do contador (§2.1, passo 5) :
$$Inv : 0 \le i \le |a| \land \forall j \in \mathbb{Z}.\ (0 \le j < i \to a[j] \ne x)$$

**Passo 2 — provar as obrigações :**
- *Inicialização* ($i = 0$) : $0 \le 0 \le |a|$ vale; e $\forall j.\ (0 \le j < 0 \to \dots)$ é **vacuamente** verdadeiro (não há $j$ com $0 \le j < 0$). ✔
- *Preservação* : suponha $Inv$ e $i < |a|$. Há dois casos no corpo :
  - $a[i] = x$ : o programa **sai** com `true`. A pós pede um $i$ válido com $a[i] = x$ : é o próprio $i$, que satisfaz $0 \le i < |a|$. ✔
  - $a[i] \ne x$ : depois de `i = i + 1`, precisamos de $\forall j.\ (0 \le j < i + 1 \to a[j] \ne x)$. Os $j < i$ já vinham da invariante; o novo $j = i$ é justamente o caso $a[i] \ne x$. E $i + 1 \le |a|$ vem de $i < |a|$. ✔
- *Saída pelo fim do laço* : $Inv \land \lnot(i < |a|)$ dá $i = |a|$, logo $\forall j.\ (0 \le j < |a| \to a[j] \ne x)$ : nenhuma posição tem $x$, então $\lnot\exists$, e `false` cumpre a pós. ✔ É a invariante que justifica o `retorne false` (§2.4).

**Passo 3 — variante** (§3.2) :
$$V = |a| - i$$
$\ge 0$ pela invariante ($i \le |a|$) e cai 1 por volta (`i = i + 1`, $|a|$ fixo). O `retorne true` só encurta a execução.

✅ **Gabarito :** Variante $|a| - i$; Invariante $0 \le i \le |a| \land \forall j \in \mathbb{Z}\,(0 \le j < i \to a[j] \ne x)$.

---
## Antes da Questão 4 — Exemplos de LTL no mesmo modelo

> [!info] 📖 No guia
> - **§5.1 Modelo de Kripke** e **§5.2 LTL**. Aqui os operadores aparecem um por um, no modelo da Q4, antes de resolver a questão.

**Proposições.** Num modelo $M = \langle S, I, T, P, L \rangle$, $P$ é o conjunto de **proposições atômicas** e $L : S \to 2^P$ diz quais delas valem em cada estado. Quando a questão já dá o modelo, $P$ é exatamente o que aparece nos rótulos. Não se inventa outra. Na Q4, $P = \{a, b\}$.
- O que **não** está no rótulo é **falso** ali : em $s_1 = \{a\}$ vale $a$ e vale $\lnot b$.
- As fórmulas, ao contrário, são infinitas : montam-se com as proposições de $P$, os conectivos ($\lnot, \land, \lor, \to$) e os operadores temporais ($X, F, G, U$). Na prova, avalie só as que o enunciado pede.

**Os dois caminhos** (um por estado inicial, porque cada estado tem um único sucessor) :

| posição | 0 | 1 | 2 | 3 | 4 | … |
|---|---|---|---|---|---|---|
| de $s_3$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | $s_2\ \{a\}$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | ciclo |
| de $s_4$ | $s_4\ \{b\}$ | $s_2\ \{a\}$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | $s_2\ \{a\}$ | ciclo |

### $X$ — "no próximo estado" (olha a posição 1)
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $X\,b$ | F | F | as posições 1 são $s_1$ e $s_2$, nenhum com $b$ |
| $X\,\lnot b$ | V | V | o mesmo, ao contrário |
| $X\,X\,b$ | F | **V** | posição 2 : $s_2\ \{a\}$ contra $s_3\ \{a,b\}$ |

### $F$ — "em algum momento" (basta uma posição)
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $F\,b$ | V | V | $b$ já vale na posição 0 |
| $F(a \land b)$ | V | V | $s_3$ aparece nos dois caminhos (posições 0 e 2) |
| $F\,\lnot a$ | **F** | V | o ciclo inteiro tem $a$; só $s_4$ não tem |

### $G$ — "sempre" (todas as posições)
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $G\,a$ | V | **F** | $s_4$, na posição 0, não tem $a$ |
| $G(a \lor b)$ | V | V | todo estado tem $a$ ou $b$ |
| $G(b \to X\,a)$ | V | V | depois de todo estado com $b$ ($s_3$, $s_4$) vem um com $a$ |

### $U$ — "$\varphi$ até $\psi$" ($\psi$ acontece, e $\varphi$ vale em todas as posições antes)
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $a\,U\,b$ | V | V | $b$ já vale na posição 0 : verdadeira na hora |
| $a\,U\,\lnot a$ | **F** | V | de $s_3$ o $\lnot a$ nunca chega; de $s_4$ já vale na posição 0 |
| $a\,U\,(a \land b)$ | V | **F** | $s_3$ já é $\{a,b\}$; $s_4$ não tem nem $a$ nem $a \land b$ |
| $X(a\,U\,b)$ | V | V | $s_3$ : $s_1\{a\}, s_2\{a\}$, depois $s_3$ com $b$. $s_4$ : $s_2\{a\}$, depois $s_3$ com $b$ |

### Combinações clássicas
| Fórmula | Leitura | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|---|
| $G\,F\,b$ | $b$ infinitas vezes | V | V | $s_3$ está no ciclo |
| $F\,G\,a$ | a partir de algum ponto, $a$ sempre | V | V | $s_4$ fica para trás e o ciclo só tem estados com $a$ |
| $F\,G\,b$ | a partir de algum ponto, $b$ sempre | F | F | $s_1$ e $s_2$ estão no ciclo sem $b$ |

> [!note] Linhas em negrito
> São as que separam os dois caminhos, quase sempre por causa de $s_4$, o único estado sem $a$. Como em LTL $M \models \varphi$ exige **todos** os caminhos a partir dos iniciais, essas fórmulas são **falsas no modelo**.

---
## Questão 4 — Modelo de Kripke e LTL

> [!info] 📖 No guia
> - **§5.1 Modelo de Kripke** : $M = \langle S, I, T, P, L \rangle$, caminhos infinitos.
> - **§5.2 LTL** : $X$, $G$, $F$, $U$, e o aviso "se $\psi$ já vale, $\varphi\,U\,\psi$ é verdadeira na hora".
> - **§5.4 Receita para decidir uma fórmula** : procure um caminho que viole; se não há, é verdadeira.

**Passo 1 — ler o modelo** (§5.1 e §5.4, passo 1) :

| Estado | Rótulo $L$ | Sucessor | Inicial? |
|---|---|---|---|
| $s_1$ | $\{a\}$ | $s_2$ | não |
| $s_2$ | $\{a\}$ | $s_3$ | não |
| $s_3$ | $\{a, b\}$ | $s_1$ | **sim** |
| $s_4$ | $\{b\}$ | $s_2$ | **sim** |

Cada estado tem **um único** sucessor : o modelo é **determinístico**, então há **um só caminho** a partir de cada inicial. Não há laços em um estado só; há um ciclo $s_1 \to s_2 \to s_3 \to s_1$, e $s_4$ só aparece uma vez, no começo.

**Passo 2 — escrever os caminhos** com os rótulos embaixo :

| posição | 0 | 1 | 2 | 3 | 4 | … |
|---|---|---|---|---|---|---|
| a partir de $s_3$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | $s_2\ \{a\}$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | ciclo |
| a partir de $s_4$ | $s_4\ \{b\}$ | $s_2\ \{a\}$ | $s_3\ \{a,b\}$ | $s_1\ \{a\}$ | $s_2\ \{a\}$ | ciclo |

Observação que decide quase tudo : **todo estado do ciclo tem $a$**. Só $s_4$ não tem.

**Passo 3 — decidir cada fórmula** (§5.4, passo 2 : tentar refutar).

**(a) $X\,a$** — "$a$ no **próximo** estado" (posição 1).
- De $s_3$ : posição 1 é $s_1$, que tem $a$. **V**.
- De $s_4$ : posição 1 é $s_2$, que tem $a$. **V**.

**(b) $G\,b$** — "$b$ em **todas** as posições". Para refutar, basta um estado alcançável sem $b$ (§5.4, tabela).
- De $s_3$ : posição 1 é $s_1 = \{a\}$, sem $b$. **F**.
- De $s_4$ : posição 1 é $s_2 = \{a\}$, sem $b$. **F**.

**(c) $G\,F\,a$** — "$a$ **infinitas vezes**" (§5.2). Para refutar, seria preciso um ciclo alcançável **sem** $a$. O único ciclo é $s_1 s_2 s_3$, e os três têm $a$.
- De $s_3$ e de $s_4$ : **V**.

**(d) $G(b\ U\ a)$** — em **toda** posição, "$b$ até $a$". Avalie $b\,U\,a$ posição por posição :
- Em $s_1$, $s_2$, $s_3$ : $a$ já vale **na hora**, então $b\,U\,a$ é verdadeira de imediato, qualquer que seja $b$ (§5.2, "Cuidado com o $U$").
- Em $s_4$ (só na posição 0 do segundo caminho) : $a$ não vale, mas $b$ vale em $s_4$ e $a$ vale logo em seguida, em $s_2$. O padrão "$b, b, \dots, a$" se cumpre : $b\,U\,a$ verdadeira.
- Como vale em toda posição dos dois caminhos : **V** e **V**.

**(e) $F(a\ U\ b)$** — "em **algum** momento, $a$ até $b$". Basta achar **uma** posição onde $a\,U\,b$ vale.
- De $s_3$ : na posição 0, $b$ já vale ($s_3 = \{a,b\}$), então $a\,U\,b$ é verdadeira na hora. **V**.
- De $s_4$ : na posição 0, $b$ já vale ($s_4 = \{b\}$). **V**.

| Fórmula | De $s_3$ | De $s_4$ | Argumento-chave |
|---|---|---|---|
| $X\,a$ | V | V | o sucessor ($s_1$ / $s_2$) tem $a$ |
| $G\,b$ | F | F | contraexemplo : $s_1$ / $s_2$ sem $b$ |
| $GF\,a$ | V | V | o ciclo só tem estados com $a$ |
| $G(b\,U\,a)$ | V | V | $a$ vale no ciclo; em $s_4$, $b$ segura até $s_2$ |
| $F(a\,U\,b)$ | V | V | $b$ já vale no estado inicial |

✅ **Gabarito :** o oficial lista os caminhos $S3, S1, S2, S3, \dots$ e $S4, S2, S3, S1, S2, S3, \dots$ e os mesmos valores para os dois : V, F, V, V, V.

> [!danger] Erro comum (§5.4)
> - Ler LTL "em algum caminho". Em LTL, $M, s \models f$ quer dizer **todos** os caminhos. Aqui não faz diferença (há um caminho só), mas num modelo com ramificação faz.
> - Achar que $G(b\,U\,a)$ exige $b$ sempre. Não : $\varphi\,U\,\psi$ não fala de $\varphi$ quando $\psi$ já vale.

---
## Antes da Questão 5 — Exemplos de CTL no modelo da Q4

> [!info] 📖 No guia
> - **§5.3 CTL**. Os mesmos operadores, agora com quantificador de caminho : **E** ("existe um caminho") e **A** ("todos os caminhos").

> [!warning] No modelo da Q4, E e A coincidem
> Cada estado tem um único sucessor ($s_1 \to s_2$, $s_2 \to s_3$, $s_3 \to s_1$, $s_4 \to s_2$) : de cada estado sai **um só** caminho, e "existe um" é o mesmo que "todos". Por isso as tabelas alternam E e A. A diferença aparece no modelo modificado, no fim desta seção.

### $EX$ / $AX$ — "no próximo estado"
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $AX\,a$ | V | V | os sucessores ($s_1$, $s_2$) têm $a$ |
| $EX\,b$ | F | F | nenhum sucessor tem $b$ |
| $EX\,EX\,b$ | F | **V** | dois passos : $s_2\ \{a\}$ contra $s_3\ \{a,b\}$ |

### $EF$ / $AF$ — "em algum momento"
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $EF\,b$ | V | V | $b$ já vale no próprio estado |
| $AF(a \land b)$ | V | V | os dois caminhos passam por $s_3$ |
| $EF\,\lnot a$ | **F** | V | de $s_3$ só se alcança o ciclo, onde todo estado tem $a$ |

### $EG$ / $AG$ — "sempre"
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $AG\,a$ | V | **F** | $s_4$ não tem $a$ |
| $EG\,a$ | V | **F** | mesmo motivo (só há um caminho) |
| $AG(a \lor b)$ | V | V | todo estado alcançável tem $a$ ou $b$ |
| $AG(b \to AX\,a)$ | V | V | depois de todo estado com $b$ vem um com $a$ |

### $E[\varphi\,U\,\psi]$ / $A[\varphi\,U\,\psi]$ — "$\varphi$ até $\psi$"
| Fórmula | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|
| $E[a\,U\,b]$ | V | V | $b$ já vale no estado inicial |
| $A[a\,U\,\lnot a]$ | **F** | V | de $s_3$ o $\lnot a$ nunca chega; $s_4$ já é $\lnot a$ |
| $A[a\,U\,(a \land b)]$ | V | **F** | $s_4$ não tem nem $a$ nem $a \land b$ |
| $AX\,A[a\,U\,b]$ | V | V | depois do primeiro passo, estados com $a$ até $s_3$, que tem $b$ |

### Combinações clássicas
| Fórmula | Leitura | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|---|
| $AG\,AF\,b$ | $b$ infinitas vezes | V | V | de todo estado alcançável se volta a $s_3$ |
| $AG\,EF\,b$ | de qualquer ponto **dá** para chegar a $b$ | V | V | $s_3$ é alcançável de todo estado |
| $AF\,AG\,a$ | a partir de algum ponto, sempre $a$ | V | V | ao entrar no ciclo, $a$ vale para sempre |
| $AG\,EF\,\lnot a$ | sempre dá para voltar a $\lnot a$ | F | F | depois de sair de $s_4$ não há volta |

### Onde E e A se separam
Acrescente a transição $s_3 \to s_4$. Agora $s_3$ tem dois sucessores, $s_1$ e $s_4$ :

| Fórmula | $s_3$ | Por quê |
|---|---|---|
| $EX\,\lnot a$ | V | o sucessor $s_4$ é $\lnot a$ |
| $AX\,\lnot a$ | **F** | o sucessor $s_1$ tem $a$ |
| $EG\,a$ | V | o caminho $s_3 s_1 s_2 s_3 \dots$ nunca sai do ciclo |
| $AG\,a$ | **F** | existe um caminho que passa por $s_4$ |
| $EF\,\lnot a$ | V | dá para ir até $s_4$ |
| $AF\,\lnot a$ | **F** | o caminho que fica no ciclo nunca encontra $\lnot a$ |

Para conferir : em **E**, procure **um** caminho que satisfaça; em **A**, procure **um** caminho que viole. Se não houver, é verdadeira.

### Ligação com a Q5 : os padrões dela aplicados a este modelo
A Q5 usa os mesmos operadores, mas em outro formato : a propriedade vai dentro de $AG(\,x \Rightarrow \dots)$, isto é, "**sempre que** $x$ acontecer…". As tabelas acima, ao contrário, olham quase sempre só a partir do estado inicial. Trocando $x, y, aberta, requisição$ por $a$ e $b$ :

| Padrão da Q5 | Instância no modelo | $s_3$ | $s_4$ | Por quê |
|---|---|---|---|---|
| (a) $\lnot EF(x \land y) \land EF\,x \land EF\,y$ | $\lnot EF(a \land b) \land EF\,a \land EF\,b$ | F | F | $s_3 = \{a,b\}$ é alcançável : "não ao mesmo tempo" falha |
| (b) $AG(x \Rightarrow AX\,AG\,\lnot x)$ | $AG(b \Rightarrow AX\,AG\,\lnot b)$ | F | F | $b$ volta a acontecer ($s_3$ está no ciclo) |
| (b) $AG(x \Rightarrow AX\,AG\,\lnot x)$ | $AG(\lnot a \Rightarrow AX\,AG\,a)$ | V | V | $\lnot a$ ocorre uma vez ($s_4$) e nunca mais; de $s_3$ é vacuamente verdadeira |
| (c) $AG(x \Rightarrow A[x\,U\,y])$ | $AG(b \Rightarrow A[b\,U\,a])$ | V | V | em $s_3$, $a$ já vale; em $s_4$, $b$ segura até $s_2$, que tem $a$ |
| (c) $AG(x \Rightarrow A[x\,U\,y])$ | $AG(a \Rightarrow A[a\,U\,b])$ | V | V | de $s_1$ e $s_2$, $a$ segura até $s_3$, que tem $b$; em $s_3$, $b$ já vale |

> [!danger] Erro comum
> Escrever "nunca mais" como $\lnot a \land AX\,AG\,a$. Isso só confere o estado **inicial**. A forma da prova é $AG(\lnot a \Rightarrow AX\,AG\,a)$ : **sempre que** $\lnot a$ ocorrer, ele não volta. Quando a frase diz "se / quando $x$ acontecer…", envolva em $AG(x \Rightarrow \dots)$.

---
## Questão 5 — Português → CTL

> [!info] 📖 No guia
> - **§5.3 CTL** : tabela "Em português de prova" e o quadro **"Cai na prova — traduzir português para CTL"** (os 4 passos usados abaixo).
> - **§5.3, dualidades** : $AG\varphi = \lnot EF\lnot\varphi$.

**Receita do quadro** : (1) defina as proposições **antes**; (2) "pode" → **E**, "deve / sempre" → **A**; (3) "em algum momento" → **F**, "sempre / nunca" → **G**, "até" → **U**, "no próximo" → **X**; (4) "depois de $x$, nunca mais" pede **AX**.

### (a) "Ambas as situações podem ocorrer, mas não ao mesmo tempo."

**Passo 1 — proposições.** $x$ : "a situação 1 ocorre"; $y$ : "a situação 2 ocorre".

**Passo 2 — quebrar a frase em três partes :**
| Trecho | Leitura | CTL |
|---|---|---|
| "a situação 1 **pode** ocorrer" | é alcançável | $EF\,x$ |
| "a situação 2 **pode** ocorrer" | é alcançável | $EF\,y$ |
| "**não** ao mesmo tempo" | nunca se alcança um estado com as duas | $\lnot EF(x \land y)$ |

**Passo 3 — juntar com $\land$ :**
$$\lnot EF(x \land y) \land EF\,x \land EF\,y$$

Equivalente pela dualidade (§5.3) : $\lnot EF(x \land y) = AG\,\lnot(x \land y)$. As duas formas valem na prova.

✅ **Gabarito :** $\lnot EF(x \land y) \land (EF\,x) \land (EF\,y)$.

### (b) "Se uma situação ocorrer, ela não ocorrerá novamente."

**Passo 1 — proposição.** $x$ : "a situação ocorre".

**Passo 2 — "se ocorrer"**, em qualquer momento de qualquer execução : $AG(x \Rightarrow \dots)$.

**Passo 3 — "não ocorrerá novamente"** : a partir do **próximo** estado, em todos os caminhos, para sempre, $\lnot x$ : $AX\,AG\,\lnot x$.

$$AG(x \Rightarrow AX\,AG\,\lnot x)$$

**Por que o $AX$ é obrigatório** (§5.3, passo 4 do quadro) : sem ele, $AG(x \Rightarrow AG\,\lnot x)$ exigiria $\lnot x$ **no próprio estado** em que $x$ vale, porque $AG$ inclui o estado atual. Seria uma contradição, e a fórmula só seria satisfeita por modelos em que $x$ nunca acontece.

✅ **Gabarito :** $AG(x \Rightarrow AX\,AG\,\lnot x)$.

### (c) "Um elevador deve manter sua porta aberta até que ocorra uma requisição para utilizá-lo."

**Passo 1 — proposições.** $aberta$ : "a porta está aberta"; $requisição$ : "há uma requisição".

**Passo 2 — "manter … até que"** é o **U** : $aberta\ U\ requisição$.

**Passo 3 — "deve"** = em **toda** execução : **A**. E isso se aplica **sempre que** a porta está aberta : $AG(aberta \Rightarrow \dots)$.

$$AG(aberta \Rightarrow A[aberta\ U\ requisição])$$

Leitura : em qualquer momento em que a porta está aberta, todos os caminhos a mantêm aberta até chegar uma requisição.

> [!note] Detalhe do $U$ forte
> O $U$ dos slides é **forte** (§5.2) : $A[aberta\ U\ requisição]$ também exige que a requisição **chegue**. Se o enunciado admitisse "nunca chega e a porta fica aberta para sempre", seria o *until* **fraco**. Em CTL ele se escreve "não existe caminho em que a porta fecha antes da requisição" : $\lnot E[\lnot requisição\ U\ (\lnot aberta \land \lnot requisição)]$. O gabarito usa o forte; siga-o.

✅ **Gabarito :** $AG(aberta \Rightarrow A[aberta\ U\ requisição])$.

---
> [!tldr] TL;DR — o caminho de cada questão
> - **Q1** : pós embaixo → Atribuição troca a variável → Composição encadeia → `if` sem `else` = $(B \to \varphi_1) \land (\lnot B \to Q)$ → **escreva e prove** a implicação "pré dada ⇒ pré calculada".
> - **Q2** : estado $\langle x,i,j \rangle$ → tabela de estados mostra $j = i^2$ → fortalece com $1 \le i \le x$ → prova inicialização, preservação ($i^2 + 2i + 1 = (i+1)^2$), saída → variante $x - i$ → cauda com estado como argumento e $sqr(x) = tail\_sqr(x,1,1)$.
> - **Q3** : pós com $\exists$ **limitado** e $\leftrightarrow$ → busca linear → invariante "o que já olhei não é $x$" → variante $|a| - i$.
> - **Q4** : modelo determinístico → um caminho por inicial → todo estado do ciclo tem $a$ → só $G\,b$ é falsa.
> - **Q5** : proposições primeiro → "pode" = $EF$, "nunca" = $\lnot EF$ / $AG\lnot$, "nunca mais" = $AX\,AG\lnot$, "até" = $A[\,U\,]$.
