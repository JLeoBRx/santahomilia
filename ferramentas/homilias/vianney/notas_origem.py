"""Origem das notas do texto francês (decisão V10, 11/12/2026).

Cada nota de frances/vNN.txt leva no cabeçalho a sua origem:

    @nota 3 1883          nota da edição de 1883 (rodapé ou «Notes» do fim do volume), com o texto de 1883 (V3)
    @nota 4 1893          nota que só existe na edição de 1893 (texto da transcrição de trabalho)
    @nota 5 projeto       nota do projeto (ex.: V8, v35)
    @nota-sem-chamada 1893

As notas de 1883 e as do projeto estão listadas, com o texto exato, em
revisao-1883/notas-tomoN.json («notas_1883» e «notas_projeto»); toda nota que não
está nessas listas é de 1893. `marcar N` põe as marcas nos sermões do tomo N e
grava em notas-tomoN.json a lista «notas_1893» (sermão, número e texto); para se
uma nota de 1883 não for achada exatamente uma vez no seu sermão.

    python3 ferramentas/homilias/vianney/notas_origem.py marcar 1
"""
import json
import os
import re
import sys
from collections import OrderedDict

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
ORIGENS = ('1883', '1893', 'projeto')
CAB = re.compile(r'^@nota(?: (?P<num>[^\s?]+)|(?P<sem>-sem-chamada))(?: (?P<origem>1883|1893|projeto))?$')


def separar(t):
    """-> (corpo, [notas]); cada nota é {'num': str|None, 'origem': str|None, 'texto': str}"""
    if '\n\n@nota' not in t:
        return t.rstrip('\n'), []
    corpo, resto = t.split('\n\n@nota', 1)
    notas = []
    for bloco in ('@nota' + resto).rstrip('\n').split('\n\n@nota'):
        if not bloco.startswith('@nota'):
            bloco = '@nota' + bloco
        cab, texto = bloco.split('\n', 1)
        m = CAB.match(cab)
        assert m, 'cabeçalho de nota desconhecido: %r' % cab
        notas.append({'num': m.group('num'), 'origem': m.group('origem'), 'texto': texto.strip('\n')})
    return corpo.rstrip('\n'), notas


def juntar(corpo, notas):
    """renumera as notas na ordem das chamadas e devolve o texto do arquivo"""
    numeradas = OrderedDict((n['num'], n) for n in notas if n['num'] is not None)
    soltas = [n for n in notas if n['num'] is None]
    ordem = []
    for m in re.finditer(r'\[\^([^\]?]+)\]', corpo):
        if m.group(1) not in ordem:
            ordem.append(m.group(1))
    assert set(ordem) == set(numeradas), set(ordem) ^ set(numeradas)
    mapa = {k: str(i) for i, k in enumerate(ordem, 1)}
    corpo = re.sub(r'\[\^([^\]?]+)\]', lambda m: '[^%s]' % mapa[m.group(1)], corpo)
    blocos = []
    for k in ordem:
        n = numeradas[k]
        blocos.append('@nota %s%s\n%s' % (mapa[k], ' ' + n['origem'] if n['origem'] else '', n['texto']))
    for n in soltas:
        blocos.append('@nota-sem-chamada%s\n%s' % (' ' + n['origem'] if n['origem'] else '', n['texto']))
    return corpo + ('\n\n' + '\n\n'.join(blocos) if blocos else '') + '\n'


def arquivo(cod):
    return os.path.join(V, 'frances', cod + '.txt')


def marcar(tomo):
    cat = json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']
    arq_notas = os.path.join(V, 'revisao-1883', 'notas-tomo%d.json' % tomo)
    reg = json.load(open(arq_notas, encoding='utf-8'), object_pairs_hook=OrderedDict)
    conhecidas = [(n, '1883') for n in reg.get('notas_1883', [])] + [(n, 'projeto') for n in reg.get('notas_projeto', [])]
    erros, so_1893, textos = [], [], {}
    for s in [x for x in cat if x['tomo'] == tomo]:
        cod = s['codigo']
        corpo, notas = separar(open(arquivo(cod), encoding='utf-8').read())
        if not notas:
            continue
        for n in notas:
            n['origem'] = None
        for item, origem in conhecidas:
            if item['sermao'] != cod:
                continue
            achadas = [n for n in notas if n['texto'] == item['texto']]
            if len(achadas) != 1:
                erros.append('%s: nota de %s achada %d vezes: %s' % (cod, origem, len(achadas), item['texto'][:60]))
                continue
            achadas[0]['origem'] = origem
        for n in notas:
            if n['origem'] is None:
                n['origem'] = '1893'
        textos[cod] = juntar(corpo, notas)
        for n in separar(textos[cod])[1]:
            if n['origem'] == '1893':
                so_1893.append(OrderedDict([('sermao', cod), ('nota_no_texto', n['num'] or 'sem chamada'), ('texto', n['texto'])]))
        # número atual das notas de 1883 e do projeto
        for item, origem in conhecidas:
            if item['sermao'] == cod:
                for n in separar(textos[cod])[1]:
                    if n['texto'] == item['texto'] and n['origem'] == origem:
                        item['nota_no_texto'] = n['num'] or 'sem chamada'
    if erros:
        print('\n'.join(erros))
        sys.exit(1)
    for cod, t in textos.items():
        open(arquivo(cod), 'w', encoding='utf-8').write(t)
    reg['notas_1893'] = so_1893
    with open(arq_notas, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('tomo %d: %d notas de 1883, %d do projeto, %d só de 1893' % (
        tomo, len(reg.get('notas_1883', [])), len(reg.get('notas_projeto', [])), len(so_1893)))


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'marcar':
        marcar(int(sys.argv[2]))
    else:
        print(__doc__)
        sys.exit(2)
