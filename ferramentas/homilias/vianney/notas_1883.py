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

    python3 ferramentas/homilias/vianney/notas_1883.py aplicar
        aplica as decisões (o mesmo resultado da simulação) a frances/ e grava
        revisao-1883/registro-notas-tomo4.json (cada nota mudada ou acrescentada,
        com a redação de 1893 como variante, e a renumeração). Só aplica se a
        conferência passar; depois de aplicada, «aplicar» e «conferir» só conferem
        o texto com o registro (idempotente).

Só o comando «aplicar» muda o texto de trabalho.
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
        renum = OrderedDict((k, mapa[k]) for k in ordem if not k.startswith('+') and mapa[k] != k)
        rel[s] = OrderedDict([('notas_antes', len(antes)), ('notas_depois', len(notas)), ('mudancas', mudou), ('renumeracao', renum)])
    json.dump(rel, open(os.path.join(destino, 'simulacao-notas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return rel


REG = os.path.join(V, 'revisao-1883', 'registro-notas-tomo4.json')


def renumeracao_1c2_11():
    arq = os.path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json')
    if not os.path.exists(arq):
        return {}
    return json.load(open(arq, encoding='utf-8'))['renumeracao']


def esperado_depois(N, R):
    """notas que cada sermão deve ter depois da aplicação: {sermao: {num ou 'sem chamada': texto}}"""
    esp = {s: {} for s in SERMOES}
    ren = {s: r['renumeracao'] for s, r in R['sermoes'].items()}
    # depois da 1C2-11 (registro-chamadas-tomo4.json), as notas de v64, v69, v75, v76 e v79 têm outro número
    # (e a nota sem chamada ganhou chamada): o número esperado é o da 1C2-09 seguido do da 1C2-11 (1C2-14)
    ren11 = renumeracao_1c2_11()

    def num(s, n):
        k = n if n == 'sem chamada' else ren.get(s, {}).get(n, n)
        return ren11.get(s, {}).get(k, k)
    for it in N['notas_1883']:
        if it['nota_no_texto']:
            esp[it['sermao']][num(it['sermao'], it['nota_no_texto'])] = it['texto_1883']
    for o in N['notas_do_texto_nao_1883']:
        esp[o['sermao']][num(o['sermao'], o['nota_no_texto'])] = o['texto']
    for a in R['alteracoes']:
        if a['tipo'] == 'inclusão':
            esp[a['sermao']][ren11.get(a['sermao'], {}).get(a['nota_depois'], a['nota_depois'])] = a['depois']
    return esp


def conferir_aplicada():
    N = ler_json()
    R = json.load(open(REG, encoding='utf-8'), object_pairs_hook=OrderedDict)
    esp = esperado_depois(N, R)
    erros = []
    total = 0
    for s in SERMOES:
        corpo, notas = separar(texto(s))
        total += len(notas)
        atual = {chave(n): n['texto'] for n in notas}
        if atual != esp[s]:
            for k in sorted(set(atual) | set(esp[s])):
                if atual.get(k) != esp[s].get(k):
                    erros.append('%s nota %s: %r × esperado %r' % (s, k, (atual.get(k) or '')[:60], (esp[s].get(k) or '')[:60]))
    for a in R['alteracoes']:
        if a['tipo'] == 'inclusão':
            corpo = separar(texto(a['sermao']))[0]
            m11 = renumeracao_1c2_11().get(a['sermao'], {})
            trecho = re.sub(r'\[\^(\d+)\]', lambda x: '[^%s]' % m11.get(x.group(1), x.group(1)), a['corpo_depois'])
            if corpo.count(trecho) != 1:
                erros.append('%s: chamada da inclusão %s fora do lugar' % (a['sermao'], a['id']))
    return erros, total


def aplicar():
    import shutil
    import tempfile
    if os.path.exists(REG):
        erros, total = conferir_aplicada()
        return 'já aplicada', erros, total
    erros, _ = conferir()
    assert not erros, 'a conferência falhou; nada aplicado: %s' % erros[:3]
    N = ler_json()
    tmp = tempfile.mkdtemp()
    rel = simular(tmp)
    por_id = {it['id']: it for it in N['notas_1883']}
    alt = []
    for s, r in rel.items():
        for m in r['mudancas']:
            it = por_id[m['id']]
            a = OrderedDict([('sermao', s), ('id', m['id']), ('tipo', 'texto de 1883' if m['antes'] is not None else 'inclusão'),
                             ('nota_antes', m['nota_antes']), ('nota_depois', m['nota_depois']),
                             ('origem_1883', it['origem_1883']), ('pagina_1883_pdf', it['pagina_1883_pdf'])])
            if m['antes'] is not None:
                a['variante_1893'] = m['antes']
            else:
                a['corpo_antes'] = m['corpo_antes']
                a['corpo_depois'] = re.sub(r'\[\^\+\]', '[^%s]' % m['nota_depois'], it['inclusao_proposta']['trecho_com_a_chamada'])
                if it['id'] == 'v77-1883-3':
                    a['variante_1893'] = '(sermon sur le martyr des Machabées)'
            a['depois'] = m['depois']
            a['decisao'] = 'V3' if m['antes'] is not None else ('V3, V20' if m['id'] in ('v72-1883-2', 'v75-1883-2') else ('V3, V17' if m['id'] == 'v77-1883-3' else 'V3'))
            alt.append(a)
    for s in SERMOES:
        shutil.copyfile(os.path.join(tmp, 'frances', s + '.txt'), os.path.join(V, 'frances', s + '.txt'))
    R = OrderedDict([
        ('_leia', ['Aplicação da tarefa 1C2-09 (notas de 1883 do tomo 4), por autorização do responsável de 14/12/2026, conforme revisao-1883/notas-tomo4.json e a decisão V20. '
                   'alteracoes: cada nota que recebeu o texto de 1883 (tipo «texto de 1883», com a redação de 1893 em variante_1893) e cada nota acrescentada (tipo «inclusão», com o trecho do corpo antes e depois). '
                   'nota_antes e nota_depois: número antes e depois da aplicação (as notas são renumeradas pela ordem das chamadas). '
                   'sermoes.renumeracao: o novo número das notas que mudaram de número (as demais mantêm o número). '
                   'As notas que já eram iguais a 1883 e as que não são de 1883 não mudaram de texto.']),
        ('tarefa', '1C2-09'),
        ('data', '2026-12-14'),
        ('alteracoes', alt),
        ('sermoes', OrderedDict((s, OrderedDict([('notas_antes', r['notas_antes']), ('notas_depois', r['notas_depois']), ('renumeracao', r['renumeracao'])]))
                                for s, r in rel.items())),
    ])
    open(REG, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1) + '\n')
    shutil.rmtree(tmp)
    erros, total = conferir_aplicada()
    return 'aplicada', erros, total


if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == 'conferir':
        erros, total = conferir_aplicada() if os.path.exists(REG) else conferir()
        for e in erros:
            print('ERRO', e)
        print('notas nos 16 sermões:', total, '| erros:', len(erros))
        sys.exit(1 if erros else 0)
    elif len(sys.argv) == 2 and sys.argv[1] == 'aplicar':
        estado, erros, total = aplicar()
        for e in erros:
            print('ERRO', e)
        print(estado, '| notas nos 16 sermões:', total, '| erros:', len(erros))
        sys.exit(1 if erros else 0)
    elif len(sys.argv) == 3 and sys.argv[1] == 'simular':
        assert not os.path.exists(REG), 'a 1C2-09 já foi aplicada; a simulação parte do texto anterior'
        assert os.path.abspath(sys.argv[2]) != os.path.abspath(V), 'a simulação não grava em frances/'
        rel = simular(sys.argv[2])
        print('simulação gravada em', sys.argv[2], '| sermões com mudança:', sum(1 for r in rel.values() if r['mudancas']),
              '| notas mudadas ou acrescentadas:', sum(len(r['mudancas']) for r in rel.values()))
    else:
        print(__doc__)
        sys.exit(2)
