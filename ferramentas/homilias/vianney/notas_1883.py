"""Notas da edição de 1883 no tomo 4 (Etapa 1C2, tarefa 1C2-09).

Lê revisao-1883/notas-tomo4.json (conferência e decisões propostas) e:

    python3 ferramentas/homilias/vianney/notas_1883.py conferir
        confere o arquivo com o texto atual de frances/: o texto atual de cada nota,
        o trecho de cada chamada (uma só vez no sermão), as inclusões propostas e a
        lista das demais notas de v64–v79 (todas as notas dos 16 sermões aparecem
        uma vez, como nota de 1883 ou como nota que não é de 1883).

    python3 ferramentas/homilias/vianney/notas_1883.py simular <pasta>
        grava em <pasta>/frances/ os 16 sermões como ficariam com as decisões
        propostas (texto de 1883 nas notas de 1883; as inclusões propostas, com a
        opção indicada em «duvidas»), renumerando as notas pela ordem das chamadas.
        Não toca em frances/. Grava também <pasta>/simulacao-notas.json com, para
        cada sermão, cada nota antes e depois e o novo número.

Nada é aplicado ao texto de trabalho por esta ferramenta.
"""
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(__file__))
from notas_origem import separar, juntar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
ARQ = os.path.join(V, 'revisao-1883', 'notas-tomo4.json')
SERMOES = ['v%d' % n for n in range(64, 80)]


def ler_json():
    return json.load(open(ARQ, encoding='utf-8'), object_pairs_hook=OrderedDict)


def texto(cod, base=V):
    return open(os.path.join(base, 'frances', cod + '.txt'), encoding='utf-8').read()


def chave(n):
    return n['num'] if n['num'] is not None else 'sem chamada'


def conferir():
    N = ler_json()
    erros = []
    vistas = {}
    for it in N['notas_1883']:
        s = it['sermao']
        corpo, notas = separar(texto(s))
        if corpo.count(it['trecho_no_texto']) != 1:
            erros.append('%s: trecho %r aparece %d vezes' % (it['id'], it['trecho_no_texto'], corpo.count(it['trecho_no_texto'])))
        if it['nota_no_texto']:
            achadas = [n for n in notas if chave(n) == it['nota_no_texto']]
            if len(achadas) != 1:
                erros.append('%s: nota %s não achada' % (it['id'], it['nota_no_texto']))
                continue
            if achadas[0]['texto'] != it['texto_atual']:
                erros.append('%s: texto atual da nota %s difere do registrado' % (it['id'], it['nota_no_texto']))
            vistas.setdefault(s, []).append(it['nota_no_texto'])
            if it['nota_no_texto'] != 'sem chamada' and '[^%s]' % it['nota_no_texto'] not in it['trecho_no_texto']:
                erros.append('%s: o trecho não traz a chamada [^%s]' % (it['id'], it['nota_no_texto']))
        else:
            inc = it.get('inclusao_proposta')
            if not inc or inc['trecho_no_texto'] != it['trecho_no_texto'] or inc['trecho_com_a_chamada'].count('[^+]') != 1:
                erros.append('%s: inclusão proposta incompleta' % it['id'])
            elif any(n['texto'] == inc['texto_da_nota'] for n in notas) and it['id'] != 'v72-1883-2':
                erros.append('%s: a nota a acrescentar já existe no sermão' % it['id'])
        if not it['decisao_proposta']:
            erros.append('%s: sem decisão proposta' % it['id'])
    for o in N['notas_do_texto_nao_1883']:
        vistas.setdefault(o['sermao'], []).append(o['nota_no_texto'])
        corpo, notas = separar(texto(o['sermao']))
        ach = [n for n in notas if chave(n) == o['nota_no_texto']]
        if len(ach) != 1 or ach[0]['texto'] != o['texto']:
            erros.append('%s nota %s: não confere com o texto atual' % (o['sermao'], o['nota_no_texto']))
    total = 0
    for s in SERMOES:
        corpo, notas = separar(texto(s))
        total += len(notas)
        todas = sorted(chave(n) for n in notas)
        if sorted(vistas.get(s, [])) != todas:
            erros.append('%s: notas do sermão e notas do arquivo não batem (%s × %s)' % (s, todas, sorted(vistas.get(s, []))))
    ids = {it['id'] for it in N['notas_1883']}
    for d in N['duvidas']:
        if d['id'] not in ids:
            erros.append('dúvida %s sem item' % d['id'])
    return erros, total


def simular(destino):
    N = ler_json()
    por = OrderedDict()
    for it in N['notas_1883']:
        por.setdefault(it['sermao'], []).append(it)
    os.makedirs(os.path.join(destino, 'frances'), exist_ok=True)
    rel = OrderedDict()
    for s in SERMOES:
        corpo, notas = separar(texto(s))
        antes = {chave(n): n['texto'] for n in notas}
        mudou = []
        novos = 0
        for it in por.get(s, []):
            if it['nota_no_texto']:
                n = [x for x in notas if chave(x) == it['nota_no_texto']][0]
                if n['texto'] != it['texto_1883']:
                    mudou.append(OrderedDict([('id', it['id']), ('nota_antes', it['nota_no_texto']), ('antes', n['texto']), ('depois', it['texto_1883'])]))
                n['texto'] = it['texto_1883']
                n['_id'] = it['id']
            else:
                inc = it['inclusao_proposta']
                novos += 1
                k = '+%d' % novos
                assert corpo.count(inc['trecho_no_texto']) == 1, it['id']
                corpo = corpo.replace(inc['trecho_no_texto'], inc['trecho_com_a_chamada'].replace('[^+]', '[^%s]' % k))
                notas.append({'num': k, 'origem': None, 'texto': inc['texto_da_nota'], '_id': it['id']})
                mudou.append(OrderedDict([('id', it['id']), ('nota_antes', None), ('antes', None), ('depois', inc['texto_da_nota']),
                                          ('corpo_antes', inc['trecho_no_texto']), ('corpo_depois', inc['trecho_com_a_chamada'])]))
        ids = [(n.get('_id'), n['num']) for n in notas]
        novo = juntar(corpo, [{k: v for k, v in n.items() if k != '_id'} for n in notas])
        open(os.path.join(destino, 'frances', s + '.txt'), 'w', encoding='utf-8').write(novo)
        # novo número de cada nota de 1883
        ordem = []
        for m in re.finditer(r'\[\^([^\]?]+)\]', corpo):
            if m.group(1) not in ordem:
                ordem.append(m.group(1))
        mapa = {k: str(i) for i, k in enumerate(ordem, 1)}
        for m_ in mudou:
            num = [n for (i, n) in ids if i == m_['id']][0]
            m_['nota_depois'] = mapa.get(num, 'sem chamada')
        rel[s] = OrderedDict([('notas_antes', len(antes)), ('notas_depois', len(notas)), ('mudancas', mudou)])
    json.dump(rel, open(os.path.join(destino, 'simulacao-notas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return rel


if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == 'conferir':
        erros, total = conferir()
        for e in erros:
            print('ERRO', e)
        print('notas nos 16 sermões:', total, '| erros:', len(erros))
        sys.exit(1 if erros else 0)
    elif len(sys.argv) == 3 and sys.argv[1] == 'simular':
        assert os.path.abspath(sys.argv[2]) != os.path.abspath(V), 'a simulação não grava em frances/'
        rel = simular(sys.argv[2])
        print('simulação gravada em', sys.argv[2], '| sermões com mudança:', sum(1 for r in rel.values() if r['mudancas']),
              '| notas mudadas ou acrescentadas:', sum(len(r['mudancas']) for r in rel.values()))
    else:
        print(__doc__)
        sys.exit(2)
