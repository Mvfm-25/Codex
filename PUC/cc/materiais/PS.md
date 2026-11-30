# Construção de Compiladores — PS (30/11)
## Revisão integrada : Léxico · Descendente · Ascendente · TDS & Semântica · Geração de Código
[← P3](./P3.md) · [Materiais por Prova](./materiais-index.md) · [P1](./P1.md) · [P2](./P2.md)
---
### O que cai
A **PS** (e a **G2, 07/12**) cobre **todo** o conteúdo do semestre. Este guia **não repete** os guias de prova : ele junta tudo num mapa só, mostra as ideias que voltam em mais de uma parte da matéria e traz **atividades novas que misturam os tópicos**. Para a explicação completa de cada técnica, siga os links para [P1](./P1.md), [P2](./P2.md) e [P3](./P3.md).

| Bloco | Conteúdo | Guia | Notas | Prova-exemplo |
|---|---|---|---|---|
| P1 | Revisão LF, léxico (ER, AFD, **JFlex**), ASDR, First/Follow, **LL(1)**, erros | [P1](./P1.md) | [Aula01](../aula01.md) – [Aula08](../aula08.md) | [P1 2014/1](<../atividades/compil_p1_141 (1).pdf>) |
| P2 | **LR(0)/SLR/CLR/LALR**, BYACC/J, **TDS**, tabela de símbolos, escopos, tipos | [P2](./P2.md) | [Aula13](../aula13.md) – [Aula21](../aula21.md) | [P2 2023/1](../provas/p2/compil_p2_2023-1.pdf) |
| P3 | RI, ambiente de execução, **máquina de pilha**, controle, **registro de ativação**, x86, **semântica OO** | [P3](./P3.md) | [Aula22](../aula22.md) – [Aula25](../aula25.md) | [P3 2024/2](../provas/p3/compil_p3_2024-2.pdf) |

> **O formato esperado** : não há PS antiga no material, então espere questões **no estilo das três provas-exemplo** — JFlex (seção de regras) + ASDR com mensagens de erro, tabela CLR com reconhecimento passo a passo, YACC com ações na tabela de símbolos, ações BYACC/J que geram código de pilha e registro de ativação. Os algoritmos de CLR e a tabela de instruções da máquina de pilha vieram **anexos** nas provas anteriores.
>
> Para aprofundar a parte semântica : [Resumo — Análise Semântica](../IA/resumo-analise-semantica.md) · [Simulado](../IA/simulado-analise-semantica.md) · [Adições IA](../IA/adicoes.md).

---
## 1. O compilador inteiro numa página
Um compilador é uma **sequência de tradutores**, e cada fase só resolve o problema que a anterior não conseguia resolver ([Aula01](../aula01.md), [P1 §1](./P1.md#1-o-que-um-compilador-faz)). Entender **o que cada fase não sabe** é o que permite responder "esse erro é léxico, sintático ou semântico?", uma pergunta que volta em todas as provas-exemplo.

- O **léxico** vê só caracteres. Ele sabe que `x1` é um identificador, mas não sabe se `x1` foi declarado nem se está no lugar certo.
- O **sintático** vê só tokens. Ele sabe que `IDENT ATRIB IDENT MAIS NUM` é uma atribuição bem formada, mas não sabe de que **tipo** é cada `IDENT`. A gramática é livre de contexto, e "foi declarado antes?" é uma pergunta **de contexto**.
- O **semântico** usa a **tabela de símbolos** para responder essas perguntas de contexto (declarado? redeclarado? tipos compatíveis?).
- A **geração** só roda sobre programas válidos. Ela não procura erros, só escolhe as instruções.

O diagrama abaixo segue a linha `x := a + 1` pelas cinco etapas, com o erro típico de cada fase à direita :

![[cc-ps-pipeline.excalidraw]]

> **Receita para classificar um erro.** 1) Algum caractere não casa com nenhuma regra do `.flex`? → **léxico**. 2) Os tokens não formam uma sentença da gramática (falta `;`, sobra `)`)? → **sintático**. 3) A frase é gramatical, mas depende de uma declaração ou de um tipo (não declarado, redeclarado, `int := string`)? → **semântico**. 4) Só aparece quando o programa roda (divisão por zero, índice fora do arranjo)? → **execução**, não é do compilador.

| Fase | Formalismo | Reconhecedor / ferramenta | Erro típico | Questão típica | Onde estudar |
|---|---|---|---|---|---|
| Léxica | ER, gramática regular | AFD · **JFlex** | caractere inválido, string sem fechar | escrever a seção `%%` de regras | [P1 §3](./P1.md#3-análise-léxica--passo-a-passo) |
| Sintática descendente | GLC **LL(1)** | **ASDR** (um método por NT) | "X esperado, encontrado Y" | transformar a gramática, ASDR, "que erro aparece e em qual método" | [P1 §4](./P1.md#4-análise-sintática-descendente--passo-a-passo) |
| Sintática ascendente | GLC LR | tabela Action/GoTo · **BYACC/J** | célula vazia | itens CLR, tabela, reconhecimento | [P2 §2–4](./P2.md#2-itens-lr0-closure--goto--passo-a-passo) |
| Semântica | gramática de atributos + **TS** | ações semânticas | não declarado, redeclarado, tipos | YACC com ações na TS ; achar os erros | [P2 §5–6](./P2.md#5-tradução-dirigida-por-sintaxe--passo-a-passo), [P3 §7](./P3.md#7-verificação-semântica-oo-cai-na-p3) |
| Geração de código | esquemas de tradução | máquina de pilha · x86 | — | ações BYACC/J para um comando novo ; quadro | [P3 §3–6](./P3.md#3-a-máquina-de-pilha) |

---
## 2. As ideias que voltam (e o que cada uma significa em cada parte)
Estas conexões são as que mais ajudam numa prova que cobre tudo : a mesma ferramenta resolve problemas de partes diferentes da matéria.

### 2.1 Fatoração — três vezes
**O problema comum :** o analisador precisa tomar uma decisão **antes** de ter visto o suficiente da entrada para distinguir as alternativas. Fatorar é adiar a decisão : o prefixo comum vira uma parte só, e a escolha passa para depois dele, quando o próximo token já distingue os casos.

| Onde | O problema | A solução |
|---|---|---|
| **LL(1)** ([P1 §4.6](./P1.md#46-as-duas-cirurgias)) | `A → α β1 \| α β2` : com 1 token não dá para escolher | `A → α A'` ; `A' → β1 \| β2` |
| **Ação no meio da regra** ([P3 §4.3](./P3.md#43-comandos-de-controle)) | `IF exp THEN {A} cmd` e `IF exp THEN {A} cmd ELSE cmd` viram `$$1`/`$$2` vazios → **reduce/reduce** | `restoIf : ELSE cmd \| ε` |
| **Chamada de função** ([P3 §6](./P3.md#6-exemplo-resolvido--questão-4-da-p3-20242-registro-de-ativação)) | `IDENT '(' ')'` e `IDENT '(' ListaExp ')'` com a mesma ação no meio | `ArgsOpt : ListaExp \| ε` |

> **Regra geral** : quando duas produções compartilham um prefixo **e há uma decisão a tomar dentro desse prefixo** (qual alternativa, qual ação executar), fatore.

**Por que o LR precisa de fatoração no 2º e no 3º caso, se ele aceita prefixo comum?** Sem ações, o LR não decide nada no prefixo : ele empilha `IF exp THEN` e só escolhe a produção no reduce. Uma ação no meio da regra, porém, é traduzida pelo BYACC/J como um NT vazio (`$$1 : ε { A }`), e esse NT precisa ser **reduzido** logo depois do `THEN`. Com duas produções, há dois NTs vazios diferentes (`$$1` e `$$2`) disputando a mesma posição com o mesmo lookahead : **reduce/reduce**. Fatorando, sobra uma ação só, e o conflito some.

**Exemplo executado (LL(1)).** `Cmd → id := Exp | id ( Args )`. Com `la = id`, o ASDR não sabe qual método seguir. Fatorado :
```code
Cmd   → id RestoC
RestoC → := Exp | ( Args )
```
Agora `cmd()` consome `id` e `restoC()` decide pelo próximo token : `:=` ou `(`. As duas alternativas de `RestoC` têm First disjuntos, então a tabela LL(1) não tem conflito.

### 2.2 Recursão à esquerda × à direita
- **ASDR** : recursão à esquerda **entra em loop** → é obrigatório eliminar (`A → β A'`, `A' → α A' | ε`), ou escrever como laço `while`. O motivo é mecânico : `e()` começaria chamando `e()` sem consumir nenhum token, e a pilha de chamadas estoura.
- **LR / BYACC/J** : aceita as duas, e a **esquerda é preferível** — reduz a cada elemento, a pilha não cresce ([Aula16](../aula16.md)). Com recursão à direita, todos os elementos ficam empilhados até o fim da lista (é o que §3, passo 4, mostra : os `r1` só acontecem no `$`).
- **Associatividade** : a recursão define a árvore. `E → E - T` dá `(a-b)-c`. Ao eliminar a recursão para o ASDR, a associatividade **se perde na árvore** e tem de ser recuperada na tradução (laço que acumula da esquerda para a direita).

**Exemplo executado — por que isso importa.** `10 - 4 - 3` deveria valer $(10 - 4) - 3 = 3$.

| Implementação | Conta feita | Resultado |
|---|---|---|
| `E → E - T` no BYACC/J : `{ $$ = $1 - $3; }` | reduz `10 - 4` primeiro (recursão à esquerda = árvore à esquerda) | **3** ✔ |
| `E → T E'`, `E' → - T E' \| ε`, traduzida "ao pé da letra" : `return t() - eLinha()` | a árvore é à direita : $10 - (4 - 3)$ | **9** ✘ |
| a mesma gramática como laço : `v = t(); while (la == MENOS) { scan(); v = v - t(); }` | acumula da esquerda para a direita | **3** ✔ |

```java
int e() {                       // E → T { - T }   (o while substitui E')
    int v = t();
    while (la == MENOS) { scan(); v = v - t(); }
    return v;
}
```
> **Erro comum :** transformar a gramática corretamente para o ASDR e esquecer que a árvore mudou de forma. A gramática transformada reconhece **a mesma linguagem**, mas, se a tradução seguir a árvore nova, o resultado muda. A saída é o laço, ou passar o valor acumulado como **herdado** (parâmetro) para `eLinha(int acum)` (§2.5).

### 2.3 Dangling else — quatro vezes
| Visão | O que acontece |
|---|---|
| Gramática ([P1 §2.3](./P1.md#23-derivação-árvore--ambiguidade)) | **ambígua** : duas árvores para `if a then if b then x else y` |
| LL(1) ([P1 §4.7](./P1.md#47-dangling-else)) | `First(else Cmd) ∩ Follow(RestoIf) = {else}` → conflito ; o ASDR testa `else` primeiro e casa com o if **mais próximo** |
| LR ([P2 B3](./P2.md#7-atividades-de-preparo-novas)) | conflito **shift/reduce** no estado com `S → i S •` e `S → i S • e S` |
| BYACC/J | escolhe **shift** = if mais próximo ; silencia com `%nonassoc IFX` / `%nonassoc ELSE` e `%prec IFX` |

**É o mesmo fenômeno visto de quatro lugares.** A causa é sempre a **ambiguidade** da gramática : há duas árvores para a mesma frase. Cada técnica a enxerga do seu jeito — o LL(1) como uma célula da tabela com duas produções, o LR como um estado com shift e reduce na mesma coluna — e todas resolvem da mesma forma, ligando o `else` ao `if` **mais próximo**. Repare que a árvore (1) do diagrama é exatamente o que um **shift** produz : o `else` é empilhado enquanto o `if b` ainda está aberto.

![[cc-ps-dangling-else.excalidraw]]

**Receita para responder "há conflito? qual? como resolver?" :**
1. Ache **duas árvores** para uma frase curta : é a prova de que a gramática é ambígua ([P1 §2.3](./P1.md#23-derivação-árvore--ambiguidade)).
2. LL(1) : calcule `First` da alternativa com `else` e `Follow` do NT anulável. A interseção não vazia é o conflito.
3. LR : ache o estado que tem um item completo (`… S •`) e um item com o ponto antes de `else`. Shift em `else` e reduce em `Follow(S) ∋ else` caem na mesma célula.
4. Resolução : a convenção (if mais próximo) já é o comportamento padrão dos dois analisadores. No BYACC/J, as precedências só **silenciam o aviso**, sem mudar a escolha. Reescrever a gramática sem ambiguidade (`CmdCasado` / `CmdNaoCasado`) também resolve, mas é bem mais trabalhoso.

### 2.4 Três pilhas diferentes
| Pilha | Existe quando | Contém | Quem empilha |
|---|---|---|---|
| **Pilha do analisador** (ASDR : pilha de chamadas ; LR : estados) | compilação | estados `0 E 1 + 5…` / métodos ativos | shift / chamada de método |
| **Pilha semântica** (`$$`, `$1`, `pRot`) | compilação | atributos : valores, tipos, base de rótulo | reduce + ações |
| **Pilha de execução** (máquina-alvo) | execução | operandos, parâmetros, locais, retorno, BP | instruções geradas (`LDC`, `JSR`, `AMEM`…) |

A confusão mais comum da prova inteira é misturar essas pilhas. O diagrama mostra as três para a mesma linha `x := a + 1`. As duas primeiras andam **juntas** no BYACC/J : cada posição da pilha de estados tem, na mesma altura, o atributo do símbolo (`$1`, `$2`…). Quando o parser reduz `exp → exp + termo`, tira 3 posições das duas, calcula `$$` e gera o `ADD`. A terceira só existe **depois**, quando o código gerado roda, e o que ela contém (4, depois 4 e 1, depois 5) nunca passou pelo compilador.

![[cc-ps-tres-pilhas.excalidraw]]

**Teste rápido para saber de qual pilha se fala :** pergunte "isso acontece **uma vez por ocorrência no texto** ou **uma vez por execução**?". Um `while` que dá 10 voltas tem um shift do `WHILE` e um `pRot.push` (texto) e dez execuções do corpo, que empilham operandos na pilha de execução. Uma função recursiva aparece **uma vez** na pilha do analisador (quando é compilada) e **várias vezes** na pilha de execução (um quadro por ativação, como em S8).

Detalhes em [P3 — pilha semântica × pilha de execução](./P3.md#43-comandos-de-controle).

### 2.5 Sintetizado × herdado, em cada tipo de analisador
| | Sintetizado (sobe) | Herdado (desce / vem da esquerda) |
|---|---|---|
| **ASDR** | **valor de retorno** do método | **parâmetro** do método |
| **LR / BYACC/J** | `$$ = f($1, $2…)` no reduce — natural | truques : **`$0`** (o que está abaixo na pilha) ou **variável global** (`tipoAtual`) |
| Classe de SDD | **S-atribuída** → pós-ordem → LR | **L-atribuída** → uma passada esquerda→direita → ASDR |

**De onde vem essa tabela.** Um atributo **sintetizado** do pai depende só dos filhos. No LR, o reduce acontece exatamente quando todos os filhos já foram reconhecidos (pós-ordem), e seus atributos estão em `$1…$n` : é o encaixe natural. Um atributo **herdado** depende do pai ou dos irmãos à **esquerda**, ou seja, de informação que existe **antes** de o filho ser analisado. No ASDR, isso é exatamente o que um **parâmetro** é : o chamador já sabe o valor quando chama o método do filho. No LR, o pai ainda não foi reduzido quando o filho é, então é preciso "olhar para baixo na pilha" (`$0`) ou guardar numa global.

**Exemplo executado — declarações `float x, y` ([P2 §5.3](./P2.md#53-exemplo--herdado-declarações)) nos dois estilos :**
```java
// ASDR : o tipo DESCE como parâmetro
void decl() { Tipo t = tipo(); listaId(t); }
void listaId(Tipo t) { umId(t); while (la == VIRG) { scan(); umId(t); } }
void umId(Tipo t)    { String nome = lexema(); verifica(ID); ts.insere(nome, t); }
```
```code
// BYACC/J : o tipo fica numa global (ou em $0)
decl     : tipo { tipoAtual = (Tipo) $1.obj; } listaId ;
listaId  : listaId ',' ID   { ts.insere($3.sval, tipoAtual); }
         | ID               { ts.insere($1.sval, tipoAtual); } ;
```
Nos dois, cada `ID` recebe `float`. A diferença é só **por onde** o herdado viaja. O S5 aplica a mesma ideia a tipos de arranjo.

### 2.6 A tabela de símbolos atravessa tudo
- **Léxico** : pode inserir o lexema (ou só devolver `yytext()` em `sval`).
- **Semântica** : `insere`, `buscaLocal` (**redeclaração**), `busca` (**uso**), `abreEscopo`/`fechaEscopo` ([P2 §6.2](./P2.md#62-tabela-de-símbolos)).
- **Geração** : a **classe** do símbolo decide o código — global `LDA _x`, local `LDO +k`, parâmetro valor `LDO −k`, parâmetro `var` `LDO −k LDI` ([P3 §4.4](./P3.md#44-subprogramas)).

**Exemplo executado — um programa, três momentos da TS.**
```code
int x;                         // global
void p(int a) {                // abreEscopo
    double x;                  // buscaLocal(x) = null no escopo de p → insere (oculta a global)
    x = a + 1;                 // busca(x) → a LOCAL double ; busca(a) → PARAM int
}                              // fechaEscopo : some a, some o x double
x = 2;                         // busca(x) → a GLOBAL int
```

| Ponto | Escopos na pilha da TS (topo à direita) | `busca(x)` devolve | Código gerado para ler `x` |
|---|---|---|---|
| antes de `p` | `{x : int, global}` | global `int` | `LDA _x` |
| dentro de `p` | `{x : int} · {a : int, param ; x : double, local}` | local `double` | `LDO +1` |
| depois de `p` | `{x : int, p : proc}` | global `int` | `LDA _x` |

A mesma TS respondeu três perguntas diferentes : "posso declarar?" (`buscaLocal`), "quem é esse nome?" (`busca`) e "como eu o acesso?" (a **classe** e o **deslocamento** guardados na entrada). Dentro de `p`, `x = a + 1` também exige uma conversão : `a` é `int` e `x` é `double`, o alargamento permitido de [P2 §6.4](./P2.md#64-tipos).

### 2.7 Comparações curtas que caem em V/F
| Par | Diferença |
|---|---|
| LL(1) × LR(1) | todo LL(1) é LR(1) ; LR aceita recursão à esquerda e mais gramáticas |
| LR(0) × SLR(1) | reduce em **todas** as colunas × só em `Follow(A)` |
| SLR × CLR | `Follow` global × lookahead **por item** (`[A → α•, a]`) |
| CLR × LALR | LALR funde estados de **mesmo núcleo** ; menos estados ; pode criar **reduce/reduce**, nunca shift/reduce novo |
| ER × AFD | a ER **descreve**, o AFD **reconhece** ; são equivalentes |
| AFD × autômato de pilha | AFD não conta (`aⁿbⁿ`, parênteses) ; precisa de pilha → GLC |
| Escopo × tempo de vida | onde o nome é visível no **texto** × quando a variável **existe** na execução |
| Estático × dinâmico (escopo) | declaração textualmente mais próxima × ativação mais recente |
| Valor × referência | chamador empilha o **conteúdo** (`LDA _a`) × o **endereço** (`LDC _a`) |
| Link dinâmico × estático | quadro do **chamador** × quadro do procedimento que **contém** o atual no texto |
| Validade × correção | o verificador aceita programas "bem formados", não garante que façam o certo |

> **Como usar a tabela num V/F.** A afirmação errada quase sempre **troca os lados** de um par : diz que o SLR reduz em todas as colunas (é o LR(0)), que `busca` detecta redeclaração (é `buscaLocal`), que o LALR cria shift/reduce (cria reduce/reduce). Ao ler um item, identifique **qual par** ele toca e confira de que lado está cada palavra. O S1 é todo construído assim.

---
## 3. Um exemplo que passa por todas as fases
Linguagem : **parênteses balanceados**, e queremos calcular a **profundidade máxima** de aninhamento.
```code
S → ( S ) S | ε
```

**Passo 1 — Léxico (JFlex).** Terminais : `(`, `)`.
```code
%%
"("          { return ABRE; }
")"          { return FECHA; }
[ \t\r\n]+   { }
.            { System.err.println("Erro léxico: " + yytext()); }
```

Por que a cadeia passa por todas as técnicas : a linguagem $\{(^n)^n\}$ e suas combinações **não é regular** (um AFD não conta parênteses, §2.7), então o léxico só separa os símbolos e quem verifica o balanceamento é o sintático. A profundidade é um atributo **sintetizado**, então a mesma SDD serve para ASDR e para LR.

**Passo 2 — LL(1)?** `First(S) = {(, ε}` · `Follow(S) = {), $}` (o `)` vem de `( S )`; o `$` porque `S` é inicial e o último `S` herda `Follow(S)`). As alternativas : `First(( S ) S) = {(}` e a vazia, com `{(} ∩ Follow(S) = ∅` → **é LL(1)**.

A tabela LL(1) que sai daí ([P1 §4.5](./P1.md#45-propriedade-ll1--o-teste)) : a produção não vazia vai na coluna de seu First, e a vazia nas colunas de `Follow(S)`.

| | `(` | `)` | `$` |
|---|---|---|---|
| **S** | `S → ( S ) S` | `S → ε` | `S → ε` |

Uma produção por célula : sem conflito. Qualquer outro símbolo (não há outros aqui) seria uma célula vazia, ou seja, erro.

**Passo 3 — ASDR com tradução (S.prof sintetizado = retorno do método).**
SDD : `S → ( S1 ) S2 { S.prof = max(S1.prof + 1, S2.prof) }` · `S → ε { S.prof = 0 }`.
```java
int s() {
    if (la == ABRE) {
        scan();
        int p1 = s();
        verifica(FECHA);
        int p2 = s();
        return Math.max(p1 + 1, p2);
    } else if (la == FECHA || la == EOF) {
        return 0;                                  // ε : só se la ∈ Follow(S)
    } else { msgErro("( ou ) esperado", linha()); return 0; }
}
```
Cada linha do método é uma célula da tabela : o `if (la == ABRE)` é a coluna `(`, e o `else if` testa exatamente `Follow(S)`, as colunas da produção vazia.

**Rastreando `( ( ) )`** — cada nível de indentação é uma chamada de `s()` ativa (a pilha de chamadas faz o papel da pilha do autômato) :
```code
s()  la=(  → scan                                   ← nível 1
  s()  la=(  → scan                                 ← nível 2
    s()  la=)  ∈ Follow → return 0                  p1 do nível 2 = 0
  verifica(FECHA) ✔
    s()  la=)  ∈ Follow → return 0                  p2 do nível 2 = 0
  return max(0+1, 0) = 1                            p1 do nível 1 = 1
verifica(FECHA) ✔
  s()  la=EOF ∈ Follow → return 0                   p2 do nível 1 = 0
return max(1+1, 0) = 2                              ✔ profundidade 2
```
Com a entrada errada `( (` , o terceiro `s()` vê `EOF` e devolve 0, mas o `verifica(FECHA)` do nível 2 encontra `EOF` : a mensagem é **"`)` esperado"**, emitida dentro de `s()`.
**Passo 4 — SLR (a mesma gramática, de baixo para cima).**
```code
I0: S'→•S   S→•(S)S   S→•          I3: S→(S•)S
I1: S'→S•                          I4: S→(S)•S   S→•(S)S   S→•
I2: S→(•S)S   S→•(S)S   S→•        I5: S→(S)S•
```
**Como os estados saem ([P2 §2](./P2.md#2-itens-lr0-closure--goto--passo-a-passo)) :** sempre que o ponto fica **antes de `S`** (em I0, I2 e I4), a closure acrescenta as duas produções de `S` com o ponto no início, `S→•(S)S` e `S→•`. O item `S→•` já é um item **completo** (não há nada depois do ponto), então esses três estados têm uma redução `r2`. No SLR, ela vai só nas colunas de `Follow(S) = {), $}`, e por isso não colide com o `s2` da coluna `(`. No LR(0), `r2` iria em **todas** as colunas, inclusive `(`, e haveria conflito shift/reduce : esta gramática é SLR(1), mas **não** LR(0).
| | ( | ) | $ | S |
|---|---|---|---|---|
| 0 | s2 | r2 | r2 | 1 |
| 1 | | | acc | |
| 2 | s2 | r2 | r2 | 3 |
| 3 | | s4 | | |
| 4 | s2 | r2 | r2 | 5 |
| 5 | | r1 | r1 | |

Produções : 1 `S → (S)S` · 2 `S → ε`. Reconhecendo `( ) ( )` :

| Pilha | Entrada | Ação |
|---|---|---|
| 0 | ()()$ | s2 |
| 0 ( 2 | )()$ | r2 `S→ε` ; goto(2,S)=3 |
| 0 ( 2 S 3 | )()$ | s4 |
| 0 ( 2 S 3 ) 4 | ()$ | s2 |
| 0 ( 2 S 3 ) 4 ( 2 | )$ | r2 ; goto(2,S)=3 |
| 0 ( 2 S 3 ) 4 ( 2 S 3 | )$ | s4 |
| 0 ( 2 S 3 ) 4 ( 2 S 3 ) 4 | $ | r2 ; goto(4,S)=5 |
| 0 ( 2 S 3 ) 4 ( 2 S 3 ) 4 S 5 | $ | r1 ; goto(4,S)=5 |
| 0 ( 2 S 3 ) 4 S 5 | $ | r1 ; goto(0,S)=1 |
| 0 S 1 | $ | **accept** |

Note que a recursão **à direita** (`… ) S`) faz a pilha crescer até o fim : as reduções `r1` só acontecem no `$`.

**Passo 5 — a mesma SDD em BYACC/J** (S-atribuída → cada reduce calcula `$$`) :
```code
%token ABRE FECHA
%%
prog : s                 { System.out.println("profundidade = " + $1.ival); } ;
s    : ABRE s FECHA s    { $$ = new ParserVal(Math.max($2.ival + 1, $4.ival)); }
     | /* vazio */       { $$ = new ParserVal(0); }
     ;
```
Para `(()) ()` : o `()` interno dá `max(0+1, 0) = 1` ; o externo `max(1+1, prof("()")=1) = 2` → imprime **2**.

**Passo 6 — Semântica e código?** Aqui não há nomes nem tipos (a TS fica vazia), e o "código" seria só o valor calculado. É o contraste útil : a **semântica** entra quando há declarações (P2) e a **geração** quando há comandos que executam (P3) — as atividades S5–S8 tratam disso.

---
## 4. Atividades de preparo (novas, misturando tópicos)
> Tente sem olhar ; o gabarito está na seção 5. Use a tabela de instruções da [P3 §3](./P3.md#3-a-máquina-de-pilha).

**S1 — V/F justificado (todo o semestre).**
a) Um AFD consegue reconhecer `{ aⁿbⁿ | n ≥ 0 }`.
b) Nenhuma gramática ambígua é LL(1).
c) Para usar o BYACC/J é preciso eliminar a recursão à esquerda.
d) No SLR(1), a redução `A → α •` é colocada em todas as colunas de terminais.
e) Um analisador LR consegue avaliar uma SDD S-atribuída sem construir a árvore.
f) Para detectar redeclaração, usa-se `busca` (do escopo atual até o global).
g) Com escopo estático, a ligação de um uso à sua declaração é conhecida em tempo de compilação.
h) No executável, o rótulo `R003` ocupa uma palavra de memória.
i) Na passagem por valor, o chamado lê o parâmetro com `LDO −k · LDI`.
j) Fundir estados CLR em LALR nunca cria conflitos.

**S2 — JFlex e casamento mais longo.** Uma linguagem estilo Pascal tem as palavras reservadas `while` e `do`, os operadores `:=`, `:`, `<`, `<=`, `<>`, identificadores (letra seguida de letras/dígitos), inteiros, e comentários `{ … }` (sem aninhamento).
a) Escreva a seção de regras.
b) Que tokens saem de `whiled:=x<>1{fim}do` ? Justifique cada decisão com as duas regras do JFlex.

**S3 — Da gramática ao ASDR e ao LR.** Lista de expressões com chamadas :
```code
L → L , E | E
E → id | id ( L )
```
a) Por que não é LL(1)? Transforme-a e calcule First/Follow da nova gramática.
b) Escreva os métodos do ASDR.
c) Construa a tabela **SLR** da gramática **original** e reconheça `id ( id , id )`.
d) Para a entrada errada `id ( , id )` : que mensagem o ASDR dá, e em qual método? Onde o LR detecta o erro?

**S4 — CLR × LALR.**
```code
S → a A d | b B d | a B e | b A e
A → c
B → c
```
a) Construa os estados CLR(1) e a tabela. Há conflito?
b) Reconheça `a c e`.
c) Quais estados o LALR funde? O que acontece? Que mensagem o BYACC/J daria?

**S5 — SDD com herdado (tipos de arranjo).**
```code
T → B C
B → int | float
C → [ num ] C | ε
```
Escreva uma SDD que calcule `T.t` (expressão de tipo), com `int [2][3]` resultando em `array(2, array(3, integer))`. Classifique cada atributo (sintetizado/herdado) e a SDD (S/L-atribuída). Desenhe a árvore anotada de `int [2][3]`.

**S6 — Semântica + código de uma chamada.** Na linguagem da P3, funções são declaradas com `Tipo IDENT ( ListaParam )`. Escreva as ações BYACC/J para a **chamada** `Exp : IDENT '(' ArgsOpt ')'` que :
a) verifiquem que `IDENT` existe e é **função**, que o **número** de argumentos bate e que cada argumento tem tipo **compatível** (`int ≤ double`) com o parâmetro;
b) gerem o código da chamada na máquina de pilha (espaço do resultado, argumentos, salto, liberação).
c) Diga qual o tipo de `Exp` quando há erro e por quê.

**S7 — Comando novo : `repeat C until E`.** (executa `C`, repete enquanto `E` for **falso**)
a) Esquema de código e ações BYACC/J (com `pRot`/`proxRot`). Quantos rótulos são necessários?
b) Gere o código de `repeat s := s + i; i := i - 1 until i = 0` e diga `s` e `i` finais com `s = 0`, `i = 3`. Qual a altura máxima da pilha?

**S8 — Recursão e registro de ativação.**
```code
function fat(n : integer) : integer;
begin
  if n > 1 then fat := n * fat(n - 1)
           else fat := 1
end;
...
r := fat(k)
```
a) Gere o código da função e da chamada (`k`, `r` globais), usando `BP−(n+2)` para o resultado.
b) Com `k = 3` : quantos registros de ativação existem ao mesmo tempo no ponto mais fundo? Desenhe a pilha nesse momento. Por que `fat` não pode guardar `n` num endereço fixo (`DS`)?

**S9 — Semântica OO (estilo P3 2024/2).** Liste os erros e a verificação que encontra cada um :
```java
interface Ordem<T extends Comparable<T>> { T maior(T a, T b); }
class A { int f(int x) { return x; }   A copia() { return this; } }
class B extends A {
    double f(int x) { return 1.0; }    // (1)
    B copia() { return this; }          // (2)
}
class M implements Ordem<Integer> { public Integer maior(Integer a, Integer b) { return a; } }  // (3)
class N implements Ordem<Object>  { public Object maior(Object a, Object b) { return a; } }     // (4)
class P implements Ordem<String>  { String maior(String a, String b) { return a; } }            // (5)
A x = new B();  B y = x.copia();                                                                // (6)
```

---
## 5. Gabarito
> Cada resposta diz **qual receita** foi usada, neste guia ou nos de [P1](./P1.md), [P2](./P2.md) e [P3](./P3.md), e onde ela está nas notas. Se travar numa questão, volte à seção indicada antes de ler a solução inteira. Conferido com as ferramentas da skill `puc-verificar-guias` : a tabela SLR e os dois reconhecimentos de S3 e a tabela CLR, o reconhecimento e o conflito LALR de S4 (`lr_tabela.py`); a execução de S7 e de S8, com valores finais e altura máxima (`maquina_pilha.py`).

<details><summary>S1 — V/F justificado (todo o semestre)</summary>

Cada item é uma linha da tabela de comparações de §2.7 ou uma das ideias de §2. Justifique dizendo **qual mecanismo** torna a afirmação verdadeira ou falsa.

a) **F.** Ver §2.7 (AFD × autômato de pilha) e [P1, §2.2](./P1.md). Para aceitar $a^n b^n$, é preciso lembrar **quantos** `a` vieram, e $n$ não tem limite. Um AFD tem um número **finito** de estados, então não consegue contar além desse número. É preciso uma pilha, ou seja, uma GLC.
b) **V.** Ver [P1, §4.5](./P1.md). Uma gramática ambígua tem duas árvores para alguma sentença. Num ponto dessas duas derivações, o parser preditivo veria o mesmo NT e o mesmo token com duas produções possíveis : é um conflito na tabela, então a gramática não é LL(1). Pelo mesmo motivo, ela não é LR(k). O dangling else de §2.3 é o exemplo.
c) **F.** Ver §2.2. O LR aceita recursão à esquerda, e ela é até **preferível** : a cada elemento já há um reduce, e a pilha não cresce. A obrigação de eliminar a recursão à esquerda é do **ASDR**, que entraria em laço.
d) **F.** Ver §2.7 (LR(0) × SLR(1)). Reduzir em **todas** as colunas é o LR(0). O SLR coloca a redução só nas colunas de `Follow(A)`. É essa a diferença entre os dois.
e) **V.** Ver §2.5 e [P2, §5.1](./P2.md). A ordem das reduções do LR é a **pós-ordem** da árvore. Num reduce, os atributos dos filhos (`$1…$n`) já estão na pilha semântica, e calcula-se `$$` na hora. A árvore nunca precisa existir na memória. É o que §3 (passo 5) faz com a profundidade.
f) **F.** Ver §2.6 e [P2, §6.2](./P2.md). Redeclaração usa `buscaLocal`, que olha **só o escopo atual**. `busca`, do atual até o global, serve para resolver **usos**. Com `busca`, declarar uma local com o mesmo nome de uma global seria acusado como redeclaração, quando na verdade é ocultação, que é permitida.
g) **V.** Ver §2.7 (estático × dinâmico). No escopo estático, o uso se liga à declaração **textualmente** mais próxima, e o texto é conhecido na compilação. No dinâmico, dependeria de quem chamou quem, o que só se sabe na execução.
h) **F.** Ver [P3, §4.3](./P3.md) ("o rótulo é um endereço?"). `R003` é um **nome** para um endereço. O montador o substitui pelo número, e o nome some. Quem ocupa memória é a instrução marcada, o `NOP`.
i) **F.** Ver §2.6 e a tabela de [P3, §4.4](./P3.md). `LDO −k · LDI` é a leitura de um parâmetro por **referência** : `LDO` pega o endereço, `LDI` o conteúdo. Por valor, o conteúdo já está no quadro, e basta `LDO −k`.
j) **F.** Ver §2.7 (CLR × LALR). A fusão LALR pode criar conflitos **reduce/reduce**, como em S4. O que ela nunca cria é um shift/reduce novo, porque os shifts dependem só do núcleo ([P2, B1 c](./P2.md)).

**Conferência :** são **3 V** (b, e, g) e **7 F**. Se você marcou mais V, procure o item que troca os lados de um par (a nota no fim de §2.7) : é o padrão de quase todos os F daqui.
**Erro comum :** responder só "V" ou "F". Na prova, a justificativa é o que vale ponto, e ela precisa citar o **mecanismo** (número finito de estados, `Follow`, `buscaLocal`, núcleo dos estados), não repetir a frase ao contrário.
</details>

<details><summary>S2 — JFlex e casamento mais longo</summary>

**Receita :** as duas regras do JFlex em [P1, §3.4](./P1.md) (casamento mais longo; empate → regra de cima) e o modelo do scanner JSON de [P1, §3.5](./P1.md) (uma regra por terminal, brancos ignorados, `.` por último).

a)
```code
%%
"while"                  { return WHILE; }
"do"                     { return DO; }
":="                     { return ATRIB; }
":"                      { return DOISP; }
"<="                     { return MENIG; }
"<>"                     { return DIF; }
"<"                      { return MENOR; }
[a-zA-Z][a-zA-Z0-9]*     { return IDENT; }
[0-9]+                   { return NUM; }
"{"[^}]*"}"              { /* comentário */ }
[ \t\r\n]+               { }
.                        { System.err.println("Erro léxico: " + yytext() + " linha " + (yyline+1)); }
```
- **Reservadas antes de `IDENT`**, por causa do empate (regra 2).
- Os operadores de 2 caracteres não precisam vir antes dos de 1 : o **casamento mais longo** já escolhe `:=` em vez de `:`. Pô-los antes é só organização.
- **Comentário** `"{"[^}]*"}"` : depois da chave, qualquer coisa que não seja `}`, e então a `}`. Como não há aninhamento, o primeiro `}` fecha. Sem o `[^}]`, um `.*` engoliria até o **último** `}` da linha, por causa do casamento mais longo.

b) **`whiled:=x<>1{fim}do`** dá `IDENT(whiled) ATRIB IDENT(x) DIF NUM(1) DO EOF`. Decida em cada ponto, olhando qual regra casa **mais caracteres** a partir dali :
- `whiled` : `IDENT` casa 6 caracteres e `"while"` só 5, então vence o **casamento mais longo**. Não sai `WHILE` seguido de `IDENT(d)`. É o `iff` de [P1, §3.4](./P1.md).
- `:=` : 2 caracteres vencem os 1 de `:`.
- `x` : `IDENT`. O `<` seguinte não é letra nem dígito, então o identificador termina ali.
- `<>` : 2 caracteres vencem `<`. Também casa `<=`? Não, porque o segundo caractere é `>`.
- `1` : `NUM`.
- `{fim}` : casa a regra do comentário inteira, e a ação vazia o **descarta** : nenhum token sai.
- `do` : `"do"` e `IDENT` casam os mesmos 2 caracteres. É um **empate**, e vence a regra declarada **primeiro**, ou seja, `DO`. É por isso que as reservadas vêm antes de `IDENT`.
- Fim da entrada : `EOF`, que o léxico sempre devolve ([P1, §3.1](./P1.md)).

**Conferência :** os pedaços consumidos têm de cobrir a entrada inteira, sem sobra e sem sobreposição. `whiled` (6) + `:=` (2) + `x` (1) + `<>` (2) + `1` (1) + `{fim}` (5) + `do` (2) = **19** caracteres, que é o tamanho de `whiled:=x<>1{fim}do` ✔.
**Erro comum :** pôr a regra de `IDENT` **antes** das reservadas. O casamento mais longo continua certo em `whiled`, mas no empate de `do` vence `IDENT`, e nenhuma palavra reservada jamais seria reconhecida. O JFlex avisa que a regra `"do"` "can never be matched".
**Interpretação :** o léxico não sabe que `whiled := x <> 1 do` é uma frase sem sentido (falta o `while`). Ele só fatia; quem acusa o erro é o sintático (§1).
</details>

<details><summary>S3 — Da gramática ao ASDR e ao LR</summary>

**Receita :** as cirurgias de [P1, §4.6](./P1.md), First/Follow e o teste LL(1) de [P1, §4.3–4.5](./P1.md), os padrões gramática → código de [P1, §4.2](./P1.md) e a construção SLR de [P2, §2](./P2.md). É o percurso de §3 (uma gramática passando por LL e LR), com uma gramática que **não** é LL(1) logo de saída.

a) **Por que não é LL(1) :** dois problemas, e cada um pede uma cirurgia diferente.
- `L → L , E` tem **recursão à esquerda** : elimine (`L → E R`, `R → , E R | ε`).
- `E → id | id ( L )` tem **prefixo comum** `id` : com o `la = id`, não dá para escolher. Fatore (`E → id F`, `F → ( L ) | ε`).

```code
L → E R          R → , E R | ε
E → id F         F → ( L ) | ε
```
**First**, de baixo para cima ([P1 §4.3](./P1.md#43-calculando-first--algoritmo)) : `E → id F` começa com terminal, então `First(E) = {id}`. `L → E R` começa com `E`, que não é anulável : `First(L) = First(E) = {id}`. `R` e `F` começam com `,` e `(`, respectivamente, ou são vazios : `First(R) = {, ε}`, `First(F) = {(, ε}`.

**Follow**, a parte que decide (as fontes de cada conjunto) :
- `$ ∈ Follow(L)` (inicial), e `)` vem de `F → ( L )`.
- `R` está no fim de `L → E R`, então `Follow(R) = Follow(L)`.
- Depois de `E` vem `R`, que é anulável : `Follow(E) = (First(R) − ε) ∪ Follow(R) = {,} ∪ {$, )}`.
- `F` está no fim de `E → id F` : `Follow(F) = Follow(E)`.

| NT | First | Follow |
|---|---|---|
| L | id | `$`, `)` |
| R | `,`, ε | `$`, `)` |
| E | id | `,`, `$`, `)` |
| F | `(`, ε | `,`, `$`, `)` |

Teste das anuláveis : `R` dá `{,} ∩ Follow(R) = ∅` ✔ e `F` dá `{(} ∩ Follow(F) = ∅` ✔. **É LL(1).**

b) Pelos padrões de [P1, §4.2](./P1.md) : `R` vira um `while`, e o ε de `F` é "não faz nada".
```java
void l() { e(); while (la == VIRG) { scan(); e(); } }      // R como laço
void e() { verifica(ID); f(); }
void f() { if (la == ABRE) { scan(); l(); verifica(FECHA); } /* ε : la ∈ {, ) $} */ }
// parse : scan(); l(); verifica(EOF);
```
`l()` e `f()` são **mutuamente recursivos** (`f` chama `l` para os argumentos). É a pilha de chamadas fazendo o papel da pilha do autômato ([P1, §4.1](./P1.md)), e é o que permite `id(id(id))`.

c) **SLR da gramática original.** O LR não se incomoda com a recursão à esquerda nem com o prefixo comum (§2.2) : ele decide **depois** de ver `id`, olhando se vem `(`. Produções : 1 `L→L,E` · 2 `L→E` · 3 `E→id` · 4 `E→id(L)`. `Follow(L) = {, ) $}` · `Follow(E) = {, ) $}`.
```code
I0: L'→•L   L→•L,E   L→•E   E→•id   E→•id(L)
I1: L'→L•   L→L•,E                     I5: E→id(•L)   L→•L,E   L→•E   E→•id   E→•id(L)
I2: L→E•                               I6: L→L,E•
I3: E→id•   E→id•(L)                   I7: E→id(L•)   L→L•,E
I4: L→L,•E   E→•id   E→•id(L)          I8: E→id(L)•
```
| | , | id | ( | ) | $ | L | E |
|---|---|---|---|---|---|---|---|
| 0 | | s3 | | | | 1 | 2 |
| 1 | s4 | | | | acc | | |
| 2 | r2 | | | r2 | r2 | | |
| 3 | r3 | | s5 | r3 | r3 | | |
| 4 | | s3 | | | | | 6 |
| 5 | | s3 | | | | 7 | 2 |
| 6 | r1 | | | r1 | r1 | | |
| 7 | s4 | | | s8 | | | |
| 8 | r4 | | | r4 | r4 | | |

**Sem conflitos.** O estado que poderia dar problema é o I3, que é onde o LL(1) travava. `E → id•` quer reduzir e `E → id•(L)` quer shift em `(`. Como `(` **não** está em `Follow(E)`, a redução não vai para a coluna `(`, e as duas ações não colidem.

**Reconhecendo `id ( id , id )`**, com o raciocínio padrão de [P2, §2.1](./P2.md) :

| Pilha | Entrada | Ação |
|---|---|---|
| 0 | id(id,id)$ | s3 |
| 0 id 3 | (id,id)$ | s5 |
| 0 id 3 ( 5 | id,id)$ | s3 |
| 0 id 3 ( 5 id 3 | ,id)$ | r3 ; goto(5,E)=2 |
| 0 id 3 ( 5 E 2 | ,id)$ | r2 ; goto(5,L)=7 |
| 0 id 3 ( 5 L 7 | ,id)$ | s4 |
| 0 id 3 ( 5 L 7 , 4 | id)$ | s3 |
| 0 id 3 ( 5 L 7 , 4 id 3 | )$ | r3 ; goto(4,E)=6 |
| 0 id 3 ( 5 L 7 , 4 E 6 | )$ | r1 ; goto(5,L)=7 |
| 0 id 3 ( 5 L 7 | )$ | s8 |
| 0 id 3 ( 5 L 7 ) 8 | $ | r4 ; goto(0,E)=2 |
| 0 E 2 | $ | r2 ; goto(0,L)=1 |
| 0 L 1 | $ | **accept** |

Repare que o `id` externo fica **esperando** na pilha (estado 3) enquanto os argumentos são reconhecidos, e só é reduzido junto com eles, em `r4`.

d) **Entrada errada `id ( , id )` :**
- **ASDR :** `l()` chama `e()`, que consome `id`. `f()` vê `(`, consome e chama `l()`, que chama `e()`. O `verifica(ID)` encontra `,` : a mensagem é **"id esperado, encontrado ,"**, no método **`e()`**.
- **LR :** depois de `s3` e `s5`, o estado **5** não tem ação na coluna `,` : a célula vazia é o erro ([P2, §1](./P2.md)).

Os dois param **no mesmo ponto da entrada**, logo depois do `(`. Os dois analisadores têm a propriedade do prefixo viável : nenhum dos dois aceita um token que não possa continuar uma sentença válida.

**Conferência do reconhecimento :** conte os reduces. A árvore de `id ( id , id )` tem 6 nós internos (`L` raiz, `E` externo, `L → L , E`, `L → E` interno e os dois `E → id` dos argumentos), e a tabela fez exatamente 6 reduções (r3, r2, r3, r1, r4, r2) antes do `accept` ✔. Lidas de baixo para cima, elas são a derivação **mais à direita** ao contrário.
**Erro comum :** em c), usar a gramática **transformada** de a). Ela também funciona no SLR, mas o enunciado pede a original, e o ponto da questão é justamente mostrar que o LR dispensa as cirurgias.
**Interpretação :** a mesma linguagem, duas estratégias. O LL(1) precisou mudar a gramática para decidir **cedo**; o LR adia a decisão até ver o `(` e não precisou mudar nada. É §2.1 e §2.2 numa questão só.
</details>

<details><summary>S4 — CLR × LALR</summary>

**Receita :** o algoritmo CLR de [P2, §3.1](./P2.md) e a fusão LALR de [P2, §3](./P2.md). É a gramática clássica que separa LR(1) de LALR(1), o contraexemplo de §2.7 ("pode criar reduce/reduce").

a) Produções : 1 `S→aAd` · 2 `S→bBd` · 3 `S→aBe` · 4 `S→bAe` · 5 `A→c` · 6 `B→c`.
**O que decide tudo são os lookaheads** dos itens de `A` e `B`. Pela closure, `[X → •γ, b]` com `b ∈ First(β a)`, e o $\beta$ é o que vem **depois** do NT na produção :
- Em I2 (depois de `a`) : `S → a•Ad` dá `A → •c, d`, e `S → a•Be` dá `B → •c, e`.
- Em I3 (depois de `b`) : o contrário. `S → b•Bd` dá `B → •c, d`, e `S → b•Ae` dá `A → •c, e`.
```code
I0:  S'→•S,$   S→•aAd,$   S→•bBd,$   S→•aBe,$   S→•bAe,$
I1:  S'→S•,$
I2 = goto(0,a): S→a•Ad,$   S→a•Be,$   A→•c,d   B→•c,e
I3 = goto(0,b): S→b•Bd,$   S→b•Ae,$   B→•c,d   A→•c,e
I4 = goto(2,A): S→aA•d,$        I5 = goto(2,B): S→aB•e,$
I6 = goto(2,c): A→c•,d   B→c•,e
I7 = goto(3,B): S→bB•d,$        I8 = goto(3,A): S→bA•e,$
I9 = goto(3,c): B→c•,d   A→c•,e
I10: S→aAd•,$   I11: S→aBe•,$   I12: S→bBd•,$   I13: S→bAe•,$
```
| | a | b | c | d | e | $ | S | A | B |
|---|---|---|---|---|---|---|---|---|---|
| 0 | s2 | s3 | | | | | 1 | | |
| 1 | | | | | | acc | | | |
| 2 | | | s6 | | | | | 4 | 5 |
| 3 | | | s9 | | | | | 8 | 7 |
| 4 | | | | s10 | | | | | |
| 5 | | | | | s11 | | | | |
| 6 | | | | r5 | r6 | | | | |
| 7 | | | | s12 | | | | | |
| 8 | | | | | s13 | | | | |
| 9 | | | | r6 | r5 | | | | |
| 10–13 | | | | | | r1 / r3 / r2 / r4 | | | |

**Sem conflitos.** I6 e I9 têm duas reduções cada, mas em **colunas diferentes**, separadas pelos lookaheads. Em I6, depois de `a c`, vir `d` quer dizer que o `c` era um `A`; vir `e` quer dizer que era um `B`. Em I9, depois de `b c`, é o contrário.

b) **Reconhecendo `a c e` :**

| Pilha | Entrada | Ação |
|---|---|---|
| 0 | ace$ | s2 |
| 0 a 2 | ce$ | s6 |
| 0 a 2 c 6 | e$ | **r6** `B→c` ; goto(2,B)=5 |
| 0 a 2 B 5 | e$ | s11 |
| 0 a 2 B 5 e 11 | $ | r3 `S→aBe` ; goto(0,S)=1 |
| 0 S 1 | $ | **accept** |

O momento-chave é o estado 6 com `e` na entrada : o lookahead manda reduzir para `B` (r6), e não para `A`.

c) **Fusão LALR.** I6 e I9 têm o **mesmo núcleo** (`A→c•`, `B→c•`), só com os lookaheads trocados. Fundidos, ficam `A→c•, d/e` e `B→c•, d/e` : nas colunas `d` **e** `e`, há **r5 / r6**, um conflito **reduce/reduce**. Os outros estados não têm par com o mesmo núcleo.
O que se perdeu é a informação "vim por `a` ou por `b`?", que só o CLR guarda em estados separados. A gramática é **LR(1) mas não LALR(1)**. Também não é SLR, porque `Follow(A) = Follow(B) = {d, e}` dá o mesmo conflito.
O BYACC/J gera LALR, então avisaria *2 reduce/reduce conflicts* e escolheria a produção que aparece **primeiro** ([P2, §4.1](./P2.md)), que é `A → c`. Então `a c e` seria **rejeitada** : depois de reduzir o `c` para `A`, o estado de `a A` só aceita `d`. Uma sentença válida da linguagem é recusada, e é por isso que o aviso de conflito não deve ser ignorado.

O caminho inteiro, do I0 à fusão :

![[cc-ps-s4-lalr.excalidraw]]

**Conferência :** a tabela CLR tem 14 estados (I0–I13); a LALR tem **13**, porque só um par (I6, I9) tem núcleo igual. Os pares I4/I8 e I5/I7 **não** se fundem : `S→aA•d` e `S→bA•e` são itens diferentes (o que vem depois do ponto muda), então os núcleos são diferentes.
**Erro comum :** calcular o lookahead dos itens de `A` e `B` como `Follow(A)` (isso é SLR). No CLR, o lookahead é o `First` do que vem **depois** do NT **naquela** produção, junto com o lookahead do item-pai : em `S→a•Ad, $`, o que vem depois de `A` é `d`, logo `A→•c, d`.
</details>

<details><summary>S5 — SDD com herdado (tipos de arranjo)</summary>

**Receita :** sintetizado × herdado e S × L-atribuída em §2.5 e [P2, §5.1](./P2.md); o exemplo de herdado das declarações em [P2, §5.3](./P2.md); as expressões de tipo `array(n, T)` de [P2, §6.4](./P2.md).

**A ideia.** O tipo de base (`int`) está à **esquerda**, mas tem de chegar ao **fundo** da recursão de `C`, onde o último `[3]` é processado. Ele desce como herdado. O tipo completo é montado **de dentro para fora** (primeiro `array(3, …)`, depois `array(2, …)`), e sobe como sintetizado.
```code
T → B C          { C.her = B.t ;  T.t = C.t }
B → int          { B.t = integer }
B → float        { B.t = float }
C → [ num ] C1   { C1.her = C.her ;  C.t = array(num.lexval, C1.t) }
C → ε            { C.t = C.her }
```
- **Sintetizados :** `B.t`, `C.t` e `T.t`, calculados a partir dos **filhos**.
- **Herdado :** `C.her`. Em `T → B C`, ele vem do irmão à esquerda (`B`); em `C → [num] C1`, vem do pai (`C`).
- **Classe :** os herdados só dependem do pai e de irmãos **à esquerda**, então a SDD é **L-atribuída**. Não é S-atribuída, porque tem um herdado.
- Em `C → ε`, o herdado **vira** sintetizado : é o ponto em que "desce" se transforma em "sobe".

**Árvore anotada de `int [2][3]`** (setas azuis = herdado descendo, verdes = sintetizado subindo) :

![[cc-ps-s5-arvore.excalidraw]]

Leia em duas passadas. **Descendo** pela direita, `integer` é repassado sem mudar até a folha ε. **Subindo**, a folha devolve `integer`, o `[3]` embrulha em `array(3, integer)`, o `[2]` embrulha de novo, e o resultado chega a `T.t`. A ordem é a certa : `int[2][3]` é um arranjo de 2 elementos, cada um um arranjo de 3.
**Implementação** (§2.5) : em ASDR, `Tipo c(Tipo her)`, com o herdado como **parâmetro** e o sintetizado como **retorno**. Em BYACC/J, uma variável global ou o `$0`, como em [P2, B4](./P2.md).
```java
Tipo t() { Tipo b = b(); return c(b); }                 // C.her = B.t ; T.t = C.t
Tipo c(Tipo her) {
    if (la == ABRECOL) { scan(); int n = num(); verifica(FECHACOL);
                         return new Array(n, c(her)); }  // C1.her = C.her ; C.t = array(n, C1.t)
    return her;                                          // C → ε : C.t = C.her
}
```
**Conferência :** `int [3]` deve dar `array(3, integer)` e `float` sozinho deve dar `float` (a recursão de `C` termina logo no ε e devolve o herdado). Os dois saem da SDD ✔.
**Erro comum :** montar `array(2, …)` **na descida**, colocando o `num` no herdado. Isso inverte a ordem e dá `array(3, array(2, integer))`, que é um arranjo de 3 elementos. O tipo só pode ser montado **na volta**, quando o de dentro já está pronto.
</details>

<details><summary>S6 — Semântica + código de uma chamada</summary>

**Receita :** a tabela de símbolos e o tipo erro ⊥ de [P2, §6.2 e §6.4](./P2.md); a sequência de chamada de [P3, §2.4](./P3.md), com o espaço do resultado reservado **antes** dos argumentos (funções, [P3, §4.4](./P3.md)); a produção fatorada `ArgsOpt` de [P3, §6](./P3.md) e de §2.1.

```code
Exp : IDENT '('          { f = ts.busca($1.sval);
                           if (f == null)                 erroSem($1.sval + " não declarada");
                           else if (f.classe != FUNCAO)   erroSem($1.sval + " não é função");
                           pFun.push(f); pNarg.push(0);              // chamadas aninhadas : f(g(x))
                           geraCod("AMEM", 1); }                     // espaço do resultado
      ArgsOpt ')'        { f = pFun.pop(); int n = pNarg.pop();
                           if (f != null && f.classe == FUNCAO && n != f.params.size())
                               erroSem("esperados " + f.params.size() + " argumentos, recebidos " + n);
                           geraCod("JSR", "_" + $1.sval);
                           geraCod("DMEM", n);                       // tira os argumentos ; resultado no topo
                           $$ = (f != null && f.classe == FUNCAO) ? f.tipo : Tipo.ERRO; }
    ;
ArgsOpt  : ListaExp | /* vazio */ ;
ListaExp : ListaExp ',' Exp   { confereArg((Tipo) $3.obj); }
         | Exp                { confereArg((Tipo) $1.obj); } ;
%%
void confereArg(Tipo t) {
    int i = pNarg.pop(); TS_entry f = pFun.peek();
    if (f != null && f.classe == FUNCAO && i < f.params.size()
        && !compativel(t, f.params.get(i)))           // int ≤ double ; ERRO é compatível com tudo
        erroSem("argumento " + (i + 1) + " : esperado " + f.params.get(i) + ", encontrado " + t);
    pNarg.push(i + 1);
}
```
a) **As três verificações**, cada uma no ponto em que a informação está disponível :
- **Existe e é função :** na ação do meio, logo depois de `IDENT '('`. Usa `busca`, e não `buscaLocal`, porque é um **uso** (§2.6, S1 f).
- **Tipo de cada argumento :** em `confereArg`, a cada `Exp` reduzida, comparando com o parâmetro na mesma posição. `compativel` aceita `int` onde se espera `double` (alargamento) e aceita `ERRO` em qualquer lugar.
- **Número de argumentos :** só no `)`, quando todos foram contados.

**Por que pilhas** (`pFun`, `pNarg`) **e não variáveis simples :** um argumento pode conter outra chamada, como em `f(g(x), 1)`. Ao entrar em `g`, a contagem de `f` precisa ser guardada e retomada depois. É a mesma razão da `pRot` ([P3, §4.3](./P3.md)) : comandos aninhados precisam de uma pilha semântica auxiliar.

b) **Código.** Cada `Exp` de `ListaExp` já deixa o valor do argumento na pilha de execução, da esquerda para a direita, então `confereArg` só **conta** e **confere**, sem gerar nada. A ação do meio reserva o resultado (`AMEM 1`) **antes** dos argumentos, como em [P3, §4.4](./P3.md). O fim chama e libera os argumentos (`DMEM n`), e o resultado fica no topo.
Para `y := f(3, x)` : `AMEM 1 · LDC 3 · LDA _x · JSR _f · DMEM 2 · STA _y`.
A ação no meio é única porque a regra foi **fatorada** em `ArgsOpt` (§2.1). Com duas produções, `IDENT '(' ')'` e `IDENT '(' ListaExp ')'`, a mesma ação no meio viraria dois NTs vazios em conflito.

c) **Tipo em caso de erro : `Tipo.ERRO` (⊥)** ([P2, §6.4](./P2.md)). Ele é compatível com tudo, para que o erro **não se propague em cascata**. Em `a := f(x) + 1`, com `f` não declarada, sai **uma** mensagem ("f não declarada"), e não três (mais "tipo inválido no +" e "atribuição incompatível").

**Conferência do código :** acompanhe a altura da pilha de execução em `y := f(3, x)`. `AMEM 1` → 1, `LDC 3` → 2, `LDA _x` → 3, `JSR` (o chamado devolve a pilha como recebeu), `DMEM 2` → 1, `STA _y` → 0. Volta a 0 depois do comando : é a invariante de [P3, §3](./P3.md#3-a-máquina-de-pilha) ✔.
**Erro comum :** reservar o espaço do resultado **depois** dos argumentos. O resultado ficaria acima deles, em `BP − 2`, onde o chamado espera o último parâmetro, e o `DMEM n` jogaria o resultado fora. A ordem é a do quadro de [P3, §2.3](./P3.md#23-registro-de-ativação-quadro-stack-frame) : resultado, argumentos, retorno.
</details>

<details><summary>S7 — Comando novo : repeat C until E</summary>

**Receita :** os esquemas de controle de [P3, §4.3](./P3.md) e a pilha `pRot`. É o mesmo raciocínio do `unless` de [P3, G4](./P3.md) (um rótulo só) e do `while`.

a) **Quantos rótulos.** O `repeat` executa `C` **antes** de testar, então não precisa de um salto inicial sobre o corpo. O `JZER` desvia quando o topo é 0, ou seja, quando `E` é **falso**, que é exatamente quando o `repeat` deve repetir. Então **um** rótulo, o do início, basta. Não há saída explícita : se `E` é verdadeiro, o `JZER` não desvia, e a execução segue para o próximo comando.
```code
Rn:   NOP
      código de C
      código de E
      JZER Rn          ; falso → repete ; verdadeiro → segue
```
```code
cmd : REPEAT     { pRot.push(proxRot); proxRot += 1; geraRot(rot(pRot.peek())); }
      cmds UNTIL
      exp        { geraCod("JZER", rot(pRot.pop())); }
    ;
```
- `proxRot += 1`, porque só um rótulo é usado (§6, "Controle").
- O `push` continua necessário : `cmds` pode ter outros `if`/`while`, que avançam `proxRot`. No `pop`, recupera-se a base **deste** `repeat`.
- Compare com o `while` ([P3, §4.3](./P3.md)), que testa **antes** e precisa de dois rótulos : um para voltar e um para sair.

b) Com `proxRot = 1` :
```code
R001:  NOP
       LDA _s   LDA _i   ADD   STA _s
       LDA _i   LDC 1    SUB   STA _i
       LDA _i   LDC 0    EQ
       JZER R001
```
**Execução**, a partir de `s = 0` e `i = 3` :

| volta | `s := s + i` | `i := i - 1` | `i = 0`? | `JZER` |
|---|---|---|---|---|
| 1 | 3 | 2 | 0 (falso) | volta a R001 |
| 2 | 5 | 1 | 0 (falso) | volta a R001 |
| 3 | 6 | 0 | 1 (verdadeiro) | segue |

**`s = 6`, `i = 0`.** A altura máxima é **2** : cada comando empilha no máximo dois operandos antes de consumi-los, e a pilha volta a 0 depois de cada `STA` (a invariante de [P3, §3](./P3.md)).
O corpo executou **3 vezes**, mas `pRot` recebeu **um** push na compilação : é a diferença entre pilha semântica e pilha de execução (§2.4).

**Conferência :** com `s = 0` e `i = 3`, o laço soma $3 + 2 + 1 = 6$ ✔, e o `repeat` sempre executa o corpo pelo menos uma vez — com `i = 0` no início, ele faria `s = 0`, `i = −1` e continuaria (o teste `i = 0` nunca mais seria verdadeiro). Isso é o comportamento certo do `repeat`, e é a diferença para o `while`.
**Erro comum :** copiar o esquema do `while` e usar `JZER` para **sair**. No `while`, o `JZER` sai quando a condição é falsa; no `repeat`, a condição falsa é a que **repete**. Inverter dá um laço que roda uma vez e para.
</details>

<details><summary>S8 — Recursão e registro de ativação</summary>

**Receita :** o quadro de [P3, §2.3](./P3.md) (parâmetro $i$ em `BP − (n − i + 2)`, resultado em `BP − (n + 2)`), a sequência de chamada de [P3, §2.4](./P3.md), o esquema do `if-else` de [P3, §4.3](./P3.md) e a chamada de função de S6.

a) **Deslocamentos.** $n = 1$ parâmetro, então `n` fica em `BP − (1 − 1 + 2) = BP − 2` e o resultado em `BP − (1 + 2) = BP − 3`. Não há locais, então não há `AMEM` no prólogo. Atribuir ao nome da função (`fat := …`, o estilo Pascal) é escrever em `BP − 3`.
```code
        JMP   _start
_fat:   NOP
        PUSHBP
        SETBP
        LDO   -2          ; n
        LDC   1
        GRT               ; n > 1 ?
        JZER  R001
        LDO   -2          ; n            (operando esquerdo do *)
        AMEM  1           ; espaço do resultado de fat(n-1)
        LDO   -2
        LDC   1
        SUB               ; argumento n-1
        JSR   _fat
        DMEM  1           ; tira o argumento ; resultado no topo
        MUL
        STO   -3          ; fat := n * fat(n-1)
        JMP   R002
R001:   NOP
        LDC   1
        STO   -3          ; fat := 1
R002:   NOP
        POPBP
        RTS
_start: NOP
        AMEM  1           ; resultado
        LDA   _k          ; argumento
        JSR   _fat
        DMEM  1
        STA   _r          ; r = 6
        HALT
```
- **`n * fat(n-1)`** é uma expressão binária : o operando esquerdo `n` é empilhado **antes** de a chamada começar (G1 da [P3](./P3.md)), e fica esperando o resultado para o `MUL`.
- **A chamada interna** segue exatamente o esquema de S6 b : `AMEM 1`, argumento, `JSR`, `DMEM 1`. Recursão não pede nada de especial no código : quem resolve é o quadro novo a cada chamada.
- **O `if-else`** usa R001 (o `else`) e R002 (o fim), como em [P3, §4.3](./P3.md).

b) **No ponto mais fundo** existem **3 registros** ao mesmo tempo : `fat(3)`, `fat(2)` e `fat(1)`. Logo depois do `SETBP` de `fat(1)`, a pilha, do fundo para o topo, é :

![[cc-ps-s8-quadros.excalidraw]]

- Cada quadro tem o espaço do resultado e o argumento (empilhados pelo **chamador**), o endereço de retorno (`JSR`) e o BP anterior (`PUSHBP`).
- O `3` e o `2` soltos entre os quadros são os operandos esquerdos do `MUL`, que esperam a volta das chamadas.
- A altura máxima é **16** palavras.
- Na volta, os `res` são preenchidos com 1, 2 e 6 (cada `MUL` usa o operando que esperava) : **`r = 6`**.

**Por que não um endereço fixo (`DS`) para `n` :** as três ativações estão **vivas ao mesmo tempo**, e cada uma precisa do **seu** `n`. Com um `DS`, a chamada `fat(2)` sobrescreveria o `n = 3` da ativação de fora, que ainda não terminou. Neste código o estrago fica escondido, porque o `n` do `MUL` foi empilhado **antes** da chamada. Mas bastaria escrever `fat(n - 1) * n`, que lê `n` **depois** da volta, para o `MUL` usar o `n` errado. O mesmo vale para o espaço do resultado. É a resposta de [P3, G8 a](./P3.md), vista na prática.
</details>

<details><summary>S9 — Semântica OO (estilo P3 2024/2)</summary>

**Receita :** as verificações de "classe implementa interface" em [P3, §7.1](./P3.md) (mesmo nome e parâmetros, retorno igual ou subtipo, `public`) e os genéricos de [P3, §7.2](./P3.md) (aridade, **limite**, substituir `T` antes de comparar). A mesma regra de retorno vale para a sobrescrita numa subclasse. É o formato de [P3, G7](./P3.md).

1. **Erro.** `B.f(int)` sobrescreve `A.f(int)` (mesmo nome e mesmos parâmetros), mas devolve `double` onde `A.f` devolve `int`. O retorno precisa ser igual ou **subtipo**, e tipos primitivos não são covariantes : `double` não é subtipo de `int`. É uma sobrescrita com retorno incompatível.
2. **OK.** `B.copia()` devolve `B` onde `A.copia()` devolve `A`. Como `B ≤ A`, é um retorno **covariante**, permitido.
3. **OK.** Substituindo `T → Integer` : o limite pede `Integer ≤ Comparable<Integer>`, e isso vale. A assinatura `Integer maior(Integer, Integer)` bate com a da interface depois da substituição, e o método é `public`.
4. **Erro.** O limite pede `Object ≤ Comparable<Object>`, e `Object` **não** implementa `Comparable`. É a verificação do **limite** do argumento de tipo, feita no uso `Ordem<Object>` (o passo 2 de [P3, §7.2](./P3.md)).
5. **Erro.** O limite está ok (`String ≤ Comparable<String>`), e a assinatura bate. Mas `maior` foi declarado **sem `public`**, e métodos de interface são públicos : implementá-lo com menos visibilidade **reduz** o acesso, o que é proibido (passo 2 de [P3, §7.1](./P3.md)).
6. **Erro.** `x` tem tipo **estático** `A`, então `x.copia()` é verificado com a assinatura de `A` e tem tipo `A`. Atribuir a `y : B` exige `A ≤ B`, que é falso, então é preciso um cast. O fato de, na execução, o objeto ser um `B` (e de `B.copia()` devolver `B`) não importa : o verificador semântico só conhece o **tipo estático**, que é o que está no texto (S1 g).

Os itens 3, 4 e 5 só podem ser decididos **depois** da substituição de `T` : é por isso que [P3, §7.2](./P3.md) manda substituir antes de comparar assinaturas.

**Conferência :** 4 erros (1, 4, 5, 6) e 2 corretos (2, 3). Cada erro corresponde a **uma** verificação diferente : retorno incompatível na sobrescrita (1), limite do genérico (4), visibilidade (5) e tipo estático na atribuição (6). Se você achou dois erros pela mesma regra, provavelmente um deles é o covariante do item 2, que é permitido.
**Erro comum :** olhar o tipo **dinâmico**. No item 6, "mas o objeto é um `B`!" é o raciocínio da execução (despacho dinâmico, [P3, §7](./P3.md#7-verificação-semântica-oo-cai-na-p3)). O compilador decide pela declaração `A x`, e é esse o tipo que ele usa.
</details>

## 6. Cola final
**Léxico** : casamento mais longo ; empate → regra de cima ; reservadas antes de `IDENT` ; `.` por último ; sempre termina em `EOF`.

**First/Follow** : `$ ∈ Follow(S)` ; `A → αXβ` : `First(β)−ε ⊆ Follow(X)` ; `β ⇒* ε` : `Follow(A) ⊆ Follow(X)`.
**LL(1)** : alternativas com First disjuntos ; anulável → `First(outras) ∩ Follow(A) = ∅`.
**Cirurgias** : `A → αβ1|αβ2` ⟹ `A → αA'` · `A → Aα|β` ⟹ `A → βA'`, `A' → αA'|ε`.
**ASDR** : terminal → `verifica` ; NT → chamada ; `{}` → `while` ; ε só se `la ∈ Follow` ; mensagem **com o esperado e a linha**.

**LR** : shift → empilha símbolo e estado ; reduce `A→α` → tira `2|α|`, empilha `A`, `GoTo` do estado exposto ; ε → tira 0.
**CLR closure** : `[A→α•Xβ, a]` ⟹ `[X→•γ, b]`, `b ∈ First(βa)`. Reduce só na coluna do lookahead.
**LALR** : funde núcleos iguais → só reduce/reduce novo. **BYACC/J** : s/r → shift ; r/r → 1ª produção.

**TDS** : sintetizado = filhos (`$$`) ; herdado = pai/irmãos à esquerda (`$0`, global, parâmetro). S → LR ; L → ASDR.
**TS** : `buscaLocal` = redeclaração ; `busca` = uso ; um escopo por bloco/função ; ⊥ evita cascata.
**OO** : interface existe e é interface ; cada método : mesmo nome e parâmetros, retorno igual/subtipo, `public` ; genérico : aridade, limite, substituir `T` antes de comparar.

**Pilha** : `RT2 op RT1` ; `a <= b` = `GRT LDC 0 EQ` ; `v[i]` = `i·w + base` e `LDI` ; atribuição a `v[i]` : **endereço antes do valor**, `STI`.
**Controle** : `if` 2 rótulos · `while` 2 · `repeat`/`unless` 1 ; `pRot.push(proxRot); proxRot += k` ao abrir, `pop` ao fechar.
**Quadro** : chamador `[AMEM 1] args JSR DMEM n` ; chamado `PUSHBP SETBP AMEM k … DMEM k POPBP RTS` ; local `BP+i` ; parâmetro i `BP−(n−i+2)` ; resultado `BP−(n+2)`.
**x86** : parâmetro i `8+4(n−1−i)(%EBP)` ; local k `−4k(%EBP)` ; `PUSHL %EBP · MOVL %ESP,%EBP · SUBL $4m,%ESP` / `MOVL %EBP,%ESP · POPL %EBP · RET`.
