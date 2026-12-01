---
name: puc-simplify
description: Use quando o usuário pedir para revisar, refinar, simplificar, "deixar mais direto", "mais detalhado mas focado no importante" ou acrescentar TL;DR a um guia já escrito em <cadeira>/materiais/ (P1.md, P2.md, P3.md…) do vault Codex/PUC, ou quando reclamar que um guia não segue o material do professor em atividades/.
---

# puc-simplify

Refina **um guia existente por execução** (ex.: "mf P2"). O guia já tem conteúdo e gabarito; o
trabalho é deixá-lo mais direto, ancorado no material do professor, com um TL;DR por seção.

`<skill>` = diretório desta skill. Ferramentas reaproveitadas das irmãs :
`<skill>/../puc-guias/scripts/` (`acha_puc.py`, `le_material.py`) e
`<skill>/../puc-verificar-guias/scripts/` (`checa_md.py`, `cobertura.py`, calculadoras).

## Princípio

**O material do professor em `atividades/` (e `provas/`) é a fonte; o guia antigo é só um
rascunho.** Um guia reescrito a partir de si mesmo e das notas `aulaNN.md` fica mais longo, mas
não ganha nada do professor : perde os exemplos dele, os avisos que ele dá nos slides, as
formalizações dos gabaritos e os erros que ele mesmo aponta. A etapa 2 vem **antes** de
qualquer escrita.

## 1. Localizar e preservar

```bash
python -I <skill>/../puc-guias/scripts/acha_puc.py <cadeira>
```
- Guia alvo : `<pasta_cadeira>/materiais/P<n>.md`. Copie-o para o scratchpad (`P<n>.orig.md`)
  antes de mexer — é a base da comparação da etapa 5.
- Leia o guia inteiro. Anote as **referências §x.y** usadas no gabarito : a numeração das seções
  **fica igual**; seções novas entram como subseções novas (§2.3, §2.4) ou no fim de uma seção.
- Precisa de `materiais/.cache/manifest.json`. Se faltar, rode a skill `puc-materiais-index`.

## 2. Ler o material do professor (obrigatório, antes de escrever)

Liste os materiais da prova pela tabela "Conteúdo segundo o cronograma" do guia e pelo
`mapa-provas.md`. Leia **cada um até o fim**, pelo cache :
```bash
python -I <skill>/../puc-guias/scripts/le_material.py <pasta_cadeira> "<trecho do nome>" --max 500
```
Ordem : slides de cada tópico → listas de exercícios → **gabaritos das listas** → prova-exemplo
/ revisão + gabarito → notas `aulaNN.md` (o que o professor enfatizou em aula).

Enquanto lê, preencha no scratchpad uma ficha por material com cinco colunas :

| material | exemplos resolvidos | definições/avisos do professor | formalizações do gabarito | o que o guia ainda não tem |
|---|---|---|---|---|

A última coluna é a lista de trabalho da etapa 3. Arquivos com 1 linha no cache (PDF
digitalizado, sem texto) entram na ficha como "não legível" e vão para o relatório final.

## 3. Reescrever

Siga `references/formato-secao.md` (leia agora). Para cada seção de teoria, o resultado é :
**ideia (por quê) → definição na notação do professor → receita → exemplo executado do
professor → destaques → TL;DR.**

- Cada item da coluna "o que o guia ainda não tem" vira texto numa seção, com link para o
  material de onde veio (`../atividades/<arquivo>.pdf`).
- Prefira o exemplo **do professor** ao inventado. Use exemplo próprio só onde o material não tem.
- **⚠️ Cai na prova** só para o que a prova-exemplo/revisão cobra; **❌ Erro comum** de
  preferência para erros que o próprio material aponta (super-especificação, variante que sai de
  ℕ, invariante que quebra na entrada…).
- Conteúdo que só condensa (TL;DR, tabelas) não precisa de fonte; conteúdo novo precisa.
- Prova-exemplo, listas resolvidas, atividades e gabarito : mantenha; acrescente TL;DR e
  remissões às seções novas.
- Se o material sugerir um tipo de questão que as atividades não cobrem, acrescente 1–2
  atividades **novas** (variações, não cópias das listas com gabarito oficial), com gabarito no
  formato do `puc-guias` e **conferido por script** (força bruta, `lr_tabela.py`,
  `maquina_pilha.py`, `cripto_calc.py`, ou um verificador escrito no scratchpad).
- Escreva em UTF-8 (ferramentas Write/Edit). Seções grandes : reescreva-as num arquivo no
  scratchpad e concatene com o restante do guia; ajustes pontuais com Edit.

## 4. Conferir afirmações novas

Todo número, valor V/F, tabela ou contraexemplo novo que não foi copiado de um gabarito oficial
é recalculado por ferramenta antes de entrar. Anote o que foi conferido e como.

## 5. Verificar

```bash
python -I <skill>/scripts/checa_secoes.py <guia> --antes <scratchpad>/P<n>.orig.md
python -I <skill>/../puc-verificar-guias/scripts/checa_md.py <guia> --mapa <materiais>/mapa-provas.json
python -I <skill>/../puc-verificar-guias/scripts/cobertura.py <pasta_cadeira> --detalhe
```
- `checa_secoes.py` : nenhuma §x.y citada sem seção, nenhuma seção perdida, toda seção `## n.`
  com TL;DR.
- `cobertura.py` : todo material da prova linkado; a fração de termos-chave **não pode cair** em
  relação à versão anterior (rode antes e depois se tiver dúvida).
- Corrija e rode de novo até os três passarem.

## Relatório ao usuário

1. O que mudou, por seção, dizendo **de qual material** veio cada acréscimo.
2. Atividades novas e como cada gabarito foi conferido.
3. Materiais lidos que não foram usados, e por quê (não legível, só leitura de apoio, fora do
   recorte).
4. Onde está a cópia da versão anterior (caminho absoluto completo).

## Erros comuns

| Erro | Correção |
|---|---|
| Reescrever a partir do guia antigo + notas, sem abrir `atividades/` | Etapa 2 antes da 3; a ficha prova que cada material foi lido |
| Ler só o começo dos slides | `le_material.py` até o fim do deck; o fim tem exemplos e perguntas |
| Renumerar seções e quebrar o gabarito | Numeração fixa; `checa_secoes.py --antes` |
| TL;DR que repete a seção inteira | 3–6 bullets, uma frase cada, o que se decora |
| Copiar um exercício de lista com gabarito oficial como "atividade nova" | Variação com outros valores, gabarito por script |
| Afirmação nova "de cabeça" (V/F, contraexemplo) | Etapa 4 : ferramenta antes de publicar |
