#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tarefa 1C3-07: números e listas do relatório consolidado da Etapa 1 (revisao-1883/RELATORIO-ETAPA1.md). Atualizado na
1C3-08 (correção final de v70).

    python3 ferramentas/homilias/vianney/etapa1_consolidado.py gerar      # grava revisao-1883/etapa1-consolidado.json
    python3 ferramentas/homilias/vianney/etapa1_consolidado.py conferir   # recalcula e confere com o registro e o texto

Os números vêm dos arquivos (catálogo, sermões, registros das passadas e das tarefas); nada é copiado de relatório. As
listas de casos (preservados, sem solução documental, divergências não cobertas) vêm dos registros das tarefas e são
conferidas no texto de agora: cada forma registrada tem de estar no sermão, como ficou.
"""
import hashlib
import json
import os
import sys
from collections import Counter, OrderedDict as O

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from notas_origem import separar  # noqa: E402
import camadas_1883  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
RV = os.path.join(V, 'revisao-1883')
REG = os.path.join(RV, 'etapa1-consolidado.json')
DATA = '2026-12-17'
TOMOS = (1, 2, 3, 4)
# última camada de mudança nos sermões no fechamento da Etapa 1: o texto «logo depois dela» é o do fechamento, mesmo que
# camadas futuras sejam acrescentadas. Na 1C3-07 era a 1C3-06 (fica em «sermoes_na_1C3_07»); a 1C3-08 corrigiu v70
ULTIMA_CAMADA = '1C3-08'
# correções depois do encerramento (Etapa 2, como a 2-19 em v04): camadas depois da ULTIMA_CAMADA, com o seu próprio
# registro; o consolidado fica como no encerramento (textos logo depois da ULTIMA_CAMADA e palavras de antes delas)
CAMADA_NA_1C3_07 = '1C3-06'
ATUALIZACOES = [
    O([('data', '2026-12-19'), ('tarefa', '1C3-08'),
       ('o_que', 'v70 «M F.» passou das divergências não cobertas para «corrigidas_no_fechamento» (correção autorizada pelo '
                 'responsável ao aprovar a Etapa 1); tarefa e camada 1C3-08 incluídas; impressão digital do fechamento tomada '
                 'depois da 1C3-08 (a da 1C3-07, depois da 1C3-06, fica em «sermoes_na_1C3_07»). Os números do corpus, da revisão '
                 'das palavras, da V11, da V13 e da medida do tomo 4 não mudam.')]),
]

# observação do prefácio de 1925 (V24): só os fatos, sem conjectura
PREFACIO_1925 = O([
    ('frase', 'Cette première édition se composait de 80 sermons.'),
    ('fonte', 'prefácio da edição de 1925 (datado de Roma, 22 de abril de 1925), na transcrição do site livres-mystiques.com '
              '(registro editorial, «fontes», livres-mystiques; página do tomo 1, «Préface»), consultada em 17/12/2026'),
    ('sermoes_nos_volumes_de_1883', O([('1', 20), ('2', 22), ('3', 19), ('4', 16)])),
    ('entradas_nas_tabelas_de_1883', O([('1', 19), ('2', 22), ('3', 19), ('4', 16)])),
    ('tabelas_vistas_na_imagem', 'tomo 1 p. 433–434, tomo 2 p. 479–480, tomo 3 p. 419–420, tomo 4 p. 305–306 do PDF; contadas as '
                                 'entradas de sermão, fora «Préface» e «Notes»'),
    ('tomo_1', 'A tabela do tomo 1 tem uma só entrada «Pour le jour de Noël. — Sur le Mystère», com a p. 109, que é a do segundo '
               'sermão de Natal (v06, «(Deuxième Sermon)», p. 127 do PDF). O primeiro (v05, «POUR LE JOUR DE NOËL. Sur le '
               'Mystère.», p. 88 impressa, 106 do PDF) está no volume e não tem entrada na tabela.'),
    ('o_que_nao_se_afirma', 'Não se sabe a que contagem o prefácio de 1925 se refere; nenhuma explicação para a diferença entre 80 '
                            'e 77 foi achada nos documentos do projeto.'),
])

# divergências que nenhuma decisão cobre, achadas nas tarefas (texto não alterado): (sermão, forma no texto, 1883, origem)
NAO_COBERTAS = [
    ('v74', 'malheur à moi 1 ” Le pape', '«moi ! »» (p. 197 do PDF do tomo 4)',
     'algarismo no lugar de sinal de pontuação (1C2-11, 1C2-15, 1C3-05 A033); não entrou no levantamento da V13'),
    ('v02', 'plaisirs ; Il fait', '«plaisirs; / il fait» (p. 45 do PDF do tomo 1)', 'caixa depois de uma junção de parágrafos (1C3-03, P007)'),
    ('v06', 'le Sauveur : “ Voulez-vous', '«le Sauveur : voulez-vous» (p. 142 do PDF do tomo 1)', 'caixa depois de uma junção de parágrafos (1C3-03, P050)'),
    ('v74', 'déchirants ? Hélas !', '«déchirants? hélas!» (tomo 4)', 'caixa depois de uma junção de parágrafos (1C3-03, P252)'),
]
# divergências listadas como não cobertas na 1C3-07 e corrigidas depois, por decisão do responsável: (sermão, forma anterior,
# forma de agora, 1883, tarefa, registro, histórico)
CORRIGIDAS_NO_FECHAMENTO = [
    ('v70', 'Quelle bonté, M F., quelle', 'Quelle bonté, M. F., quelle', '«Quelle bonté, M. F., quelle» (p. 123 do PDF do tomo 4)',
     '1C3-08', 'revisao-1883/correcao-final-1c3.json',
     'anotada na 1C2-03 para a V13 e na medida da 1C2-13 (v70-001); fora do levantamento da V13, porque o OCR 1 não lê a linha '
     'da capitular; listada como não coberta no relatório da 1C3-07; corrigida na 1C3-08 por decisão do responsável, com a forma '
     'anterior preservada como variante de 1893 no registro da tarefa («variantes_1893»)'),
]
# registros das tarefas com as divergências não cobertas que são listas (conferidas no texto pela ferramenta da tarefa)
NAO_COBERTAS_LISTAS = [
    ('1C3-04', 'revisao-1883/hifens-1c3.json', 'hífen entre duas palavras (13 nos tomos 1 a 3 e v84 nos inéditos) e espaço junto ao hífen (v10, v22; v83 nos inéditos): 17 casos, decisão «registrar»'),
    ('1C3-03', 'revisao-1883/paragrafos-1c3.json', 'diferenças de palavras vistas na paragrafação, fora do escopo: v28 «En troisième lieu, dans ce monde» (1883 «3° Dans ce monde»), v29 «Oh ! que ce jour» (1883 «O que ce jour»)'),
]


def jl(nome):
    with open(os.path.join(RV, nome) if not nome.startswith('/') else nome, encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def ler(c):
    with open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8') as f:
        return f.read()


def catalogo():
    with open(os.path.join(V, 'catalogo.json'), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)['sermoes']


def depois_do_encerramento():
    """as camadas depois da ULTIMA_CAMADA (correções posteriores ao encerramento), na ordem"""
    cs = jl('camadas-posteriores.json')['camadas']
    ids = [c['id'] for c in cs]
    return cs[ids.index(ULTIMA_CAMADA) + 1:] if ULTIMA_CAMADA in ids else []


def corpus(cat):
    no, sem = Counter(), 0
    # «palavras» do catálogo de agora, menos o que as correções depois do encerramento mudaram (o seu registro guarda as de antes)
    pos = sum(x['depois'] - x['antes'] for c in depois_do_encerramento() for x in jl(os.path.join(V, c['registro'])).get('palavras', {}).values())
    for s in cat:
        _, notas = separar(camadas_1883.depois_de(s['codigo'], ULTIMA_CAMADA) if depois_do_encerramento() else ler(s['codigo']))
        for n in notas:
            no[n['origem']] += 1
            sem += n['num'] is None
    return O([('sermoes', len(cat)), ('de_1883', sum(1 for s in cat if not s['inedito'])),
              ('de_1883_por_tomo', O((str(t), sum(1 for s in cat if s['tomo'] == t and not s['inedito'])) for t in TOMOS)),
              ('ineditos', [s['codigo'] for s in cat if s['inedito']]),
              ('paragrafos', sum(s['paragrafos'] for s in cat)), ('palavras', sum(s['palavras'] for s in cat) - pos),
              ('notas', sum(no.values())), ('notas_sem_chamada', sem),
              ('notas_por_origem', O(sorted(no.items())))])


def revisao_das_palavras(cat):
    campos = ['diferencas_conferidas', 'trocadas', 'hifens_tirados', 'mantidas_ruido_do_ocr', 'agrupadas', 'remetidas', 'em_duvida']
    out = O()
    for t in TOMOS:
        c = Counter()
        for s in cat:
            if s['tomo'] == t and not s['inedito']:
                for k in campos:
                    c[k] += (s['revisao_1883'] or {}).get(k, 0)
        out[str(t)] = O((k, c[k]) for k in campos)
    out['total'] = O((k, sum(out[str(t)][k] for t in TOMOS)) for k in campos)
    return out


def parenteses():
    out = O()
    for t in TOMOS:
        a = Counter(i['acao'] for i in jl('parenteses-tomo%d.json' % t)['itens'])
        out[str(t)] = O([('itens_conferidos', sum(a.values())), ('repostos', a['A'] + a['T']), ('ja_presentes', a['P']),
                         ('sem_par_com_nota_do_projeto', a['U']), ('nao_eram_parenteses', a['N']), ('outros', a['F'] + a['X'] + a['D'])])
    out['total'] = O((k, sum(out[str(t)][k] for t in TOMOS)) for k in out['1'])
    p = jl('pontuacao-1883.json')
    out['pontuacao_opcao_1'] = [i['id'] for i in p['itens']]
    return out


def pontuacao():
    out = O()
    for t in TOMOS:
        lv = jl('pontuacao-tomo%d.json' % t)['resumo']
        ap = jl('pontuacao-aplicacao-tomo%d.json' % t)
        r = ap['resumo']
        out[str(t)] = O([('itens', lv['itens']), ('vistos_na_imagem', lv['vistos_na_imagem']), ('decisoes_da_conferencia', lv['por_decisao']),
                         ('aplicados', r['aplicados']), ('com_caixa_mudada', r['com_caixa_mudada']),
                         ('nao_aplicados', [x['id'] for x in ap['nao_aplicados']]), ('intactos', r['intactos']),
                         ('mantidos_v5', r['mantidos_v5']), ('decisoes_do_responsavel', r['decisoes_do_responsavel'])])
    out['total'] = O([('itens', sum(out[str(t)]['itens'] for t in TOMOS)), ('aplicados', sum(out[str(t)]['aplicados'] for t in TOMOS)),
                      ('nao_aplicados', sum(len(out[str(t)]['nao_aplicados']) for t in TOMOS)),
                      ('intactos_texto', sum(out[str(t)]['intactos']['texto'] for t in TOMOS)),
                      ('intactos_ilegivel', sum(out[str(t)]['intactos']['ilegivel'] for t in TOMOS)),
                      ('intactos_fora', sum(out[str(t)]['intactos']['fora'] for t in TOMOS)),
                      ('mantidos_v5', sum(out[str(t)]['mantidos_v5'] for t in TOMOS))])
    return out


def tarefas_1c3():
    inv = jl('inventario-notas-1893.json')['resumo']
    ch = jl('chamadas-tomos1a3.json')['resumo']
    pa = jl('paragrafos-1c3.json')['resumo']
    hi = jl('hifens-1c3.json')['resumo']
    al = jl('algarismos-1c3.json')['resumo']
    di = jl('divergencias-1c3.json')['resumo']
    cf = jl('correcao-final-1c3.json')['resumo']
    return O([
        ('1C3-01', O([('registro', 'revisao-1883/inventario-notas-1893.json'), ('notas_de_1893', inv['notas']), ('por_tipo', inv['por_tipo']),
                      ('mudancas_no_texto', 0)])),
        ('1C3-02', O([('registro', 'revisao-1883/chamadas-tomos1a3.json'), ('chamadas_postas', ch['aplicadas_aqui']),
                      ('preservadas_sem_chamada', ch['preservadas_sem_chamada'])])),
        ('1C3-03', O([('registro', 'revisao-1883/paragrafos-1c3.json'), ('vistos_na_imagem', pa['vistos_na_imagem']), ('por_decisao', pa['por_decisao']),
                      ('sermoes_alterados', pa['sermoes_alterados']), ('paragrafos_antes', pa['paragrafos_antes']), ('paragrafos_depois', pa['paragrafos_depois'])])),
        ('1C3-04', O([('registro', 'revisao-1883/hifens-1c3.json'), ('vistos_na_imagem', hi['vistos_na_imagem']), ('por_decisao', hi['por_decisao']),
                      ('sermoes_alterados', hi['sermoes_alterados']), ('trocas', hi['trocas'])])),
        ('1C3-05', O([('registro', 'revisao-1883/algarismos-1c3.json'), ('vistos_na_imagem', al['vistos_na_imagem']), ('por_decisao', al['por_decisao']),
                      ('sermoes_alterados', al['sermoes_alterados']), ('trocas', al['trocas'])])),
        ('1C3-06', O([('registro', 'revisao-1883/divergencias-1c3.json'), ('vistos_na_imagem', di['vistos_na_imagem']), ('por_decisao', di['por_decisao']),
                      ('sermoes_alterados', di['sermoes_alterados']), ('trocas', di['trocas'])])),
        ('1C3-08', O([('registro', 'revisao-1883/correcao-final-1c3.json'), ('vistos_na_imagem', cf['vistos_na_imagem']),
                      ('sermoes_alterados', cf['sermoes_alterados']), ('trocas', cf['trocas'])])),
    ])


def camadas():
    out = []
    pos = {c['id'] for c in depois_do_encerramento()}
    for c in jl('camadas-posteriores.json')['camadas']:
        if c['id'] in pos:
            continue
        its = jl(os.path.join(V, c['registro']))['itens']
        out.append(O([('id', c['id']), ('registro', c['registro']), ('trocas', len(its)), ('sermoes', len({x['codigo'] for x in its}))]))
    return out


def medida():
    m0, m1 = jl('medida-tomo4.json'), jl('medida-tomo4-final.json')
    return O([('registro', 'revisao-1883/medida-tomo4-final.json'), ('levantamento_1C2_02', m0['antes']['diferencas']),
              ('depois_da_1C2_1C2_13', m0['depois']['diferencas']), ('agora_1C3_07', m1['agora']['diferencas']),
              ('agora_por_classe', m1['agora']['por_classe']), ('resolvidas_depois_da_1C2', m1['resolvidas']['total'])])


def nao_cobertas():
    return [O([('sermao', c), ('texto', t), ('em_1883', e), ('origem', o)]) for c, t, e, o in NAO_COBERTAS]


def corrigidas():
    return [O([('sermao', c), ('forma_anterior', a), ('texto', t), ('em_1883', e), ('tarefa', k), ('registro', g), ('historico', h)])
            for c, a, t, e, k, g, h in CORRIGIDAS_NO_FECHAMENTO]


def fechamento(cat, camada=ULTIMA_CAMADA):
    out = O()
    for s in cat:
        t = camadas_1883.depois_de(s['codigo'], camada)
        out[s['codigo']] = hashlib.sha256(t.encode('utf-8')).hexdigest() if t is not None else None
    return O([('camada', camada), ('sha256', out)])


def montar():
    cat = catalogo()
    r = O()
    r['_leia'] = [
        'Tarefa 1C3-07: números e listas do relatório consolidado da Etapa 1 (revisao-1883/RELATORIO-ETAPA1.md). Gerado por '
        'ferramentas/homilias/vianney/etapa1_consolidado.py gerar, a partir do catálogo, dos sermões e dos registros das passadas e '
        'das tarefas; «conferir» recalcula e compara.',
        'Os números da revisão das palavras são os do catálogo (revisao_1883 de cada sermão), que incluem as verificações feitas '
        'depois dos relatórios de cada tomo (no tomo 1, a quarta verificação, decisoes-tomo1-d.tsv, e o item v11-c005 da V2).',
    ]
    r['tarefa'] = '1C3-07'
    r['data'] = DATA
    r['atualizacoes'] = ATUALIZACOES
    r['corpus'] = corpus(cat)
    r['revisao_das_palavras'] = revisao_das_palavras(cat)
    r['parenteses_V11'] = parenteses()
    r['pontuacao_V13'] = pontuacao()
    r['tarefas_1C3'] = tarefas_1c3()
    r['camadas_posteriores_a_V13'] = camadas()
    r['medida_tomo4'] = medida()
    r['prefacio_1925'] = PREFACIO_1925
    r['sermoes_na_1C3_07'] = fechamento(cat, CAMADA_NA_1C3_07)
    r['sermoes_no_fechamento'] = fechamento(cat)
    r['divergencias_nao_cobertas'] = O([('casos', nao_cobertas()), ('corrigidas_no_fechamento', corrigidas()),
                                        ('listas', [O([('tarefa', a), ('registro', b), ('descricao', c)]) for a, b, c in NAO_COBERTAS_LISTAS])])
    return r


def gerar():
    r = montar()
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('gravado: %s' % os.path.relpath(REG, RAIZ))
    return True


def conferir():
    erros = []
    r = jl('etapa1-consolidado.json')
    m = json.loads(json.dumps(montar()))
    for k in m:
        if m[k] != r.get(k):
            erros.append('«%s» diferente do recalculado' % k)
    for x in r['divergencias_nao_cobertas']['casos']:
        if x['texto'] not in ler(x['sermao']):
            erros.append('%s: «%s» não está no texto (divergência não coberta)' % (x['sermao'], x['texto']))
    for x in r['divergencias_nao_cobertas']['corrigidas_no_fechamento']:
        t = ler(x['sermao'])
        if x['texto'] not in t or x['forma_anterior'] in t:
            erros.append('%s: a correção «%s» → «%s» não está no texto' % (x['sermao'], x['forma_anterior'], x['texto']))
        if not any(v['forma_recebida'] == x['forma_anterior'] and v['forma_adotada'] == x['texto'] for v in jl(os.path.join(V, x['registro']))['variantes_1893']):
            erros.append('%s: forma anterior ausente das variantes de 1893 do registro %s' % (x['sermao'], x['registro']))
        if x['sermao'] in [y['sermao'] for y in r['divergencias_nao_cobertas']['casos'] if y['texto'] == x['forma_anterior']]:
            erros.append('%s: corrigida e ainda listada como não coberta' % x['sermao'])
    h = jl('hifens-1c3.json')
    if sum(1 for d in h['decisoes'] if d['decisao'] == 'registrar') != 17:
        erros.append('1C3-04: as 17 observações registradas não conferem')
    p = jl('paragrafos-1c3.json')
    if not any('3° Dans' in json.dumps(o, ensure_ascii=False) for o in p['observacoes']):
        erros.append('1C3-03: observação de v28 ausente do registro')
    for k in ('sermoes_na_1C3_07', 'sermoes_no_fechamento'):
        f = r[k]
        if len(f['sha256']) != r['corpus']['sermoes'] or None in f['sha256'].values():
            erros.append('%s: sermão sem impressão digital (alguma camada não se desfaz)' % k)
    muda = sorted(c for c in r['sermoes_no_fechamento']['sha256'] if r['sermoes_no_fechamento']['sha256'][c] != r['sermoes_na_1C3_07']['sha256'][c])
    if muda != sorted({x['sermao'] for x in r['divergencias_nao_cobertas']['corrigidas_no_fechamento']}):
        erros.append('sermões mudados depois da 1C3-07 diferentes das correções registradas: %s' % muda)
    if '1C3-07' in [x[0] for x in camadas_1883.camadas()]:
        erros.append('1C3-07: a tarefa não muda os sermões, mas há uma camada com o seu nome')
    c = r['corpus']
    if c['de_1883'] != sum(c['de_1883_por_tomo'].values()) or c['de_1883'] + len(c['ineditos']) != c['sermoes']:
        erros.append('corpus: contagens não fecham')
    if c['de_1883_por_tomo'] != r['prefacio_1925']['sermoes_nos_volumes_de_1883']:
        erros.append('prefácio de 1925: sermões por tomo diferentes do catálogo')
    for e in erros:
        print('ERRO', e)
    print('consolidado da Etapa 1: %d sermões (%d de 1883), %d notas (%s); V11 %d repostos; V13 %d aplicados; tomo 4 %d → %d → %d | erros: %d' % (
        c['sermoes'], c['de_1883'], c['notas'], ', '.join('%s %d' % x for x in c['notas_por_origem'].items()),
        r['parenteses_V11']['total']['repostos'], r['pontuacao_V13']['total']['aplicados'], r['medida_tomo4']['levantamento_1C2_02'],
        r['medida_tomo4']['depois_da_1C2_1C2_13'], r['medida_tomo4']['agora_1C3_07'], len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'gerar':
        sys.exit(0 if gerar() else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    else:
        print(__doc__)
        sys.exit(2)
