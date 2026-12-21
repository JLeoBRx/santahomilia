#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tarefa 1C3-07 (tomo 4): medida das diferenças com a edição de 1883 refeita depois da V13 e da 1C3.

    python3 ferramentas/homilias/vianney/medida_final_1883.py medir LEVANTAMENTO_ANTES.json LEVANTAMENTO_AGORA.json
    python3 ferramentas/homilias/vianney/medida_final_1883.py conferir

medir     LEVANTAMENTO_ANTES é o levantamento (levantamento_1883.py levantar 4 PASTA_OCR2 SAIDA ARQ) do texto de antes da
          aplicação da V13 (o do commit ba887e9); tem de ser, item a item, o da medida da 1C2-13 (medida-tomo4.json).
          LEVANTAMENTO_AGORA é o mesmo levantamento (mesma ferramenta, mesmos dois OCR) do texto de agora. Cada diferença
          de agora é pareada com a de antes (medida_1883.parear) e recebe a explicação: a pontuação, a decisão da V13 que
          a conferiu na imagem; o resto, a explicação da medida da 1C2-13, que continua valendo. Cada diferença de antes
          que sumiu recebe a decisão que a resolveu. Grava revisao-1883/medida-tomo4-final.json. Uma diferença sem par ou
          sem explicação é erro. O segundo OCR fica fora do repositório, como na 1C2-13.
conferir  confere o registro com os arquivos (não refaz o levantamento): pares com a medida da 1C2-13 e com as decisões
          da V13, contagens, trocas de caixa da V13, mudanças fora da contagem, parênteses da V11 e o texto de agora.
"""
import json
import os
import sys
from collections import Counter, OrderedDict as O

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import camadas_1883  # noqa: E402
import medida_1883 as M  # noqa: E402

V = M.V
RV = M.RV
REG = os.path.join(RV, 'medida-tomo4-final.json')
DATA = '2026-12-17'
BASE_ANTES = 'ba887e9'

# a decisão da V13 (revisao-1883/pontuacao-tomo4.json) de cada diferença de pontuação que continua acusada
V13_RESTA = O([
    ('texto', ('conferida na imagem na V13: 1883 imprime o sinal do texto de trabalho; a diferença é da leitura do OCR 1', 'conferida_na_imagem')),
    ('outra', ('conferida na imagem na V13: 1883 imprime uma terceira leitura, aplicada ao texto; o OCR 1 lê outra coisa', 'conferida_na_imagem')),
    ('fora', ('conferida na imagem na V13 e deixada fora dela (não é pontuação: convenção do número de seção ou hífen de palavra composta)', 'conferida_na_imagem')),
    ('erro1883', ('erro evidente de 1883 conferido na imagem na V13 (V5): o texto fica e o erro fica registrado (pontuacao-aplicacao-tomo4.json, «mantidos_v5»)', 'preservada')),
    ('ilegivel', ('a imagem de 1883 não permite confirmar a leitura (V13): o texto fica, sem solução documental', 'sem_solucao_documental')),
])
# diferenças de antes que sumiram sem ser pontuação aplicada pela V13: a troca que as resolveu
RESOLVIDAS = O([
    ('v64-o009', ('V13 (caixa)', 'v64-s015')),
    ('v67-o005', ('V13 (caixa)', 'v67-s017')),
    ('v71-o008', ('V13 (caixa)', 'v71-s021')),
    ('v72-o011', ('V13 (caixa)', 'v72-s023')),
    ('v77-o004', ('V13 (caixa)', 'v77-s010')),
    ('v79-o004', ('V13 (caixa)', 'v79-s003')),
    ('v66-s002', ('1C3-06', 'D08')),
])
# contadores fora da contagem que mudaram depois da V13, com a explicação (conferir exige estas mudanças e só elas)
FORA_EXPLICADA = O([
    ('números de seção e enumerações iguais', (2, 'v64 «I. – Avant» (1C3-05, A025: o algarismo «1.» lido como I) e v66 '
     '«I. – Si» (1C3-06, D08): o número de seção passa a ser igual ao de 1883.')),
    ('travessão depois do número de seção (convenção do texto de trabalho)', (2, 'os mesmos dois números de seção: com o '
     'número igual ao de 1883, o travessão do projeto passa a ser contado como a convenção do texto de trabalho.')),
])
# parênteses da V11 cujo trecho registrado deixou de aparecer letra por letra porque a V13 aplicou a pontuação de 1883 ao
# lado dele; o parêntese continua no texto (sinal em «parentese»)
V11_TRECHO_V13 = O([
    ('v68-p003', ('(en lui montrant saint Dominique et saint François)', 'v68-s018')),
    ('v72-p003', ('(détail)', 'v72-s003')),
    ('v77-p001', ('(ce que je ne crois pas,)', 'v77-s004')),
    ('v77-p007', ('(je ne veux pas dire un chrétien lâche, qu’un malheureux respect humain', 'v77-s018')),
    ('v78-p012', ('(on l’appelait apostat', 'v78-s009, v78-s010')),
])
# item cuja explicação na 1C2-13 uma decisão posterior tornou antiga: a explicação de agora é a da decisão, e a da 1C2-13
# fica no item, em «explicacao_na_1C2_13» (histórico)
DECIDIDAS_DEPOIS = O([
    ('v64-007', ('preservado por decisão do responsável (V17, decisao_v64, 2026-12-15; V24): «(Note du Saint.)» fica exatamente onde '
                 'está, hoje o §17 (a frase «Saint Jean / Chrysostome» continua partida entre o §16 e o §18), sem mover, excluir, '
                 'reclassificar nem atribuir a uma nota; a origem do fragmento não foi demonstrada; só prova documental nova reabre o caso',
                 'V17 (decisao_v64) e V24 (registro-editorial.json)')),
    ('v70-001', ('1883 (p. 123 do PDF) abre com capitular ornada: «Quelle bonté, M. F., quelle tendresse de la»; o OCR 1 não '
                 'leu a linha. As palavras e a pontuação estão de acordo com 1883: o «M F.» do texto foi corrigido para «M. F.» '
                 'na 1C3-08 (correcao-final-1c3.json, C01); a diferença que resta é só a linha que o OCR 1 não lê',
                 '1C2-13 (conferido na imagem) e 1C3-08 (revisao-1883/correcao-final-1c3.json)')),
])
# medidas refeitas depois da 1C3-07 sobre o texto de agora (mesma ferramenta, mesmos dois OCR)
ATUALIZACOES = [
    O([('data', '2026-12-19'), ('tarefa', '1C3-08'),
       ('o_que', 'Medida refeita depois da correção de v70 (1C3-08, «M F.» → «M. F.»): o levantamento do texto de agora é, '
                 'item a item, o da 1C3-07, fora o trecho de v70-001, que passa a ter «M. F.». v70-001 continua acusado, porque o '
                 'OCR 1 não lê a linha da capitular; a explicação foi atualizada e a da 1C2-13 fica no item. As contagens não mudam.')]),
]
CLASSES = O([
    ('conferida_na_imagem', 'vista na imagem de 1883: o texto está de acordo com 1883 (a diferença é do OCR) ou ficou por decisão tomada diante da imagem'),
    ('por_regra_sem_imagem', 'não vista na imagem: regra aprovada que não restaura a forma de 1883 (V11, ortografia e hífens de palavras compostas) ou o segundo OCR lê como o texto (V18)'),
    ('preservada', 'vista na imagem e preservada por decisão: erro evidente de 1883 (V5) e v64 «(Note du Saint.)» (V17, V24)'),
    ('sem_solucao_documental', 'vista na imagem sem leitura segura: o texto fica e a pendência fica registrada'),
])


def classe_1c2(m):
    if m['base'].startswith('V17'):
        return 'preservada'
    return 'conferida_na_imagem' if m['vista_na_imagem'] else 'por_regra_sem_imagem'


def ler_lev(arq):
    with open(arq, encoding='utf-8') as f:
        return json.load(f)


def montar(L_antes, L_agora):
    erros = []
    antes, agora = L_antes['itens'], L_agora['itens']
    med = M.jl('medida-tomo4.json')
    if [i['id'] for i in antes] != [i['id'] for i in med['itens']] or any(
            a[k] != b[k] for a, b in zip(antes, med['itens']) for k in ('sermao', 'categoria', 'triagem', 'texto_de_trabalho', 'ocr1')):
        erros.append('o levantamento de antes não é, item a item, o da medida da 1C2-13')
        return None, erros
    MED = {i['id']: i for i in med['itens']}
    V13 = {i['id']: i for i in M.jl('pontuacao-tomo4.json')['itens']}
    APL = {i['id']: i for i in M.jl('pontuacao-aplicacao-tomo4.json')['itens']}
    par, usados = M.parear(antes, agora)
    itens = []
    for d in agora:
        p = par.get(d['id'])
        if not p:
            erros.append('%s: diferença nova, sem par no levantamento de antes da V13' % d['id'])
            continue
        b = p[0]
        if d['categoria'] == 'pontuacao':
            v = V13.get(b)
            if not v or v['decisao'] not in V13_RESTA:
                erros.append('%s: pontuação sem decisão da V13 que a explique (%s)' % (d['id'], v and v['decisao']))
                continue
            exp, classe = V13_RESTA[v['decisao']]
            nota = v.get('nota')
            exp = exp + ('; ' + nota if nota else '') + ' (folha %s)' % v['folha']
            base, vista, onde = 'V13 (revisao-1883/pontuacao-tomo4.json, %s)' % v['decisao'], True, 'V13'
        else:
            m = MED[b]
            exp, base, vista, onde, classe = m['explicacao'], m['base'], m['vista_na_imagem'], m['vista_em'], classe_1c2(m)
        if not exp:
            erros.append('%s: sem explicação' % d['id'])
        it = O([('id', d['id']), ('sermao', d['sermao']), ('categoria', d['categoria']), ('subcategoria', d['subcategoria']),
                ('triagem', d['triagem']), ('bloco', d['bloco']), ('texto_de_trabalho', d['texto_de_trabalho']),
                ('ocr1', d['ocr1']), ('ocr2', d.get('ocr2')), ('pagina_1883_pdf', d.get('pagina_1883_pdf')),
                ('item_antes', b), ('como', p[1]), ('explicacao', exp), ('base', base), ('vista_na_imagem', vista),
                ('vista_em', onde), ('classe', classe)])
        if b in DECIDIDAS_DEPOIS:
            it['explicacao'], it['base'] = DECIDIDAS_DEPOIS[b]
            it['explicacao_na_1C2_13'] = exp
        itens.append(it)
    resolvidas, lista = Counter(), []
    for b in antes:
        if b['id'] in usados:
            continue
        v = V13.get(b['id'])
        if b['categoria'] == 'pontuacao' and v and v['decisao'] == '1883' and b['id'] in APL:
            resolvidas['V13: pontuação de 1883 conferida na imagem e aplicada'] += 1
        elif b['id'] in RESOLVIDAS:
            tarefa, ref = RESOLVIDAS[b['id']]
            if tarefa == 'V13 (caixa)':
                x = APL.get(ref)
                if not x or x['codigo'] != b['sermao'] or not (x.get('caixa') or {}).get('muda'):
                    erros.append('%s: troca de caixa %s da V13 não confere' % (b['id'], ref))
                resolvidas['V13: caixa da palavra seguinte conferida na imagem e aplicada com o sinal de 1883'] += 1
            else:
                resolvidas['1C3-06: número de seção «I. – » (V24)'] += 1
            lista.append(O([('id', b['id']), ('sermao', b['sermao']), ('categoria', b['categoria']), ('texto_de_trabalho', b['texto_de_trabalho']),
                            ('ocr1', b['ocr1']), ('resolvida_por', tarefa), ('referencia', ref)]))
        else:
            erros.append('%s (%s): sumiu sem decisão que a explique' % (b['id'], b['categoria']))
    if sorted(x['id'] for x in lista) != sorted(RESOLVIDAS):
        erros.append('resolvidas fora da V13: diferentes das registradas')
    # mudanças fora da contagem
    fa, fd = L_antes['fora_da_contagem'], L_agora['fora_da_contagem']
    mud = O()
    for k in sorted(set(fa) | set(fd)):
        a, d = fa.get(k, 0), fd.get(k, 0)
        if a != d:
            e = FORA_EXPLICADA.get(k)
            if not e or e[0] != d - a:
                erros.append('fora da contagem: «%s» %d → %d sem explicação' % (k, a, d))
            mud[k] = O([('antes', a), ('agora', d), ('explicacao', e[1] if e else None)])
    if list(mud) != list(FORA_EXPLICADA):
        erros.append('fora da contagem: mudanças diferentes das explicadas')
    return O([('itens', itens), ('resolvidas', resolvidas), ('resolvidas_fora_da_v13', lista), ('fora', (fa, fd, mud)),
              ('sermoes', (L_antes['sermoes'], L_agora['sermoes'])), ('v11', (L_antes['parenteses_V11'], L_agora['parenteses_V11']))]), erros


def parenteses_v11():
    """os parênteses da V11 continuam; os trechos que a V13 mudou ao lado ficam registrados com o sinal de agora"""
    reg = M.jl('parenteses-tomo4.json')['itens']
    erros, mud = [], []
    for i in reg:
        if i['acao'] not in ('A', 'P') or not i['depois']:
            continue
        t = camadas_1883.ler(i['sermao'])
        if i['depois'] in t or (i['id'] in M.V11_TRECHO_MUDADO and M.V11_TRECHO_MUDADO[i['id']][0] in t):
            continue
        x = V11_TRECHO_V13.get(i['id'])
        if not x or x[0] not in t:
            erros.append('%s: parêntese da V11 sem o trecho registrado nem o parêntese' % i['id'])
            continue
        mud.append(O([('id', i['id']), ('trecho_da_V11', i['depois']), ('parentese', x[0]), ('troca_da_V13', x[1])]))
    if sorted(x['id'] for x in mud) != sorted(V11_TRECHO_V13):
        erros.append('parênteses da V11: trechos mudados pela V13 diferentes dos registrados')
    return mud, erros


def resumo(itens):
    cat = lambda L: O(sorted(Counter(i['categoria'] for i in L).items()))  # noqa: E731
    return O([('diferencas', len(itens)), ('por_categoria', cat(itens)),
              ('por_triagem', O(sorted(Counter('%s/%s' % (i['categoria'], i['triagem']) for i in itens).items()))),
              ('por_classe', O((k, sum(1 for i in itens if i['classe'] == k)) for k in CLASSES)),
              ('vistas_na_imagem', sum(1 for i in itens if i['vista_na_imagem'])),
              ('vistas_por_tarefa', O(sorted(Counter(i['vista_em'] for i in itens if i['vista_na_imagem']).items()))),
              ('nao_vistas', sum(1 for i in itens if not i['vista_na_imagem'])),
              ('nao_vistas_por_base', O(sorted(Counter(i['base'] for i in itens if not i['vista_na_imagem']).items())))])


def medir(arq_antes, arq_agora):
    L_antes, L_agora = ler_lev(arq_antes), ler_lev(arq_agora)
    r, erros = montar(L_antes, L_agora)
    if r is None:
        return None, erros
    pv, e2 = parenteses_v11()
    erros += e2
    med = M.jl('medida-tomo4.json')
    fa, fd, mud = r['fora']
    sa, sd = r['sermoes']
    reg = O()
    reg['_leia'] = [
        'Tarefa 1C3-07: medida das diferenças entre o texto do tomo 4 e a edição de 1883, refeita depois da aplicação da V13 '
        'e das tarefas 1C3-03 a 1C3-06 (a medida da 1C2-13, medida-tomo4.json, é anterior à V13 e fica como estava). '
        'Gerado por ferramentas/homilias/vianney/medida_final_1883.py medir.',
        'Antes: o levantamento do texto de antes da aplicação da V13 (commit %s), refeito com a mesma ferramenta e os mesmos '
        'dois OCR: é, item a item, o da medida da 1C2-13 (980 diferenças). Agora: o mesmo levantamento sobre o texto de agora.' % BASE_ANTES,
        'Cada diferença de agora tem par numa diferença de antes («item_antes», o mesmo id da medida da 1C2-13 e, na '
        'pontuação, da V13). A explicação da pontuação é a decisão da V13, que viu cada item na imagem; a das outras '
        'categorias é a da medida da 1C2-13, que continua valendo (o texto dessas diferenças não mudou), fora os itens que '
        'uma decisão posterior tornou antigos (v64-007, V17 e V24; v70-001, 1C3-08): estes trazem a explicação de agora e '
        'guardam a da 1C2-13 em «explicacao_na_1C2_13».',
        '«classe»: conferida_na_imagem, por_regra_sem_imagem, preservada ou sem_solucao_documental (ver «classes»). A '
        'concordância dos OCR não é confirmação documental (V18).',
        'O levantamento só compara o corpo (epígrafe e parágrafos); as notas, as chamadas e os cabeçalhos foram conferidos '
        'nas suas tarefas (1C2-09 a 1C2-12, 1C3-01, 1C3-02).',
    ]
    reg['tomo'] = 4
    reg['tarefa'] = '1C3-07'
    reg['data'] = DATA
    reg['atualizacoes'] = ATUALIZACOES
    reg['classes'] = CLASSES
    reg['antes'] = O([('base', 'levantamento do texto de %s (antes da aplicação da V13), igual item a item ao da medida da 1C2-13 '
                               '(revisao-1883/medida-tomo4.json)' % BASE_ANTES),
                      ('diferencas', len(L_antes['itens'])), ('por_categoria', med['depois']['por_categoria'])])
    reg['agora'] = resumo(r['itens'])
    reg['agora']['base'] = 'levantamento do texto de agora (mesma ferramenta e mesmos dois OCR)'
    reg['agora'].move_to_end('base', last=False)
    reg['agora']['novas'] = 0
    reg['agora']['sem_explicacao'] = sum(1 for e in erros if 'sem explicação' in e)
    reg['resolvidas'] = O([('total', sum(r['resolvidas'].values())), ('por_decisao', O(sorted(r['resolvidas'].items()))),
                           ('fora_da_v13_pontuacao', r['resolvidas_fora_da_v13'])])
    reg['fora_da_contagem'] = O([('_leia', 'Quinta classe da V18: o que o levantamento não conta como diferença. Cada mudança '
                                           'de contador entre antes e agora foi localizada e tem explicação.'),
                                 ('antes', O(sorted(fa.items()))), ('agora', O(sorted(fd.items()))), ('mudancas', mud)])
    reg['parenteses_V11'] = O([('_leia', 'Os parênteses da V11 continuam no texto. Os trechos que a V13 mudou ao lado do parêntese '
                                         '(pontuação de 1883) não aparecem mais letra por letra; cada um tem o parêntese e a troca '
                                         'da V13. Os que uma decisão da 1C2 mudou estão na medida da 1C2-13.'),
                               ('levantamento_antes', L_antes['parenteses_V11']), ('levantamento_agora', L_agora['parenteses_V11']),
                               ('trecho_mudado_pela_V13', pv)])
    reg['sermoes_mudancas'] = O((c, O((k, O([('antes', sa[c][k]), ('agora', sd[c][k])])) for k in sd[c] if sa[c].get(k) != sd[c][k]))
                                for c in sd if any(sa[c].get(k) != sd[c][k] for k in sd[c]))
    por_sermao = O()
    for c in M.DE_1883:
        dd = [x for x in r['itens'] if x['sermao'] == c]
        por_sermao[c] = O([('antes', med['por_sermao'][c]['depois']), ('agora', len(dd))]
                          + [(k, sum(1 for x in dd if x['classe'] == k)) for k in CLASSES])
    reg['por_sermao'] = por_sermao
    reg['itens'] = r['itens']
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    return reg, erros


def conferir():
    erros = []
    r = M.jl('medida-tomo4-final.json')
    med = {i['id']: i for i in M.jl('medida-tomo4.json')['itens']}
    V13 = {i['id']: i for i in M.jl('pontuacao-tomo4.json')['itens']}
    APL = {i['id']: i for i in M.jl('pontuacao-aplicacao-tomo4.json')['itens']}
    itens = r['itens']
    usados = [i['item_antes'] for i in itens]
    if len(set(usados)) != len(usados):
        erros.append('item de antes pareado duas vezes')
    if not set(DECIDIDAS_DEPOIS) <= set(usados):
        erros.append('decisão posterior registrada para item que não está na medida')
    if json.loads(json.dumps(ATUALIZACOES)) != r.get('atualizacoes'):
        erros.append('atualizações da medida diferentes das registradas na ferramenta')
    for i in itens:
        b = med.get(i['item_antes'])
        if not b or b['sermao'] != i['sermao'] or b['categoria'] != i['categoria']:
            erros.append('%s: par com a medida da 1C2-13 não confere' % i['id'])
            continue
        if i['categoria'] == 'pontuacao':
            v = V13[i['item_antes']]
            if v['decisao'] not in V13_RESTA or i['classe'] != V13_RESTA[v['decisao']][1] or not i['explicacao'].startswith(V13_RESTA[v['decisao']][0]):
                erros.append('%s: explicação diferente da decisão da V13' % i['id'])
        elif i['item_antes'] in DECIDIDAS_DEPOIS:
            if ((i['explicacao'], i['base']) != DECIDIDAS_DEPOIS[i['item_antes']] or i.get('explicacao_na_1C2_13') != b['explicacao']
                    or (i['vista_na_imagem'], i['classe']) != (b['vista_na_imagem'], classe_1c2(b))):
                erros.append('%s: explicação diferente da decisão posterior registrada (ou histórico da 1C2-13 ausente)' % i['id'])
        elif (i['explicacao'], i['base'], i['vista_na_imagem'], i['classe']) != (b['explicacao'], b['base'], b['vista_na_imagem'], classe_1c2(b)):
            erros.append('%s: explicação diferente da medida da 1C2-13' % i['id'])
        elif 'explicacao_na_1C2_13' in i:
            erros.append('%s: histórico da 1C2-13 sem decisão posterior registrada' % i['id'])
        if not i['explicacao']:
            erros.append('%s: sem explicação' % i['id'])
        if i['texto_de_trabalho'] and i['categoria'] != 'rodape_no_corpo' and i['texto_de_trabalho'] not in camadas_1883.ler(i['sermao']):
            erros.append('%s: «%s» não está no texto de agora' % (i['id'], i['texto_de_trabalho']))
    # o que sumiu: as 393 trocas de pontuação de 1883 do tomo 4, as 6 de caixa e o número de seção de v66
    sumiram = set(med) - set(usados)
    v13_1883 = {k for k, v in V13.items() if v['decisao'] == '1883'}
    if sumiram != v13_1883 | set(RESOLVIDAS):
        erros.append('diferenças que sumiram diferentes das 393 da V13 e das %d registradas' % len(RESOLVIDAS))
    if not v13_1883 <= set(APL):
        erros.append('decisão «1883» da V13 sem troca aplicada')
    for x in r['resolvidas']['fora_da_v13_pontuacao']:
        if x['resolvida_por'] == 'V13 (caixa)' and not (APL[x['referencia']].get('caixa') or {}).get('muda'):
            erros.append('%s: troca de caixa não confere' % x['id'])
    if r['resolvidas']['total'] != len(sumiram):
        erros.append('total de resolvidas diferente')
    rr = resumo(itens)
    for k in rr:
        if json.loads(json.dumps(rr[k])) != r['agora'][k]:
            erros.append('resumo «%s» diferente do recalculado' % k)
    for c, x in r['por_sermao'].items():
        if x['agora'] != sum(1 for i in itens if i['sermao'] == c):
            erros.append('%s: contagem por sermão' % c)
    if {k: (v['agora'] - v['antes']) for k, v in r['fora_da_contagem']['mudancas'].items()} != {k: v[0] for k, v in FORA_EXPLICADA.items()}:
        erros.append('fora da contagem: mudanças diferentes das explicadas')
    pv, e2 = parenteses_v11()
    erros += e2
    if json.loads(json.dumps(pv)) != r['parenteses_V11']['trecho_mudado_pela_V13']:
        erros.append('parênteses da V11: registro diferente do texto')
    for c, t in (('v64', 'I. – Avant que la croix'), ('v66', 'I. – Si nous ouvrons')):
        if t not in camadas_1883.ler(c):
            erros.append('%s: número de seção «I. – » ausente' % c)
    for e in erros:
        print('ERRO', e)
    a = r['agora']
    print('medida final do tomo 4: %d diferenças antes da V13, %d agora (%s); resolvidas %d | erros: %d' % (
        r['antes']['diferencas'], a['diferencas'], ', '.join('%s %d' % x for x in a['por_classe'].items()),
        r['resolvidas']['total'], len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'medir' and len(sys.argv) == 4:
        reg, erros = medir(sys.argv[2], sys.argv[3])
        for e in erros:
            print('ERRO', e)
        if reg:
            print('antes %d, agora %d, resolvidas %d | erros: %d' % (reg['antes']['diferencas'], reg['agora']['diferencas'],
                                                                     reg['resolvidas']['total'], len(erros)))
        sys.exit(0 if not erros else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    else:
        print(__doc__)
        sys.exit(2)
