# Métodos Numéricos — Lista geral, passo a passo
## [01-12-26][mvfm]
[Enunciado](./lista.pdf) · [Guia da P1](../materiais/P1.md) · [Guia da P2](../materiais/P2.md) · [Mapa de provas](../materiais/mapa-provas.md)
---
### Como usar
- A [lista geral do JB](./lista.pdf) não tem gabarito. Aqui está cada exercício resolvido **passo a passo**, com os números conferidos por script (Python/NumPy e um programa em C para o exercício de IEEE 754).
- Cada bloco abre com o quadro **📖 No guia**, que diz em que seção dos guias ([P1](../materiais/P1.md) e [P2](../materiais/P2.md)) está a regra ou a receita usada. "P1 §3.1" é a seção 3.1 do guia da P1.
- A lista cai nas duas provas : ponto flutuante, equações e sistemas lineares são da **P1**; Markov, interpolação, diferenciação automática e sistemas dinâmicos são da **P2**. A PS (03/12) e a G2 (10/12) cobram tudo.
- **Markov** está na convenção do **JB** (colunas somam 1, $s_{k+1} = M s_k$), como o guia pede (P2 §2.2). A [resolução anterior da parte de P2](./resolucao-markov-em-diante.md) usa a dos slides ($x_{k+1} = x_k P$, com $P = M^T$); os números são os mesmos.
- Vários exercícios pedem "implemente" ou "plote". Aqui vão o código mínimo e a **tabela de valores** que o gráfico mostraria — é o que dá para levar para a prova.

| Bloco | Exercícios | Prova | Seções do guia |
|---|---|---|---|
| Sistemas de ponto flutuante | 1–4 | P1 | P1 §1.1, §1.2 |
| Resolução de equações | 1–10 | P1 | P1 §2, §3 |
| Sistemas lineares | 1–7 | P1 | P1 §4 · P2 §3.4 |
| Cadeias de Markov | 1–9 | P2 | P2 §2 |
| Interpolação | 1–6 | P2 | P2 §3 · P2 §1 · P1 §4.6 |
| Diferenciação automática | 1 | P2 | P2 §5 |
| Sistemas dinâmicos | 1–3 | P2 | P2 §6 |

---
## Sistemas de ponto flutuante

> [!info] 📖 No guia
> - **P1 §1.2 O padrão IEEE 754** : bits do float, bias 127, ±0, subnormais, ±∞, NaN, os **5 bits de exceção**, o **epsilon de máquina** e os registradores de 80 bits.
> - **P1 §1.1 Sistema F(β, t, m, M)** : erro relativo e "operações não associativas" — a raiz do cancelamento dos exercícios 3 e 4.
> - Para treinar mais : [Lista 2026/2, Questão 6 — Cancelamento catastrófico](./lista-2.md).

### 1. O laço `while 1 + aux > 1`

```
double aux = 1.0;
while 1 + aux > 1 { print aux; aux = aux / 2; }
```

**(a) Termina? Por quê?**
**Passo 1 — o que muda a cada volta.** `aux` vale $1, 2^{-1}, 2^{-2}, \dots$ Na matemática, $1 + 2^{-k} > 1$ sempre, e o laço seria infinito.
**Passo 2 — o que o double faz.** O double tem **53 bits** de mantissa (52 guardados + o bit implícito, P1 §1.2). O número representável logo depois de 1 é $1 + 2^{-52}$. Quando $aux = 2^{-53}$, a soma $1 + 2^{-53}$ cai exatamente no meio entre $1$ e $1 + 2^{-52}$, e o arredondamento "para o par mais próximo" devolve **1**.
**Passo 3 — conclusão.** A condição $1 + aux > 1$ fica falsa e o laço **termina**. É exatamente o laço `EPS` do guia (P1 §1.2).

**(b) O que significa o último valor impresso?**
O último `aux` para o qual $1 + aux > 1$ ainda deu verdadeiro : $2^{-52} \approx 2{,}22 \times 10^{-16}$. É o **epsilon de máquina** : a distância de 1 até o próximo double. Dá a **precisão relativa** do formato — nenhum cálculo em double tem erro relativo garantido menor que isso.

**(c) Teste.** Em C, compilado aqui :
```c
#include <stdio.h>
int main(void) {
    double aux = 1.0; int n = 0;
    volatile double s;
    while ((s = 1 + aux) > 1) { printf("%d %.17g\n", n, aux); aux = aux / 2; n++; }
    printf("divisoes = %d\n", n);
}
```
Saída (fim) : `51 4.4408920985006262e-16` · `52 2.2204460492503131e-16` · `divisoes = 53`.

O contador é interessante : **53 divisões = 53 bits de mantissa** do double. O laço "mede" a precisão da máquina. Em `float` daria 24 e o último valor seria $2^{-23} \approx 1{,}19 \times 10^{-7}$.

> [!warning] Por que o `volatile`
> Sem ele, o compilador pode manter `1 + aux` num registrador de **80 bits** (P1 §1.2, "Registradores de 80 bits") e o laço roda até $2^{-63}$. O `volatile` força a soma a ser guardada em double de 64 bits.

### 2. A "calculeitor" IEEE 754

**Passo 1 — o roteiro do enunciado em código.** A biblioteca `<fenv.h>` dá acesso ao **registrador de status** : `feclearexcept` zera os bits e `fetestexcept` pergunta quais foram ligados. É o que o JB disse : "o usuário só pode zerar e depois perguntar" (P1 §1.2).
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <fenv.h>

static void bits(const char *nome, float f) {      /* (d) configuração de bits */
    uint32_t u; memcpy(&u, &f, 4);                  /* lê os 4 bytes como inteiro: */
    printf("%s = %u ", nome, u >> 31);              /* a endianness some, pois    */
    for (int i = 30; i >= 23; i--) putchar('0' + ((u >> i) & 1));   /* os shifts  */
    putchar(' ');                                                     /* operam no */
    for (int i = 22; i >= 0; i--)  putchar('0' + ((u >> i) & 1));   /* valor     */
    printf(" = %g\n", f);
}

int main(int argc, char **argv) {
    volatile float a = strtof(argv[1], 0), b = strtof(argv[3], 0), r;   /* (a) */
    char op = argv[2][0];
    feclearexcept(FE_ALL_EXCEPT);                                         /* (b) */
    switch (op) { case '+': r = a + b; break; case '-': r = a - b; break;
                  case 'x': r = a * b; break; default:  r = a / b; }     /* (c) */
    int e = fetestexcept(FE_ALL_EXCEPT);                                  /* (e) */
    printf("Recebi %f %c %f e resultado deu %f\n", a, op, b, r);
    bits("val1", a); bits("val2", b); bits("res ", r);
    printf("FE_INEXACT %d\nFE_DIVBYZERO %d\nFE_UNDERFLOW %d\nFE_OVERFLOW %d\nFE_INVALID %d\n",
           !!(e & FE_INEXACT), !!(e & FE_DIVBYZERO), !!(e & FE_UNDERFLOW),
           !!(e & FE_OVERFLOW), !!(e & FE_INVALID));
}
```
(`x` no lugar de `*` porque o shell expande o asterisco. `strtof` já aceita `inf`, `-0` e `nan`.)

**Passo 2 — a endianness** (item d). Copiar o float para um `uint32_t` e extrair os bits com `>>` trabalha sobre o **valor** do inteiro, não sobre a ordem dos bytes na memória. Por isso a saída sai certa em qualquer processador. O erro clássico é imprimir byte a byte com um `char*`, que num x86 (little-endian) mostra os bytes de trás para frente.

**Passo 3 — os testes pedidos** (rodados) :

| Operação | Resultado | Bits do resultado | Exceções ligadas | Por quê |
|---|---|---|---|---|
| $21 / {-0}$ | $-\infty$ | `1 11111111 000…0` | DIVBYZERO | igual ao exemplo do enunciado ✔ |
| $0/0$ | NaN | `1 11111111 100…0` | INVALID | não há valor que faça sentido (o x86 devolve um "−NaN") |
| $10^{35} \times 10^{35}$ | $+\infty$ | `0 11111111 000…0` | OVERFLOW, INEXACT | $10^{70}$ passa do maior float, $\approx 3{,}4 \times 10^{38}$ |
| $1/\infty$ | $0$ | `0 00000000 000…0` | nenhuma | o resultado é exato |
| $0 \times \infty$ | NaN | `1 11111111 100…0` | INVALID | forma indeterminada |
| $10^{-40}/10^{-40}$ | $1$ | `0 01111111 000…0` | nenhuma | $10^{-40}$ é **subnormal** (expoente `00000000`); dividido por ele mesmo dá 1 exato |
| $1/3$ | 0,333333 | `0 01111101 0101…011` | INEXACT | $1/3$ não cabe em binário |
| $10^{-30} \times 10^{-30}$ | $0$ | `0 00000000 000…0` | UNDERFLOW, INEXACT | $10^{-60}$ está abaixo até do menor subnormal, $\approx 1{,}4 \times 10^{-45}$ |

**Passo 4 — conferir com a tabela do guia** (P1 §1.2) : expoente 255 com mantissa 0 é ±∞; com mantissa ≠ 0, NaN; expoente 0 com mantissa ≠ 0, subnormal. Repare que $10^{-40}$ ao ser **lido** já perde dígitos (vira $9{,}99995 \times 10^{-41}$), mas isso acontece **antes** do `feclearexcept`, então não aparece.

### 3. Plotar $f(x) = x^3 - 3x^2 + 3x - 1$ perto de $x = 1$

**Passo 1 — reconhecer a função.** $f(x) = (x - 1)^3$. Perto de 1 ela é **minúscula**, mas é calculada somando termos de tamanho ≈ 1 a 3 que se cancelam.

**Passo 2 — os valores que o gráfico mostra** (double) :

| $x$ | $f(x)$ expandida | $(x-1)^3$ exato |
|---|---|---|
| 0,99 | $-9{,}99999999918 \times 10^{-7}$ | $-1{,}0 \times 10^{-6}$ |
| 1,01 | $1{,}0000000006 \times 10^{-6}$ | $1{,}0 \times 10^{-6}$ |
| 0,999985 | $-3{,}109 \times 10^{-15}$ | $-3{,}375 \times 10^{-15}$ |
| 0,999995 | $-4{,}441 \times 10^{-16}$ | $-1{,}250 \times 10^{-16}$ |
| 1,000005 | $4{,}441 \times 10^{-16}$ | $1{,}250 \times 10^{-16}$ |
| 0,9999990 | $0$ | $-1{,}0 \times 10^{-18}$ |
| 1,0000010 | $-4{,}441 \times 10^{-16}$ | $1{,}0 \times 10^{-18}$ |

**Passo 3 — explicar.** Em $[0{,}99;\ 1{,}01]$ o gráfico é a cúbica lisa. Em $[0{,}999975;\ 1{,}000025]$, $f$ vale no máximo $1{,}6 \times 10^{-14}$, e o erro de arredondamento de cada termo ($\approx 3 \times 2^{-52} \approx 6{,}7 \times 10^{-16}$) já é do **mesmo tamanho** do resultado : o gráfico vira uma **escada serrilhada**. Em intervalos menores é **só ruído** : aparecem valores com o **sinal errado** ($f(1{,}000001) < 0$). É o **cancelamento catastrófico** : subtrair números quase iguais apaga os dígitos significativos (P1 §1.1, erro relativo).

**Passo 4 — $g(x) = x^3$.** Perto de 1 vale ≈ 1 e o erro relativo fica em $10^{-16}$ : o gráfico é liso em qualquer zoom. **O problema não é a potência, é a subtração** de quantidades grandes e quase iguais. O remédio é reescrever : $f(x) = (x - 1)^3$ calcula o pequeno $x - 1$ primeiro, sem cancelamento.

### 4. `meuexp(x)` pela série de Taylor

$$meuexp(x) = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \frac{x^5}{5!}$$

**(a) $x \in [1, 5]$.**

| $x$ | 6 termos | 11 termos | 21 termos | $e^x$ |
|---|---|---|---|---|
| 1 | 2,7167 | 2,7182818 | 2,7182818 | 2,7182818 |
| 3 | 18,40 | 20,0797 | 20,0855 | 20,0855 |
| 5 | 91,42 | 146,38 | 148,413 | 148,413 |

Com 6 termos a série fica boa perto de 0 e piora com $x$ — é a **âncora** do Taylor (P1 §2.1 : "a aproximação piora longe dela"). Com mais termos as curvas se juntam : **truncamento** resolve-se com mais termos.

**(b) $x \in [-5, -1]$.**

| $x$ | 6 termos | 21 termos | $e^x$ |
|---|---|---|---|
| −1 | 0,3667 | 0,36787944 | 0,36787944 |
| −3 | **−0,65** | 0,0497871 | 0,0497871 |
| −5 | **−12,33** | 0,0067455 | 0,0067379 |

**Passo 1 — o que se vê.** Para $x \le -3$ a série dá **negativo**, e $e^x$ nunca é negativo. Não era para ser assim.
**Passo 2 — os termos de $x = -5$** : $1;\ -5;\ 12{,}5;\ -20{,}83;\ 26{,}04;\ -26{,}04$. Eles **alternam de sinal** e são **muito maiores** que o resultado (0,0067). Há dois problemas juntos :
- **Truncamento** : o último termo ainda vale 26; cortar ali joga fora uma parte enorme.
- **Cancelamento** : mesmo com muitos termos, somar $+26 - 26 + \dots$ para obter $0{,}0067$ destrói os dígitos. Em `float` com 60 termos, $meuexp(-10) = -6{,}3 \times 10^{-5}$ (o certo é $4{,}5 \times 10^{-5}$); em `double` com 100 termos, $meuexp(-30)$ ainda sai **negativo**.

**(c) A "ideia de última hora" : $meuexp(x) = 1/meuexp(-x)$ para $x < 0$.**

| $x$ | $1/meuexp(-x)$, 6 termos | $1/meuexp(-x)$, 21 termos | $e^x$ |
|---|---|---|---|
| −3 | 0,05435 | 0,049787068 | 0,049787068 |
| −5 | 0,01094 | 0,006737948 | 0,006737947 |
| −30 (double, 100 termos) | — | $9{,}3576 \times 10^{-14}$ | $9{,}3576 \times 10^{-14}$ |

**Funciona** : com $-x > 0$ todos os termos são **positivos**, então não há cancelamento, e o erro relativo da série fica pequeno; dividir $1$ por um número com erro relativo pequeno mantém o erro relativo pequeno. Com 6 termos ainda sobra o erro de **truncamento** (0,0109 contra 0,0067), mas o resultado já é positivo e da ordem certa; com mais termos fica exato. Moral : **reorganize a conta para evitar subtrair números grandes**.

---
## Resolução de equações

> [!info] 📖 No guia
> - **P1 §2.2 Regra de Descartes**, **§2.3 Cotas** (Cauchy e Lagrange do JB, Fujiwara), **§2.4 Horner**.
> - **P1 §3 Solução de equações** : tabela de métodos (bissecção, secante, Newton, Aberth) e **§3.1 Receitas** (fórmulas e critérios de parada).
> - Para treinar mais : [Lista 2026/2, Questão 2 — pipeline das raízes e deflação](./lista-2.md) e [Questão 7 — o polinômio do JB](./lista-2.md).

### 1. $f(x) = \sqrt{x^2 + 1} - 1$ e $g(x) = \dfrac{x^2}{\sqrt{x^2 + 1} + 1}$

**Passo 1 — no papel, $f = g$.** Multiplique $f$ pelo conjugado :
$$f(x) = \left(\sqrt{x^2+1} - 1\right)\frac{\sqrt{x^2+1} + 1}{\sqrt{x^2+1} + 1} = \frac{(x^2 + 1) - 1}{\sqrt{x^2+1} + 1} = \frac{x^2}{\sqrt{x^2+1} + 1} = g(x).$$
Logo $f(x)/g(x) = 1$ para todo $x \ne 0$.

**Passo 2 — no computador** (double) :

| $x$ | $f(x)$ | $g(x)$ |
|---|---|---|
| $10^{-1}$ | 0,00498756211208895 | 0,004987562112089027 |
| $10^{-5}$ | $5{,}0000004137 \times 10^{-11}$ | $4{,}9999999999 \times 10^{-11}$ |
| $10^{-7}$ | $4{,}885 \times 10^{-15}$ (**2% de erro**) | $5{,}000 \times 10^{-15}$ |
| $10^{-8}$ | **0** | $5{,}0 \times 10^{-17}$ |

**Passo 3 — qual está certa e por quê.** **$g$ está certa.** Perto de zero, $\sqrt{x^2 + 1} \approx 1 + x^2/2$. Em $f$ subtraímos 1 de um número quase igual a 1 : **cancelamento catastrófico**, como no exercício 3 de ponto flutuante. Quando $x^2/2$ fica abaixo do epsilon (P1 §1.2), $x^2 + 1$ arredonda para **exatamente 1** e $f$ dá zero. Em $g$ só há somas de positivos e uma divisão : nenhuma subtração perigosa.

### 2. Achar as 4 raízes de $f(x) = 8x^4 - 238x^3 + 1047x^2 - 953x + 154$ só olhando $[-1, 1]$

**Passo 1 — o truque.** Se $r$ é raiz com $|r| > 1$, então $1/r$ está em $(-1, 1)$. Plote $f(1/x)$ : as raízes "de fora" aparecem "dentro". Para não lidar com frações, multiplique por $x^4$ (não muda as raízes, $x \ne 0$) :
$$h(x) = x^4 f(1/x) = 154x^4 - 953x^3 + 1047x^2 - 238x + 8$$
São os **mesmos coeficientes em ordem invertida**.

**Passo 2 — mudanças de sinal em $[-1, 1]$** (teorema de Bolzano, P1 §3) :

| $x$ | 0 | 0,2 | 0,25 | 0,3 | 0,7 | 1 |
|---|---|---|---|---|---|---|
| $f(x)$ | 154 | 3,39 | **−22,5** | −44,0 | −79,8 | **18** |
| $h(x)$ | 8 | **−5,10** | −0,35 | **6,35** | 64,5 | 18 |

- $f$ troca de sinal em $(0{,}2;\ 0{,}25)$ e em $(0{,}7;\ 1)$ : duas raízes **dentro** do intervalo.
- $h$ troca de sinal em $(0;\ 0{,}2)$ e em $(0{,}25;\ 0{,}3)$ : duas raízes $r'$ de $h$, ou seja, duas raízes $1/r'$ de $f$ **fora**.

**Passo 3 — refinar** (bissecção ou Newton em cada intervalo) :
- raízes de $f$ em $[-1, 1]$ : $0{,}206084$ e $0{,}959385$;
- raízes de $h$ : $0{,}040598$ e $0{,}252990$, logo raízes de $f$ : $1/0{,}040598 = 24{,}6318$ e $1/0{,}252990 = 3{,}9527$.

**Resposta :** $x \approx 0{,}2061;\ 0{,}9594;\ 3{,}9527;\ 24{,}6318$. (De bônus, Descartes em $f$ : sinais $+ - + - +$, 4 trocas → 4, 2 ou 0 positivas; $f(-x)$ não troca de sinal → nenhuma negativa. Bate.)

### 3. Método de Heron para $\sqrt{p}$

**Passo 1 — a fórmula** : $x_{k+1} = \dfrac{1}{2}\left(x_k + \dfrac{p}{x_k}\right)$. A ideia : se $x_k$ é grande demais, $p/x_k$ é pequeno demais; a média fica no meio.
**Passo 2 — é Newton** (P1 §3.1) aplicado a $f(x) = x^2 - p$ : $x - \dfrac{x^2 - p}{2x} = \dfrac{x^2 + p}{2x} = \dfrac12\left(x + \dfrac{p}{x}\right)$. Por isso converge **quadraticamente**.
```python
def heron(p, x=None, tol=1e-15):
    x = p if x is None else x
    while True:
        novo = (x + p / x) / 2
        if abs(novo - x) <= tol * novo:   # parada relativa (P1 §3.1)
            return novo
        x = novo
```
**Passo 3 — teste com $p = 2$, $x_0 = 2$** : 1,5 → 1,4166667 → 1,4142157 → 1,4142135624 → 1,414213562373095. Os dígitos certos **dobram** a cada passo (1, 3, 6, 12, 16).

### 4. Bissecção num polinômio com raízes 2, 3 e 4, em $[1, 5]$

**Passo 1 — montar o polinômio** : $p(x) = (x-2)(x-3)(x-4) = x^3 - 9x^2 + 26x - 24$.
**Passo 2 — conferir a condição da bissecção** (P1 §3) : $p(1) = -6 < 0$ e $p(5) = 6 > 0$. Há troca de sinal, então há raiz em $(1, 5)$.
**Passo 3 — primeiro passo** : $m = (1 + 5)/2 = 3$ e $p(3) = 0$. **Achou a raiz 3 de primeira**, por pura coincidência do intervalo simétrico.
**Passo 4 — responder às perguntas :**
- *Encontra raízes?* Sim, **uma**.
- *Todas?* **Nunca** : a bissecção acompanha **um** intervalo com troca de sinal e descarta o resto (P1 §3, tabela : "acha **uma** raiz real").
- *Qual?* Depende do intervalo : em $[1;\ 4{,}5]$ acha a **2** ($m = 2{,}75$, $p > 0$ → $[1;\ 2{,}75]$ → …); em $[1{,}5;\ 5]$ acha a **4**; em $[0, 5]$, a **2**.
- *Sempre?* Só se $p(a)\,p(b) < 0$. Isso garante um número **ímpar** de raízes no intervalo; se for par, o método nem começa (exercício 5).

### 5. Raízes 2, 3, 4 e 5, em $[1, 6]$

**Passo 1** : $p(x) = (x-2)(x-3)(x-4)(x-5) = x^4 - 14x^3 + 71x^2 - 154x + 120$.
**Passo 2 — o que acontece** : $p(1) = 24$ e $p(6) = 24$, **mesmo sinal**. A bissecção não tem como escolher a metade, mesmo havendo **quatro** raízes ali dentro.
**Passo 3 — adaptar** : varrer o intervalo com passo pequeno, procurar **todas** as trocas de sinal e rodar uma bissecção em cada pedaço. Com passo 0,5 :

| $x$ | 1 | 1,5 | 2 | 2,5 | 3 | 3,5 | 4 | 4,5 | 5 | 5,5 | 6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $p(x)$ | 24 | 6,56 | **0** | −0,94 | **0** | 0,56 | **0** | −0,94 | **0** | 6,56 | 24 |

**Cuidado** : se o passo for grande demais, duas raízes próximas ficam no mesmo pedaço e somem (o sinal não muda). E uma raiz **dupla** nunca troca de sinal. Para polinômios, o caminho melhor é usar Descartes/cotas para saber **quantas** procurar (P1 §2.2, §2.3).

### 6. O algoritmo `metodo` (versão 1)

```
a = {1, 0, 18, 34, -493, 1431};  p = 0;
para i = 0 a tamanho(a)-1:  p = x * p + a[i];
imprima x, p;
```
**Passo 1 — rodar à mão com $x = 2$ :**

| $a[i]$ | 1 | 0 | 18 | 34 | −493 | 1431 |
|---|---|---|---|---|---|---|
| $p$ | 1 | 2 | 22 | 78 | −337 | **757** |

**Passo 2 — conferir** : $p(2) = 32 + 0 + 144 + 136 - 986 + 1431 = 757$. ✔
**Passo 3 — o que significa** : é o **Horner** (P1 §2.4). $p(x) = 1431 + x(-493 + x(34 + x(18 + x(0 + x \cdot 1))))$; o laço calcula de dentro para fora. O valor impresso é **$p(x)$**, com 5 multiplicações e 5 somas, sem `pow()`. O coeficiente que falta ($x^4$) entra como **0**.

### 7. Secante para as raízes reais de $p(x) = x^5 + 18x^3 + 34x^2 - 493x + 1431$

**Passo 1 — quantas raízes reais podem existir?** (Descartes, P1 §2.2)
- $p(x)$ : coeficientes $1, 18, 34, -493, 1431$ (o zero não conta) → sinais $+ + + - +$ → **2 trocas** → 2 ou 0 positivas.
- $p(-x) = -x^5 - 18x^3 + 34x^2 + 493x + 1431$ → sinais $- - + + +$ → **1 troca** → **exatamente 1 negativa**.
- **Regra da lacuna** (P1 §2.2) : $a_4 = 0$ e os vizinhos $a_5 = 1$, $a_3 = 18$ têm produto $> 0$ → **há raízes complexas**.
- Conclusão : 1 negativa, e 0 ou 2 positivas; o resto complexo.

**Passo 2 — localizar a negativa** (Horner do exercício 6) : $p(-6) = -6051$ e $p(-5) = -629$, ainda negativos; $p(-4) = 1771 > 0$. A raiz está em $(-5, -4)$.

**Passo 3 — secante** (P1 §3.1), $x_{k+1} = x_k - p(x_k)\dfrac{x_k - x_{k-1}}{p(x_k) - p(x_{k-1})}$, com $x_0 = -6$, $x_1 = -5$ :
$$x_2 = -5 - (-629)\frac{-5 - (-6)}{-629 - (-6051)} = -5 + \frac{629}{5422} = -4{,}883991$$
Seguindo : $-4{,}818898 \to -4{,}813740 \to -4{,}813582 \to -4{,}8135819$.

**Passo 4 — e as positivas?** Tabelando $p(0) = 1431$, $p(1) = 991$, $p(2) = 757$, $p(3) = 987$ : $p$ desce e volta a subir **sem cruzar zero**. São **0 positivas** (o caso "ou 0" de Descartes). As 4 restantes são complexas : $2{,}5017 \pm 1{,}6457i$ e $-0{,}0949 \pm 5{,}7571i$ (exercício 9e).

**Resposta :** uma única raiz real, $x \approx -4{,}813582$.

### 8. O algoritmo `metodo` (versão 2)

```
para i: q = x * q + p;  p = x * p + a[i];
imprima x, p, q;
```
**Passo 1 — rodar com $x = 2$** (o `q` usa o `p` **antes** de atualizar) :

| $a[i]$ | 1 | 0 | 18 | 34 | −493 | 1431 |
|---|---|---|---|---|---|---|
| $q$ | 0 | 1 | 4 | 30 | 138 | **−61** |
| $p$ | 1 | 2 | 22 | 78 | −337 | **757** |

**Passo 2 — conferir** : $p'(x) = 5x^4 + 54x^2 + 68x - 493$ e $p'(2) = 80 + 216 + 136 - 493 = -61$. ✔
**Passo 3 — o que significa** : `p` é **$p(x)$** e `q` é **$p'(x)$**. É Horner aplicado duas vezes (o Briot-Ruffini dos slides, P1 §2.4) : o `q` faz Horner sobre os coeficientes intermediários de `p`, que são os coeficientes do quociente $p(x)/(x - c)$, e o valor desse quociente em $c$ é a derivada. Com $p$ e $p'$ de uma vez, **Newton fica de graça** (exercício 9).

### 9. Newton para $p(x)$

**(a) Cota de Lagrange** (versão do JB, P1 §2.3) : $\max\left(1, \sum_{i<n} |a_i/a_n|\right) = 0 + 18 + 34 + 493 + 1431 = \mathbf{1976}$.
**(b) Cota de Cauchy** (JB) : $1 + \max_{i<n} |a_i / a_n| = 1 + 1431 = \mathbf{1432}$.
**(c) A melhor** é a **menor**, porque diz mais : **Cauchy, $|x| \le 1432$**. As duas são péssimas aqui (a raiz real tem módulo 4,8) porque o termo independente é grande. A de **Fujiwara** (P1 §2.3) aperta bem :
$$2\max\left(|0|,\ 18^{1/2},\ 34^{1/3},\ 493^{1/4},\ 1431^{1/5}\right) = 2\max(0;\ 4{,}243;\ 3{,}240;\ 4{,}712;\ 4{,}284) = \mathbf{9{,}42}.$$
**(d) Estimativa inicial e teste.** Newton (P1 §3.1) com o `metodo` do ex. 8 : $x_{k+1} = x_k - p/q$.
- A partir de $x_0 = -6$ (dentro da cota de Fujiwara, e onde vimos a troca de sinal) : $-5{,}195667 \to -4{,}866516 \to -4{,}814758 \to -4{,}813582$. Convergência **quadrática** : os dígitos certos dobram.
- A partir da cota de Cauchy, $x_0 = -1432$ : $-1145{,}6 \to -916{,}5 \to -733{,}2 \to \dots$ Longe das raízes, $p \approx x^5$ e o passo só multiplica $x$ por $4/5$ : leva umas 30 iterações só para chegar perto. **Cota justa = chute bom**.
- A partir de $x_0 = 0$ : os iterados pulam ($2{,}90;\ 1{,}09;\ 3{,}85;\ 2{,}70 \dots$) sem convergir — não há raiz real por perto; Newton fica "procurando" as complexas pelo eixo real.

**(e) Newton com números complexos.** O mesmo código, com chute complexo :
- $x_0 = 2 + 2i$ → $2{,}501703 + 1{,}645720i$; $x_0 = 2 - 2i$ → o conjugado;
- $x_0 = 6i$ → $-0{,}094912 + 5{,}757119i$; $x_0 = -6i$ → o conjugado.

Com a real $-4{,}813582$, são as **5** raízes (P1 §2.1 : grau 5, exatamente 5 raízes; as complexas em pares conjugados).
**Por que "tentar"?** Não há garantia : qual raiz Newton acha **depende do chute** (as "bacias" de atração são fractais); chutes diferentes podem cair **na mesma** raiz (com $x_0 = i$ também cai em $2{,}5017 + 1{,}6457i$); e alguns chutes ciclam ou param onde $p' = 0$. É por isso que existe o **Aberth** (P1 §3, tabela) : vários Newtons em paralelo com **repulsores**, para que cada um vá para uma raiz diferente.

### 10. Deflação : achar as raízes uma a uma

**Passo 1 — o algoritmo** : achou a raiz $r$, divida $p(x)$ por $(x - r)$ (Briot-Ruffini, o mesmo laço do ex. 6 guardando os `p` intermediários). O quociente $p'(x)$ tem as raízes que faltam.

**Passo 2 — o teste** com $p(x) = x^5 - 20x^4 + 155x^3 - 580x^2 + 1044x - 720$ (Newton a partir de $x_0 = 7$) :

| passo | raiz achada | resto | novo polinômio |
|---|---|---|---|
| 1 | 6,000000000000005 | 0 | $x^4 - 14x^3 + 71x^2 - 154x + 120$ |
| 2 | 5,000000000000002 | 0 | $x^3 - 9x^2 + 26x - 24$ |
| 3 | 3,99999999999996 | 0 | $x^2 - 5x + 6$ |
| 4 | 3,0000000000000524 | 0 | $x - 2$ |
| 5 | 1,9999999999999805 | — | — |

Funciona, mas repare que o **erro cresce** a cada etapa : $5 \times 10^{-15}$, depois $4 \times 10^{-14}$, depois $5 \times 10^{-14}$.

**Passo 3 — os problemas do plano :**
- **O erro de cada raiz contamina os polinômios seguintes.** Se a primeira raiz sai $6{,}001$, a divisão deixa resto $0{,}024$ (jogado fora) e o quociente já tem raízes erradas : $4{,}996;\ 4{,}006;\ 2{,}996;\ 2{,}001$.
- **O erro acumula com o grau.** No polinômio com raízes $1, 2, \dots, 20$ (o de Wilkinson), a deflação sucessiva produz "raízes" como $34{,}3$, $44{,}9$ e $-19{,}8$ : lixo.
- Raízes **múltiplas** ou muito próximas fazem Newton convergir devagar e com pouca precisão, o que piora o item anterior.

**Passo 4 — como contornar :**
1. **Polir** cada raiz achada com alguns passos de Newton no polinômio **original**, não no deflacionado.
2. Deflacionar primeiro as raízes de **menor módulo**, que dão quocientes mais estáveis.
3. Ou não deflacionar : usar **Aberth**, que acha todas de uma vez (P1 §3).

---
## Sistemas lineares

> [!info] 📖 No guia
> - **P1 §4.5 Modelagem** : cada nó vira uma equação de "entra = sai" (ex. 1, 5–7).
> - **P1 §4.4 Jacobi & Seidel** : isolar, iterar, dominância diagonal é **suficiente, não necessária** (ex. 2).
> - **P1 §4.2 Eliminação de Gauss** e **§4.3 Decomposição LU** : multiplicadores viram $L$ (ex. 4).
> - **P1 §4.1 Condicionamento** : por que os ex. 6–7 pedem "interprete com cuidado".
> - **P2 §3.4 Vandermonde** : polinômio por pontos via sistema (ex. 3).

### 1. O parquinho (A, B, C, D)

**Passo 1 — incógnitas** : $A, B, C, D$ = pessoas por hora que brincam em cada brinquedo.
**Passo 2 — traduzir as regras em fluxo** ("quem chega a um brinquedo = soma do que vem de cada lugar"). Leitura adotada : a regra (d) vale **sempre** que alguém sai de A ou de C — inclusive quem chegou lá vindo de B ou D.
- De **A** : $\frac12$ vai para B; o resto ($\frac12$) se divide em 3 : $\frac16$ vai embora, $\frac16$ para C, $\frac16$ para D.
- De **C** : $\frac12$ para B; $\frac16$ embora, $\frac16$ para A, $\frac16$ para D.
- De **B** e de **D** : $\frac13$ para cada um de A, C e D.

$$\begin{cases} A = 20 + \frac16 C + \frac13 B + \frac13 D \\ B = \frac12 A + \frac12 C \\ C = 10 + \frac16 A + \frac13 B + \frac13 D \\ D = \frac16 A + \frac16 C + \frac13 B + \frac13 D \end{cases}$$

**Passo 3 — resolver** (dá à mão, aproveitando a estrutura) :
- **Conservação** : em regime, quem entra sai. Entram $20 + 10 = 30$ por hora, e só se sai a partir de A ou C ($\frac16$ de cada) : $\frac{A + C}{6} = 30 \Rightarrow A + C = 180$.
- Da 2ª equação : $B = \frac{180}{2} = 90$.
- Da 4ª : $\frac23 D = \frac{180}{6} + \frac{90}{3} = 60 \Rightarrow D = 90$.
- Da 1ª : $A = 20 + \frac{C}{6} + 30 + 30 = 80 + \frac{C}{6}$. Com $C = 180 - A$ : $A = 80 + 30 - \frac{A}{6} \Rightarrow \frac76 A = 110 \Rightarrow A = \frac{660}{7}$.

**Resposta :** $A \approx 94{,}3$, $B = 90$, $C \approx 85{,}7$, $D = 90$ pessoas por hora (conferido por Gauss). É o mesmo tipo de modelagem das criaturas felpudas (P1 §4.5) e um parente de Markov (P2 §2.4).

### 2. Gauss-Jacobi e Gauss-Seidel, a partir de $[1, 1, 1, 1]$

$$\begin{cases} -8x + 2y + 4z + 5w = 7 \\ -x - 4y + 3z + w = 10 \\ 3x + y + 2z - w = 4 \\ -2x - 3y - z + 3w = -3 \end{cases}$$

**Passo 1 — isolar cada variável na sua equação** (P1 §4.4, passo 1) :
$$x = \frac{7 - 2y - 4z - 5w}{-8},\quad y = \frac{10 + x - 3z - w}{-4},\quad z = \frac{4 - 3x - y + w}{2},\quad w = \frac{-3 + 2x + 3y + z}{3}$$

**Passo 2 — converge?** Dominância diagonal (P1 §4.4) : linha 1, $|-8| < 2 + 4 + 5$; linha 3, $|2| < 3 + 1 + 1$… **nenhuma** linha é dominante. Isso **não** garante divergência : a condição é suficiente, não necessária. (O teste definitivo, fora da matéria, é o raio espectral da matriz de iteração : 0,84 para Jacobi e 0,59 para Seidel, ambos $< 1$ → convergem, Seidel mais rápido.)

**Passo 3 — 1ª iteração de Jacobi à mão** (tudo com o chute antigo $1, 1, 1, 1$) :
- $x = (7 - 2 - 4 - 5)/(-8) = 0{,}5$
- $y = (10 + 1 - 3 - 1)/(-4) = -1{,}75$
- $z = (4 - 3 - 1 + 1)/2 = 0{,}5$
- $w = (-3 + 2 + 3 + 1)/3 = 1$

**Passo 4 — 1ª iteração de Seidel à mão** (cada valor novo é usado **assim que sai**) :
- $x = (7 - 2 - 4 - 5)/(-8) = 0{,}5$
- $y = (10 + \mathbf{0{,}5} - 3 - 1)/(-4) = -1{,}625$
- $z = (4 - 3 \cdot \mathbf{0{,}5} - (\mathbf{-1{,}625}) + 1)/2 = 2{,}5625$
- $w = (-3 + 2 \cdot \mathbf{0{,}5} + 3 \cdot (\mathbf{-1{,}625}) + \mathbf{2{,}5625})/3 = -1{,}4375$

**Passo 5 — continuando** (script) :

| it. | Jacobi $(x, y, z, w)$ | Seidel $(x, y, z, w)$ |
|---|---|---|
| 1 | (0,5; −1,75; 0,5; 1) | (0,5; −1,625; 2,5625; −1,4375) |
| 2 | (−0,4375; −2; 2,625; −2,25) | (−0,8984; −0,7129; 2,9854; −1,3167) |
| 3 | (−1,4688; −0,9844; 2,5313; −2,4167) | (−0,3835; −0,4943; 2,1640; −1,0286) |
| 4 | (−1,3659; −0,8385; 3,4870; −2,1198) | (−0,5594; −0,9943; 2,8220; −1,4266) |
| 8 | (−0,3502; −1,0020; 2,2140; −1,1695) | (−0,5439; −0,7223; 2,5463; −1,2361) |

**Resposta :** solução $\left(-\frac{101}{182}, -\frac{135}{182}, \frac{67}{26}, -\frac{114}{91}\right) \approx (-0{,}5549;\ -0{,}7418;\ 2{,}5769;\ -1{,}2527)$. Com parada $\max|x^{(k)} - x^{(k-1)}| < 10^{-4}$ (P1 §4.4), **Jacobi leva 58 iterações e Seidel 21** : Seidel acha mais depressa, como o enunciado anuncia. (O "Seidel perdeu" do JB é sobre tempo em paralelo, P1 §4.4.)

### 3. Polinômio de 3º grau por $(-1, -3)$, $(0, -1)$, $(1, 2)$, $(2, -2)$

**Passo 1 — montar o sistema de Vandermonde** (P2 §3.4) : $p(x) = a_0 + a_1 x + a_2 x^2 + a_3 x^3$ e $p(x_i) = y_i$ :
$$\begin{cases} a_0 - a_1 + a_2 - a_3 = -3 \\ a_0 = -1 \\ a_0 + a_1 + a_2 + a_3 = 2 \\ a_0 + 2a_1 + 4a_2 + 8a_3 = -2 \end{cases}$$
**Passo 2 — resolver** :
- $a_0 = -1$. Sobram : $-a_1 + a_2 - a_3 = -2$; $a_1 + a_2 + a_3 = 3$; $2a_1 + 4a_2 + 8a_3 = -1$.
- Somando as duas primeiras : $2a_2 = 1 \Rightarrow a_2 = \frac12$, e então $a_1 + a_3 = \frac52$.
- Na terceira : $2a_1 + 2 + 8a_3 = -1 \Rightarrow a_1 + 4a_3 = -\frac32$. Subtraindo : $3a_3 = -4 \Rightarrow a_3 = -\frac43$, e $a_1 = \frac52 + \frac43 = \frac{23}{6}$.

**Resposta :** $p(x) = -\frac43 x^3 + \frac12 x^2 + \frac{23}{6} x - 1$.
**Passo 3 — conferir** : $p(1) = -\frac43 + \frac12 + \frac{23}{6} - 1 = 2$ ✔; $p(2) = -\frac{32}{3} + 2 + \frac{23}{3} - 1 = -2$ ✔. É o mesmo polinômio que Newton ou Lagrange dariam (P2 §3.1, unicidade).

### 4. Decomposição LU de $A = \begin{pmatrix} 1 & 2 & 3 \\ 7 & 11 & 8 \\ 4 & 9 & 3 \end{pmatrix}$

**Passo 1 — eliminar a coluna 1** (P1 §4.2), pivô $a_{11} = 1$ :
- $m_{21} = 7/1 = 7$ : $L_2 - 7L_1 = (7, 11, 8) - (7, 14, 21) = (0, -3, -13)$
- $m_{31} = 4/1 = 4$ : $L_3 - 4L_1 = (4, 9, 3) - (4, 8, 12) = (0, 1, -9)$

**Passo 2 — eliminar a coluna 2**, pivô $-3$ :
- $m_{32} = 1/(-3) = -\frac13$ : $L_3 - (-\frac13)L_2 = (0, 1, -9) + \frac13(0, -3, -13) = (0, 0, -\frac{40}{3})$

**Passo 3 — montar** (P1 §4.3) : $U$ é o resultado da eliminação; $L$ tem **1 na diagonal e os multiplicadores** abaixo :
$$L = \begin{pmatrix} 1 & 0 & 0 \\ 7 & 1 & 0 \\ 4 & -\frac13 & 1 \end{pmatrix}, \qquad U = \begin{pmatrix} 1 & 2 & 3 \\ 0 & -3 & -13 \\ 0 & 0 & -\frac{40}{3} \end{pmatrix}$$

**Passo 4 — verificar $LU = A$** :
- linha 1 : $1 \cdot (1, 2, 3) = (1, 2, 3)$ ✔
- linha 2 : $7(1, 2, 3) + 1(0, -3, -13) = (7, 11, 8)$ ✔
- linha 3 : $4(1, 2, 3) - \frac13(0, -3, -13) + (0, 0, -\frac{40}{3}) = (4,\ 8 + 1,\ 12 + \frac{13}{3} - \frac{40}{3}) = (4, 9, 3)$ ✔

### 5. A mistura (composto X a partir de A, B, C, D)

**Passo 1 — incógnitas** : $\alpha, \beta, \gamma, \delta$ = fração de A, B, C e D em X.
**Passo 2 — uma equação por componente** : "quanto de $a$ há em X = soma do $a$ que cada substância traz" :
$$\begin{cases} 15\alpha + 36\beta + 20\gamma + 31\delta = 26 \\ 28\alpha + 11\beta + 15\gamma + 22\delta = 19 \\ 27\alpha + 36\beta + 33\gamma + 24\delta = 31 \\ 30\alpha + 17\beta + 32\gamma + 23\delta = 24 \end{cases}$$
**Passo 3 — resolver** (Gauss com pivoteamento, P1 §4.2) : $\alpha = 0{,}3767$, $\beta = 0{,}4171$, $\gamma = 0{,}0961$, $\delta = 0{,}1101$.
**Resposta :** X tem ≈ **37,7% de A, 41,7% de B, 9,6% de C e 11,0% de D**. Conferência : a soma dá **1** — e tinha de dar, porque cada coluna da tabela soma 100% (somando as 4 equações, $100(\alpha + \beta + \gamma + \delta) = 100$).

### 6. A mistura, com componentes desconhecidos em X

**Passo 1** — mesma matriz, lado direito $(24{,}3;\ 15;\ 26{,}2;\ 21{,}5)$.
**Passo 2** — Gauss : $\alpha = 0{,}0443$, $\beta = 0{,}2226$, $\gamma = 0{,}2795$, $\delta = 0{,}3236$, **soma 0,87**.
**Passo 3 — interpretar com cuidado :**
- A soma 0,87 bate com a tabela : os componentes de X listados somam **87%**. Então **87% de X é a mistura de A–D** e 13% é outra coisa.
- Mas compare com o ex. 5 : mudar o lado direito em poucos pontos percentuais mudou a fração de A de **37,7% para 4,4%**. O sistema é **sensível** (número de condição ≈ 22, P1 §4.1). Erros pequenos de medição no cromatógrafo viram erros grandes na mistura.
- Se alguma fração saísse **negativa**, a conta estaria "certa" e o modelo errado : não existe quantidade negativa de substância.

### 7. A mistura, com componentes desconhecidos também em A–D

**Passo 1** — nova matriz (colunas somam 31%, 45%, 43% e 39%) e lado direito $(8, 7, 12, 12)$ (soma 39%).
**Passo 2** — Gauss : $\alpha = 0{,}1997$, $\beta = 0{,}2714$, $\gamma = 0{,}4654$, $\delta = 0{,}0149$, **soma 0,951**.
**Passo 3 — interpretar :**
- Conferência : $0{,}1997 \cdot 31 + 0{,}2714 \cdot 45 + 0{,}4654 \cdot 43 + 0{,}0149 \cdot 39 = 39$, o total identificado em X. ✔
- As frações somam 0,95 : **≈ 5% de X não vem de A–D**. Agora isso não dá para ler da tabela de X sozinha, porque as substâncias também têm partes desconhecidas.
- $\delta \approx 1{,}5\%$ é tão pequeno que está dentro do erro provável das medições : pode ser que **D nem esteja** em X. Com só 4 componentes medidos para 4 incógnitas, não há folga nenhuma para absorver erro; medir mais componentes e usar **mínimos quadrados** (P1 §4.6) seria o caminho na vida real.

---
## Cadeias de Markov

> [!info] 📖 No guia
> - **P2 §2.2 As duas convenções** : aqui, **JB** — $M_{ij}$ = chance de ir **de $j$ para $i$**, **colunas** somam 1, $s_{k+1} = M s_k$. (Nos slides, $P = M^T$, linhas somam 1, $x_{k+1} = x_k P$.)
> - **P2 §2.3 Receitas** : um passo, $n$ passos ($M^n$), estado estacionário por $(M - I)s = 0$ com $\sum s = 1$, e a **ressalva** de cadeias periódicas (ex. 6–7).
> - **P2 §2.4 Markov × sistemas lineares** : o ex. 5.

**Receita comum** (P2 §2.3) :
1. Escolher a ordem dos estados e montar $M$ **coluna por coluna** : a coluna $j$ é "para onde vai quem está em $j$". A diagonal é "1 − as saídas".
2. Conferir que **cada coluna soma 1**.
3. Um passo : $s_{k+1} = M s_k$. Muitos passos : repetir.
4. Estacionário : $(M - I)s = 0$, **trocar uma equação** por $\sum s_i = 1$, resolver.

### 1. A sorveteria (Sim / Não)

**Passo 1 — matriz** (ordem Sim, Não) :
$$M = \begin{pmatrix} 0{,}7 & 0{,}6 \\ 0{,}3 & 0{,}4 \end{pmatrix}$$
Coluna "Sim" : de quem disse Sim, 70% repete e 30% muda. Coluna "Não" : 60% passa a Sim, 40% fica.

**Passo 2 — a 4ª visita.** O enunciado não dá a distribuição da 1ª visita, então testamos três :

| visita | começando 1000 Sim | começando 1000 Não | começando 500/500 |
|---|---|---|---|
| 1 | 1000 | 0 | 500 |
| 2 | $0{,}7 \cdot 1000 + 0{,}6 \cdot 0 = 700$ | $0{,}6 \cdot 1000 = 600$ | 650 |
| 3 | $0{,}7 \cdot 700 + 0{,}6 \cdot 300 = 670$ | 660 | 665 |
| 4 | $0{,}7 \cdot 670 + 0{,}6 \cdot 330 = 667$ | 666 | 666,5 |

Na 4ª visita, **≈ 667 clientes** dizem Sim, **qualquer que seja o começo** : a cadeia "esquece" o início depressa.

**Passo 3 — longo prazo.** $(M - I)s = 0$ com $s = (S, N)$ : $-0{,}3S + 0{,}6N = 0 \Rightarrow S = 2N$. Trocando a outra equação por $S + N = 1$ : $N = \frac13$, $S = \frac23$.
**Resposta :** a longo prazo, $\frac23$ dos 1000 → **≈ 667 Sim e 333 Não**.

### 2. Trêmio, Intencional e Cassis

**Passo 1 — as permanências** ("1 − as saídas", P2 §2.3) :
- Trêmio fica : $1 - 0{,}12 - 0{,}10 = 0{,}78$
- Intencional fica : $1 - 0{,}08 - 0{,}07 = 0{,}85$
- Cassis fica : $1 - 0{,}11 - 0{,}09 = 0{,}80$

**Passo 2 — matriz** (ordem T, I, C; coluna = origem) :
$$M = \begin{pmatrix} 0{,}78 & 0{,}07 & 0{,}11 \\ 0{,}12 & 0{,}85 & 0{,}09 \\ 0{,}10 & 0{,}08 & 0{,}80 \end{pmatrix}$$
Cada coluna soma 1 ✔. Estado inicial $s_0 = (10000,\ 11000,\ 6000)$.

**Passo 3 — um passo à mão** : $T_1 = 0{,}78 \cdot 10000 + 0{,}07 \cdot 11000 + 0{,}11 \cdot 6000 = 7800 + 770 + 660 = 9230$. Da mesma forma $I_1 = 11090$, $C_1 = 6680$. O total 27000 se conserva.

**Passo 4 — ano a ano :**

| ano | Trêmio | Intencional | Cassis |
|---|---|---|---|
| 0 | 10000 | 11000 | 6000 |
| 1 | 9230 | 11090 | 6680 |
| 2 | 8710,5 | 11135,3 | 7154,2 |
| 3 | 8360,6 | 11154,1 | 7485,2 |
| 4 | 8125,5 | 11158,0 | 7716,6 |
| 5 | 7967,7 | 11153,8 | 7878,4 |
| 10 | 7693,7 | 11112,2 | 8194,2 |
| 15 | 7660,0 | 11091,0 | 8249,0 |
| 20 | 7656,7 | 11084,4 | 8258,9 |

Arredondando para torcedores inteiros, os números **param de mudar no ano 23**.

**Passo 5 — o estacionário exato.** $(M - I)s = 0$ com $T + I + C = 27000$ dá $s = \frac{27000}{134}(38,\ 55,\ 41)$.
**Resposta :** **Trêmio ≈ 7657, Intencional ≈ 11082, Cassis ≈ 8261**. Conferência na 1ª linha : $-0{,}22 \cdot 38 + 0{,}07 \cdot 55 + 0{,}11 \cdot 41 = -8{,}36 + 3{,}85 + 4{,}51 = 0$ ✔.

### 3. O lobo-guará (regiões A, B, C)

**(a) Matriz.** Leitura (a mesma da [resolução anterior](./resolucao-markov-em-diante.md)) : sempre 50% de repetir; de A **nunca** vai para B, então a outra metade vai toda para C; de B ou C, a outra metade se divide igualmente entre as duas outras regiões.
$$M = \begin{pmatrix} 0{,}5 & 0{,}25 & 0{,}25 \\ 0 & 0{,}5 & 0{,}25 \\ 0{,}5 & 0{,}25 & 0{,}5 \end{pmatrix} \quad (\text{colunas : de A, de B, de C})$$

**(b) Segunda em A → quarta em C** (dois passos) :
- Segunda : $s_0 = (1, 0, 0)$.
- Terça : $s_1 = M s_0$ = primeira coluna = $(0{,}5;\ 0;\ 0{,}5)$.
- Quarta : $s_2 = M s_1 = 0{,}5 \cdot (0{,}5;\ 0;\ 0{,}5) + 0{,}5 \cdot (0{,}25;\ 0{,}25;\ 0{,}5) = (0{,}375;\ 0{,}125;\ 0{,}5)$.

**Resposta :** **50%**.

**(c) Longo prazo.** $(M - I)s = 0$ :
- linha B : $-0{,}5B + 0{,}25C = 0 \Rightarrow C = 2B$
- linha A : $-0{,}5A + 0{,}25B + 0{,}25C = 0 \Rightarrow A = 0{,}5B + 0{,}5 \cdot 2B = 1{,}5B$
- soma : $1{,}5B + B + 2B = 1 \Rightarrow B = \frac29$

**Resposta :** em **B em $\frac29 \approx 22{,}2\%$** das vezes (A : $\frac13$, C : $\frac49$).

### 4. Ricos, Médios e Pobres

**(a) Matriz** (ordem R, M, P; Médios : os 30% restantes divididos igualmente = 15% e 15%) :
$$M = \begin{pmatrix} 0{,}70 & 0{,}15 & 0{,}10 \\ 0{,}20 & 0{,}70 & 0{,}30 \\ 0{,}10 & 0{,}15 & 0{,}60 \end{pmatrix}$$

**(b) Pobre → netos Ricos** = dois passos a partir de $s_0 = (0, 0, 1)$ :
- filhos : $s_1$ = coluna P = $(0{,}10;\ 0{,}30;\ 0{,}60)$
- netos : $R_2 = 0{,}70 \cdot 0{,}10 + 0{,}15 \cdot 0{,}30 + 0{,}10 \cdot 0{,}60 = 0{,}07 + 0{,}045 + 0{,}06 = 0{,}175$

**Resposta :** **17,5%** (é a entrada R←P de $M^2$, P2 §2.3; bate com o ex. 7 dos slides, P2 §2.3).

**(c) Bisnetos** : $s_2 = (0{,}175;\ 0{,}41;\ 0{,}415)$ e $R_3 = 0{,}70 \cdot 0{,}175 + 0{,}15 \cdot 0{,}41 + 0{,}10 \cdot 0{,}415 = 0{,}2255$.
**Resposta :** **22,55%**.

**(d) Longo prazo.** $(M - I)s = 0$ + soma 1 dá $s = \frac{1}{49}(15, 22, 12)$.
Conferência na linha R : $-0{,}3 \cdot 15 + 0{,}15 \cdot 22 + 0{,}1 \cdot 12 = -4{,}5 + 3{,}3 + 1{,}2 = 0$ ✔.
**Resposta :** **30,6% Ricos, 44,9% Médios, 24,5% Pobres**.

**(e) Com a redistribuição** : só a coluna P muda, para $(0{,}10;\ 0{,}40;\ 0{,}50)$. Resolvendo de novo : $s = \frac{1}{29}(9, 14, 6)$.
**Resposta :** **31,0% Ricos, 48,3% Médios, 20,7% Pobres**. Os Pobres caem de 24,5% para 20,7%, quase tudo indo para a classe média.

### 5. Guilherme (5-5) × Christian (5-6)

**Passo 1 — ler os diagramas como cadeias absorventes.** Guilherme : N5 → (1/6) → 5a → (1/6) → 5b (venceu); qualquer outro número volta a N5. Christian : N5 → (1/6) → 5 → (1/6, tirar 6) → venceu; do estado 5, tirar **outro 5** mantém em 5 (o laço de 1/6), e o resto (4/6) volta a N5.

**Passo 2 — rolagens esperadas até vencer** (análise do primeiro passo : um **sistema linear**, P2 §2.4). Seja $E_s$ o número esperado de rolagens a partir do estado $s$ :
- Guilherme : $E_N = 1 + \frac16 E_a + \frac56 E_N$ e $E_a = 1 + \frac16 \cdot 0 + \frac56 E_N$. Da 1ª, $E_N = 6 + E_a$; na 2ª, $E_a = 1 + \frac56(6 + E_a) \Rightarrow E_a = 36$, $E_N = \mathbf{42}$.
- Christian : $E_N = 1 + \frac16 E_5 + \frac56 E_N$ e $E_5 = 1 + \frac16 E_5 + \frac46 E_N$. Da 1ª, $E_N = 6 + E_5$; na 2ª, $\frac56 E_5 = 1 + \frac46(6 + E_5) \Rightarrow E_5 = 30$, $E_N = \mathbf{36}$.

**Passo 3 — a probabilidade de cada um vencer.** Cada um, sozinho, vence com probabilidade 1 se jogar para sempre; a pergunta só faz sentido como **disputa** :
- **Cada um com o seu dado, jogando ao mesmo tempo** (o que os dois diagramas separados descrevem) : monta-se a cadeia do **par** de estados (4 estados transientes) e resolve-se o sistema de absorção. **Christian vence com 53,2%**, Guilherme com **45,4%** e há **1,3%** de empate (os dois completam na mesma rodada).
- **Os dois olhando a mesma sequência de um único dado** : do estado "acabou de sair 5", o próximo 5 dá a vitória a Guilherme e o 6 a Christian, com 1/6 cada : **50% para cada um**.

**Por que Christian leva vantagem no primeiro caso** : quando ele erra o 6 tirando um 5, **não perde o progresso** (fica em 5); quando Guilherme erra, só lhe resta voltar a N5. Por isso 36 contra 42 rolagens em média.

### 6. Letras A–F em fila

**Passo 1** — A e F têm uma vizinha (100%); B–E têm duas (50% cada). Na convenção do JB (coluna = origem) :
$$M = \begin{pmatrix} 0 & 0{,}5 & 0 & 0 & 0 & 0 \\ 1 & 0 & 0{,}5 & 0 & 0 & 0 \\ 0 & 0{,}5 & 0 & 0{,}5 & 0 & 0 \\ 0 & 0 & 0{,}5 & 0 & 0{,}5 & 0 \\ 0 & 0 & 0 & 0{,}5 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0{,}5 & 0 \end{pmatrix}$$
(Coluna A : vai 100% para B. Coluna B : 50% para A, 50% para C.)

### 7. Distribuição de longo prazo e letra mais visitada

**Passo 1 — iterar a partir de A** :

| saltos | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2 | 0,5 | 0 | 0,5 | 0 | 0 | 0 |
| 3 | 0 | 0,75 | 0 | 0,25 | 0 | 0 |
| 4 | 0,375 | 0 | 0,5 | 0 | 0,125 | 0 |
| 5 | 0 | 0,625 | 0 | 0,3125 | 0 | 0,0625 |

**Passo 2 — perceber o ciclo** (P2 §2.3, "Ressalva") : a cada salto a cadeia alterna entre {A, C, E} e {B, D, F}. $M^n s$ **nunca converge**, fica oscilando. É uma cadeia **periódica**.
**Passo 3 — o que converge é a fração do tempo** em cada letra. Resolvendo $(M - I)s = 0$ com soma 1 (ou fazendo a média de 10 000 saltos) : $s = (0{,}1;\ 0{,}2;\ 0{,}2;\ 0{,}2;\ 0{,}2;\ 0{,}1)$, proporcional ao **número de vizinhas** (1, 2, 2, 2, 2, 1).
**Resposta :** **B, C, D e E empatam como mais visitadas (20% cada)**; A e F ficam com 10%.

### 8. Vogais saltam duas posições com 2%

**Passo 1** — as vogais em A–F são **A** e **E**. "Duas posições adiante" : A → C existe; E → G **não existe** (fora da fila), então E não muda.
**Passo 2** — descontar os 2% do que já existia : de A, 98% para B e 2% para C. Só a **coluna A** muda :
$$\text{coluna A} = (0;\ 0{,}98;\ 0{,}02;\ 0;\ 0;\ 0)^T$$

### 9. Nova distribuição

**Passo 1** — $(M - I)s = 0$ com soma 1 : $s = \frac{1}{507}(50, 100, 102, 102, 102, 51) \approx (0{,}0986;\ 0{,}1972;\ 0{,}2012;\ 0{,}2012;\ 0{,}2012;\ 0{,}1006)$.
**Passo 2 — interpretar** : C, D e E passam um pouco à frente (20,1%) e B cai (19,7%), porque parte do fluxo que saía de A para B agora pula direto para C. A letra mais visitada **muda** de "B a E empatadas" para "**C, D e E empatadas**", mas a diferença é pequena.
**Bônus** : o salto A → C liga duas letras do **mesmo** grupo {A, C, E}, o que quebra a alternância. A cadeia deixa de ser periódica e agora $M^n s$ **converge** de verdade.

---
## Interpolação

> [!info] 📖 No guia
> - **P2 §3.1 Conceitos** : unicidade do polinômio, interpolar × extrapolar × ajustar.
> - **P2 §3.2 Newton — diferenças divididas** : a receita e o exemplo "Ana, Beto e Carol".
> - **P2 §1.1 Mínimos quadrados** e **P1 §4.6** : as equações normais da reta (ex. 6).

### 1. A parábola por $(2, 3)$, $(3, 5)$, $(5, 7)$

**Passo 1 — diferenças divididas** (P2 §3.2; denominador = $x$ das **pontas**) :

| $x$ | $y$ | ordem 1 | ordem 2 |
|---|---|---|---|
| 2 | **3** | $\frac{5 - 3}{3 - 2} = \mathbf{2}$ | $\frac{1 - 2}{5 - 2} = \mathbf{-\frac13}$ |
| 3 | 5 | $\frac{7 - 5}{5 - 3} = 1$ | |
| 5 | 7 | | |

**Passo 2 — montar** com o topo de cada coluna :
$$p(x) = 3 + 2(x - 2) - \frac13(x - 2)(x - 3) = -\frac13 x^2 + \frac{11}{3}x - 3$$
Conferência : $p(5) = -\frac{25}{3} + \frac{55}{3} - 3 = 7$ ✔.

**Passo 3 — os $x^*$ com $p(x^*) = 0$** : multiplicando por $-3$, $x^2 - 11x + 9 = 0$, logo
$$x^* = \frac{11 \pm \sqrt{121 - 36}}{2} = \frac{11 \pm \sqrt{85}}{2} \approx 0{,}8902 \ \text{ ou } \ 10{,}1098.$$
**Atenção** : as duas raízes estão **fora** do intervalo dos dados $[2, 5]$ — são **extrapolações** (P2 §3.1), e nada garante que os dados reais passem por zero ali.

### 2. Ana, Beto e Carol

**Passo 1 — Ana** $(1, 3, 5, 7)$ :

| $x$ | $y$ | ordem 1 | ordem 2 | ordem 3 |
|---|---|---|---|---|
| 1 | **2** | $\frac{5-2}{3-1} = \mathbf{\frac32}$ | $\frac{-\frac12 - \frac32}{5 - 1} = \mathbf{-\frac12}$ | $\frac{\frac58 - (-\frac12)}{7 - 1} = \mathbf{\frac{3}{16}}$ |
| 3 | 5 | $\frac{4-5}{5-3} = -\frac12$ | $\frac{2 - (-\frac12)}{7 - 3} = \frac58$ | |
| 5 | 4 | $\frac{8-4}{7-5} = 2$ | | |
| 7 | 8 | | | |

$$p_{Ana}(x) = 2 + \tfrac32(x-1) - \tfrac12(x-1)(x-3) + \tfrac{3}{16}(x-1)(x-3)(x-5)$$

**Passo 2 — Beto** $(7, 5, 3, 1)$ : topos $8;\ 2;\ \frac58;\ \frac{3}{16}$ →
$p_{Beto}(x) = 8 + 2(x-7) + \frac58(x-7)(x-5) + \frac{3}{16}(x-7)(x-5)(x-3)$.

**Passo 3 — Carol** $(5, 1, 7, 3)$ : ordem 1 : $\frac{2-4}{1-5} = \frac12$, $\frac{8-2}{7-1} = 1$, $\frac{5-8}{3-7} = \frac34$; ordem 2 : $\frac{1 - \frac12}{7 - 5} = \frac14$, $\frac{\frac34 - 1}{3 - 1} = -\frac18$; ordem 3 : $\frac{-\frac18 - \frac14}{3 - 5} = \frac{3}{16}$ →
$p_{Carol}(x) = 4 + \frac12(x-5) + \frac14(x-5)(x-1) + \frac{3}{16}(x-5)(x-1)(x-7)$.

**Passo 4 — expandir** os três :
$$p(x) = \frac{3x^3 - 35x^2 + 125x - 61}{16} = 0{,}1875x^3 - 2{,}1875x^2 + 7{,}8125x - 3{,}8125$$
**São o mesmo polinômio.**
**Passo 5 — explicar** (P2 §3.1 e §3.2) : 4 pontos com $x$ distintos têm **um único** polinômio de grau $\le 3$. A ordem muda só a **base** em que Newton escreve o polinômio (os fatores $(x - x_i)$), e por isso os coeficientes intermediários mudam. O coeficiente de **maior ordem** ($\frac{3}{16}$) é igual nos três : é a diferença dividida de **todos** os pontos, que não depende da ordem.

### 3. Aço chinês (1990–1996)

**Passo 1 — o teste** : com $t = \text{ano} - 1990$, interpole os 6 pontos de 1990–1995 (grau 5, Newton) e preveja 1996. Topos da tabela de diferenças divididas : $62{,}4;\ 5{,}3;\ 1{,}45;\ 0{,}0667;\ -0{,}2167;\ 0{,}0783$.
**Passo 2 — comparar modelos** :

| modelo (1990–1995) | previsão 1996 (real 107,2) | previsão 1997 |
|---|---|---|
| interpolação, grau 5 | **124,1** (erro 16%) | 189,8 |
| mínimos quadrados, grau 3 | 108,4 (erro 1%) | 104,5 |
| mínimos quadrados, grau 2 | 117,6 | 129,4 |
| reta | 114,2 | 123,2 |

**Passo 3 — interpretar** (P2 §3.1) : o polinômio de grau 5 passa **exatamente** pelos 6 pontos, mas fora deles **dispara** — extrapolar com grau alto é "algo que não queremos fazer". Os ajustes de grau baixo erram menos. Mesmo usando os 7 pontos (grau 6) para prever 1997, a previsão é **71,5**, uma queda brusca sem nenhum motivo nos dados. **Não dá para confiar** na interpolação para o futuro; o ajuste de grau 3 é o mais razoável. (Confira o valor real de 1997 na internet, como o enunciado pede.)

### 4. Ovos (2016–2021) → 2022

**Passo 1 — olhar os dados** : crescimento de $+215$ mil, $+294$ mil, $+235$ mil, $+125$ mil, $+45$ mil — a série está **desacelerando**.
**Passo 2 — modelos** ($t = \text{ano} - 2016$) :

| modelo | previsão 2022 (mil dúzias) |
|---|---|
| reta (mínimos quadrados) | 4 317 003 |
| parábola (mínimos quadrados) | 4 063 009 |
| grau 3 (mínimos quadrados) | 3 842 103 |
| interpolação, grau 5 | 4 090 042 |

**Passo 3 — escolher** : a reta ignora a desaceleração e superestima; o grau 3 já faz a curva **cair**, o que os dados não indicam. Uma previsão razoável fica em **≈ 4,06–4,09 milhões de mil dúzias** (parábola ou interpolação, que concordam). A diferença entre os modelos (de 3,8 a 4,3 milhões) é a medida de quão "perigosa" é a extrapolação. Confira o valor real no IBGE.

### 5. Camarão (estimar 2017, prever 2021)

**Passo 1 — 2017 é interno** : tirando 2017, sobram 7 pontos; o interpolador é de grau 6 ($t = \text{ano} - 2013$).

| modelo (sem 2017) | estimativa 2017 (real 41 078) | previsão 2021 |
|---|---|---|
| interpolação, grau 6 | **39 930** (erro 2,8%) | **200 478** |
| mínimos quadrados, grau 3 | 51 059 | 96 764 |
| mínimos quadrados, grau 2 | 54 540 | 68 253 |
| reta | 59 798 | 55 485 |

**Passo 2 — interpretar** : para **2017** (dentro dos dados) a interpolação foi a **melhor**, porque a série tem um "vale" em 2016–2017 que só o grau alto acompanha. Para **2021** (fora) o mesmo polinômio prevê 200 mil t, três vezes o maior valor já visto : absurdo. **Interpolar dentro, sim; extrapolar com grau alto, não** (P2 §3.1). Usando os 8 anos (grau 7), 2021 sai 120 118, ainda implausível. Confira no IBGE.

### 6. Mínimos quadrados no camarão : reta e grau 3

**Passo 1 — tabela de somas** (P1 §4.6), com $x = \text{ano} - 2013 = 0..7$ e $n = 8$ :
$$\textstyle\sum x = 28,\quad \sum x^2 = 140,\quad \sum y = 463\,976,\quad \sum xy = 1\,569\,272$$
**Passo 2 — equações normais da reta** $F(x) = ax + b$ :
$$\begin{cases} 140a + 28b = 1\,569\,272 \\ 28a + 8b = 463\,976 \end{cases}$$
**Passo 3 — resolver** : da 2ª, $b = 57\,997 - 3{,}5a$. Na 1ª : $140a + 28(57\,997 - 3{,}5a) = 1\,569\,272 \Rightarrow 42a = -54\,644 \Rightarrow a = -1301{,}05$; $b = 62\,550{,}67$.
$$F(x) = -1301{,}05\,x + 62\,550{,}67 \qquad F(8) = 52\,142 \text{ t em 2021}$$
**Passo 4 — grau 3** (mesma receita, sistema 4×4 com $\sum x^k$ até $k = 6$, P2 §1.1) :
$$G(x) = 632{,}75x^3 - 5329{,}37x^2 + 6898{,}17x + 65\,108{,}15 \qquad G(8) = 103\,180 \text{ t}$$
**Passo 5 — comparar** (P2 §1.3) : o grau 3 ajusta **melhor** o passado ($\sum\delta^2 = 1{,}6 \times 10^8$ contra $6{,}9 \times 10^8$ da reta), mas prevê 2021 em 103 mil t, bem acima de qualquer ano da série. A reta é a previsão sóbria. "Para extrapolar, prefira o modelo mais simples."

---
## Diferenciação automática

> [!info] 📖 No guia
> - **P2 §5.1** : os passos elementares $f_i$.
> - **P2 §5.2 Modo progressivo** : cada passo leva valor **e** gradiente (um vetor de 3 entradas aqui).
> - **P2 §5.3 Modo regressivo** : ida com valores, volta com **um** número por passo, começando em $\bar f_n = 1$, **somando** os ramos. A tabela do JB do que cada passo repassa.

### 1. $f(x, y, z) = 3x^2 y / z + x(y - z)$ em $(2, 3, 5)$

**(a) Decompor** — uma operação por passo (P2 §5.1) :

| passo | operação | valor em $(2, 3, 5)$ |
|---|---|---|
| $f_1$ | $x$ | 2 |
| $f_2$ | $y$ | 3 |
| $f_3$ | $z$ | 5 |
| $f_4$ | $f_1 \cdot f_1$ | 4 |
| $f_5$ | $3 \cdot f_4$ | 12 |
| $f_6$ | $f_5 \cdot f_2$ | 36 |
| $f_7$ | $f_6 / f_3$ | 7,2 |
| $f_8$ | $f_2 - f_3$ | −2 |
| $f_9$ | $f_1 \cdot f_8$ | −4 |
| $f_{10}$ | $f_7 + f_9$ | **3,2** |

**(b) $f(2, 3, 5) = 3{,}2$.**

**(c) Modo progressivo** (P2 §5.2) — cada passo carrega $\nabla f_i = (\partial/\partial x, \partial/\partial y, \partial/\partial z)$ :

| passo | regra | $\nabla f_i$ |
|---|---|---|
| $f_1 = x$ | entrada | $(1, 0, 0)$ |
| $f_2 = y$ | entrada | $(0, 1, 0)$ |
| $f_3 = z$ | entrada | $(0, 0, 1)$ |
| $f_4 = f_1 f_1$ | produto : $f_1 \nabla f_1 + f_1 \nabla f_1$ | $(4, 0, 0)$ |
| $f_5 = 3 f_4$ | constante × | $(12, 0, 0)$ |
| $f_6 = f_5 f_2$ | produto : $f_2 \nabla f_5 + f_5 \nabla f_2$ | $3(12,0,0) + 12(0,1,0) = (36, 12, 0)$ |
| $f_7 = f_6 / f_3$ | divisão : $(\nabla f_6 - f_7 \nabla f_3)/f_3$ | $((36, 12, 0) - 7{,}2(0,0,1))/5 = (7{,}2;\ 2{,}4;\ -1{,}44)$ |
| $f_8 = f_2 - f_3$ | diferença | $(0, 1, -1)$ |
| $f_9 = f_1 f_8$ | produto : $f_8 \nabla f_1 + f_1 \nabla f_8$ | $-2(1,0,0) + 2(0,1,-1) = (-2, 2, -2)$ |
| $f_{10} = f_7 + f_9$ | soma | $\mathbf{(5{,}2;\ 4{,}4;\ -3{,}44)}$ |

É o "vetor" que o enunciado avisa : cada passo carrega 3 números.

**(c) Modo regressivo** (P2 §5.3) — a ida já está na tabela (a); a volta leva **um** número por passo :
1. $\bar f_{10} = 1$ (o começo é **1**, não 0).
2. $f_{10} = f_7 + f_9$ : $\bar f_7 = 1$, $\bar f_9 = 1$.
3. $f_9 = f_1 f_8$ : $\bar f_1 \mathrel{+}= f_8 \bar f_9 = -2$; $\bar f_8 = f_1 \bar f_9 = 2$.
4. $f_8 = f_2 - f_3$ : $\bar f_2 \mathrel{+}= 2$; $\bar f_3 \mathrel{+}= -2$.
5. $f_7 = f_6 / f_3$ : $\bar f_6 = \bar f_7 / f_3 = 0{,}2$; $\bar f_3 \mathrel{+}= -\frac{f_7}{f_3}\bar f_7 = -1{,}44$.
6. $f_6 = f_5 f_2$ : $\bar f_5 = f_2 \bar f_6 = 0{,}6$; $\bar f_2 \mathrel{+}= f_5 \bar f_6 = 2{,}4$.
7. $f_5 = 3 f_4$ : $\bar f_4 = 3 \bar f_5 = 1{,}8$.
8. $f_4 = f_1 f_1$ : $\bar f_1 \mathrel{+}= 2 f_1 \bar f_4 = 7{,}2$.

**Somando os ramos** (cada entrada aparece nos dois termos de $f$) :
$$\frac{\partial f}{\partial x} = -2 + 7{,}2 = \mathbf{5{,}2}, \qquad \frac{\partial f}{\partial y} = 2 + 2{,}4 = \mathbf{4{,}4}, \qquad \frac{\partial f}{\partial z} = -2 - 1{,}44 = \mathbf{-3{,}44}$$

**Conferência analítica** (o "confira o resultado!!" do enunciado) :
$\partial_x f = \frac{6xy}{z} + (y - z) = 7{,}2 - 2$ ✔; $\partial_y f = \frac{3x^2}{z} + x = 2{,}4 + 2$ ✔; $\partial_z f = -\frac{3x^2 y}{z^2} - x = -1{,}44 - 2$ ✔.

> [!danger] Erro comum (P2 §5.3)
> Esquecer de **somar** as duas contribuições de cada entrada, ou errar o sinal da divisão no denominador ($-f_7/f_3$, não $+$).

---
## Sistemas dinâmicos

> [!info] 📖 No guia
> - **P2 §6 Sistemas dinâmicos** : a receita de Euler $y_{k+1} = y_k + \delta\,g(x_k, y_k)$, sistemas acoplados com os valores **antigos**, erro de 1ª ordem e "Euler injeta energia em oscilações".

### 1. $f(x) = \cos x$ reconstruída pela derivada

**(a) Valores exatos** com $\Delta x = 0{,}5$ : coluna "cos x" abaixo.
**(b) Euler** (P2 §6) : $f(x + \Delta x) \approx f(x) + f'(x)\Delta x$, com $f(0) = 1$ e $f' = -\sin$. Passo a passo : $f(0{,}5) \approx 1 + (-\sin 0) \cdot 0{,}5 = 1$; $f(1) \approx 1 + (-\sin 0{,}5) \cdot 0{,}5 = 0{,}7603$; …

| $x$ | 0 | 0,5 | 1 | 1,5 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|---|
| $\cos x$ | 1 | 0,8776 | 0,5403 | 0,0707 | −0,4161 | −0,9900 | −0,6536 | 0,2837 |
| Euler | 1 | 1 | 0,7603 | 0,3396 | −0,1592 | −0,9131 | −0,8082 | 0,0589 |

**(c) O gráfico** : Euler tem a **forma** da cossenoide, mas atrasada; o erro chega a 0,27. Com $\Delta x = 0{,}1$, o valor em 5 sai 0,2363 (erro 0,047, contra 0,225) : dividir o passo por 5 dividiu o erro por ≈ 5 — **1ª ordem** (P2 §6).
**(d)** Repita com outra função, por exemplo $f = e^x$ ($f' = e^x$) : a mesma conta subestima, porque a inclinação usada é sempre a do **início** do passo.
```python
import math
dx = 0.5; x = 0.0; aprox = 1.0
while x < 5 - 1e-9:
    aprox += -math.sin(x) * dx      # f(x+dx) ≈ f(x) + f'(x)·dx
    x += dx
    print(x, math.cos(x), aprox)
```

### 2. Decaimento radioativo

**Passo 1 — a EDO por trás de $N(t) = N_0 e^{-t/\tau}$** : derivando, $\frac{dN}{dt} = -\frac{N}{\tau}$. Então o passo de Euler é
$$N(t + \Delta t) \approx N(t) - \frac{N(t)}{\tau}\,\Delta t.$$

> [!danger] O enunciado tem um erro de digitação
> A lista escreve $N(t) - \tau N(t)\Delta t$. Com $\tau = 2$ e $\Delta t = 0{,}5$, isso dá $N \cdot (1 - 1) = 0$ já no 1º passo : todos os átomos somem. A fórmula certa tem $\frac{1}{\tau}$, como acima.

**Passo 2 — comparar** ($N_0 = 1000$, $\tau = 2$, $\Delta t = 0{,}5$) :

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| exato | 1000 | 606,53 | 367,88 | 223,13 | 135,34 | 82,08 |
| Euler | 1000 | 562,50 | 316,41 | 177,98 | 100,11 | 56,31 |

Euler **subestima** sempre : usa a inclinação do início do intervalo, que é a mais íngreme (a curva é convexa). Cada passo multiplica por $1 - \Delta t/\tau = 0{,}75$, enquanto o exato multiplica por $e^{-0{,}25} = 0{,}7788$.
```python
import math
N0, tau, dt, T = 1000, 2.0, 0.5, 5.0
N, t = N0, 0.0
while t <= T + 1e-9:
    print(t, N0 * math.exp(-t / tau), N)
    N = N - (N / tau) * dt
    t += dt
```

### 3. O pêndulo

**Passo 1 — Euler para um sistema** (P2 §6) : avance $\theta$ e $\omega$ **juntos**, ambos com os valores **antigos** :
$$\theta_{k+1} = \theta_k + \Delta t\,\omega_k, \qquad \omega_{k+1} = \omega_k - \Delta t\,\frac{g}{L}\sin\theta_k, \qquad x = L\sin\theta,\ \ y = L(1 - \cos\theta)$$
```python
import math
def pendulo(th, w, dt, T, L=1.0, g=9.8):
    t = 0.0
    while t <= T + 1e-9:
        print(t, th, w, L * math.sin(th), L * (1 - math.cos(th)))
        th, w = th + dt * w, w - dt * (g / L) * math.sin(th)   # os dois com os valores antigos
        t += dt
```
**Passo 2 — rodar** com $L = 1$, $g = 9{,}8$, $\theta_0 = 0{,}3$ rad, $\omega_0 = 0$, $\Delta t = 0{,}05$ :

| $t$ | $\theta$ | $\omega$ | $x$ | $y$ |
|---|---|---|---|---|
| 0,0 | 0,3000 | 0,0000 | 0,2955 | 0,0447 |
| 0,2 | 0,2567 | −0,5656 | 0,2539 | 0,0328 |
| 0,4 | 0,1091 | −0,9706 | 0,1089 | 0,0059 |
| 0,6 | −0,0962 | −1,0370 | −0,0960 | 0,0046 |
| 0,8 | −0,2845 | −0,7034 | −0,2807 | 0,0402 |
| 1,0 | −0,3808 | −0,0683 | −0,3717 | 0,0716 |

**Passo 3 — o que se vê** : no primeiro segundo o pêndulo oscila de $+0{,}3$ para $-0{,}38$ rad. Já aí a amplitude **cresceu** (devia voltar a 0,3) : o Euler explícito **injeta energia** (P2 §6). Rodando mais tempo, a amplitude passa de 1 rad em $t \approx 5{,}2$ s e de $\pi$ em $t \approx 12{,}8$ s — o pêndulo simulado começa a **dar voltas completas**, o que o real nunca faria. Com $\Delta t$ menor demora mais, mas acontece; por isso a mecânica usa métodos simplécticos (Verlet, Yoshida, P2 §6).

---
> [!tldr] TL;DR — o que a lista ensina
> - **Ponto flutuante** : o laço do epsilon termina em $2^{-52}$ após 53 divisões (= bits da mantissa). Subtrair números quase iguais destrói dígitos : reescreva ($(x-1)^3$, conjugado, $1/meuexp(-x)$).
> - **Equações** : $f(1/x)$ traz as raízes de fora para dentro; bissecção acha **uma** raiz e exige troca de sinal; `metodo` é Horner ($p$) e Horner duplo ($p'$); Descartes + lacuna dizem quantas raízes procurar; cota justa = chute bom; deflação acumula erro (polir no original ou usar Aberth).
> - **Sistemas lineares** : modelar como "entra = sai"; Jacobi/Seidel convergem mesmo sem dominância (aqui 58 × 21 iterações); LU guarda os multiplicadores; misturas são sensíveis a erro de medição.
> - **Markov** (JB : colunas somam 1) : diagonal = 1 − saídas; estacionário por $(M - I)s = 0$ + soma 1; cadeia periódica (letras) não converge, mas a fração de tempo sim.
> - **Interpolação** : polinômio único, a ordem só muda a base; interpolar dentro funciona, extrapolar com grau alto explode; para prever, reta ou grau baixo.
> - **Dif. automática** : $\nabla f(2, 3, 5) = (5{,}2;\ 4{,}4;\ -3{,}44)$, somando os dois ramos de cada entrada.
> - **Euler** : 1ª ordem, subestima no decaimento e injeta energia no pêndulo; a fórmula do decaimento no enunciado tem $\tau$ no lugar de $1/\tau$.
