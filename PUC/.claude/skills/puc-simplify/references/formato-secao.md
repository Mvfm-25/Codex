# Formato de uma seção refinada

Modelo aprovado pelo usuário em `mf/materiais/P2.md` (2026/2). Os destaques usam callouts do
Obsidian (o vault é lido no Obsidian).

## Cabeçalho do guia (antes da seção 1)

```markdown
### Como usar este guia
- Cada seção de teoria termina com um **TL;DR** : o mínimo para saber de cabeça. Com pouco tempo,
  leia só os TL;DR e a prova-exemplo resolvida.
- **⚠️ Cai na prova** marca o que a prova-exemplo cobra; **❌ Erro comum** marca onde se perde ponto.
- As referências "§x.y" do gabarito apontam para estas seções; a numeração foi mantida.

### O formato da prova
| # | O que pede | Seção do guia | Peso no estudo |
|---|---|---|---|
| 1 | <questão da prova-exemplo, em poucas palavras> | §1 | alto |

> [!tldr] TL;DR — o formato
> - <questões em uma linha> · <o que não cai> · <onde está o peso>
```

## Uma seção de conteúdo, na ordem

1. **A ideia** (2–4 frases) : para que serve e **por que** funciona. Ex.: "o tableau se faz de
   baixo para cima porque a regra da Atribuição só tem forma simples nessa direção".
2. **Definição na notação do professor**, citando o slide/nota de onde veio.
3. **Receita numerada**, quando há algoritmo.
4. **Exemplo executado** — de preferência o **do professor** (slide, lista, gabarito), com o
   link; cada passo diz qual regra foi aplicada.
5. **Destaques**, só onde o material justifica :
   ```markdown
   > [!warning] Cai na prova
   > <o que a prova-exemplo cobra deste tópico>

   > [!danger] Erro comum
   > <onde se perde ponto; de preferência um erro que o próprio material aponta>

   > [!tip] <padrão útil>
   ```
6. **TL;DR** fechando a seção — 3 a 6 bullets, cada um uma frase que o aluno decora :
   ```markdown
   > [!tldr] TL;DR — <tópico>
   > - <definição em uma linha>
   > - <a receita em uma linha>
   > - <o erro que mais custa ponto>
   ```

Tabelas resumo ("fórmula → leitura → em português de prova", "laço → variante") são o jeito mais
direto de condensar listas de casos; use-as no lugar de parágrafos enumerando casos.

## Seções que não são de teoria

- **Prova-exemplo resolvida**, **listas resolvidas**, **exemplos de ferramenta** : mantêm o
  conteúdo; ganham um TL;DR com "o que cada questão pedia → onde está a receita (§)".
- **Atividades** : TL;DR é a tabela de prioridade "pouco tempo → questão da prova → atividades".
- **Gabarito** : no fim, um TL;DR com os erros mais comuns, cada um com as atividades que o
  exercitam.
