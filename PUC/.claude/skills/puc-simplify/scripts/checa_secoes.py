"""Confere as referências "§x.y" de um guia contra os títulos de seção.

Uso: python -I checa_secoes.py <guia.md> [--antes <guia_antigo.md>]

- Lista cada "§n" / "§n.m" citado que não tem título "## n." / "### n.m".
- Com --antes, lista seções que existiam no guia antigo e sumiram no novo
  (renumerar quebra as remissões do gabarito).
- Conta seções de conteúdo (## n.) sem bloco TL;DR antes da próxima seção.
"""
import re, sys
sys.stdout.reconfigure(encoding='utf-8')

def secoes(texto):
    return set(re.findall(r'^#{2,3} (\d+(?:\.\d+)?)\.?\s', texto, re.M))

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(2)
    guia = open(args[0], encoding='utf-8').read()
    tem = secoes(guia)
    refs = set(re.findall(r'§(\d+(?:\.\d+)?)', guia))
    faltam = sorted(r for r in refs if r not in tem)
    ok = True
    if faltam:
        ok = False
        print('Referências sem seção:', ', '.join('§' + f for f in faltam))
    if '--antes' in args:
        antigo = open(args[args.index('--antes') + 1], encoding='utf-8').read()
        sumiram = sorted(secoes(antigo) - tem, key=lambda s: [int(p) for p in s.split('.')])
        if sumiram:
            ok = False
            print('Seções que sumiram desde a versão anterior:', ', '.join(sumiram))
    blocos = re.split(r'^(?=## \d+\.)', guia, flags=re.M)[1:]
    sem = [b.splitlines()[0] for b in blocos if not re.search(r'TL;DR', b, re.I)]
    if sem:
        ok = False
        print('Seções sem TL;DR:'); [print('  ', s) for s in sem]
    print('✔ seções e TL;DR ok' if ok else '✘ corrija os itens acima')
    sys.exit(0 if ok else 1)

main()
