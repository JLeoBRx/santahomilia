#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tarefa 1C2-13 (tomo 4): medida final das diferenças com a edição de 1883 e catálogo.

    python3 ferramentas/homilias/vianney/medida_1883.py medir LEVANTAMENTO_DEPOIS.json
    python3 ferramentas/homilias/vianney/medida_1883.py catalogo
    python3 ferramentas/homilias/vianney/medida_1883.py conferir

medir     compara o levantamento de antes da revisão (revisao-1883/levantamento-tomo4.json, 1C2-02,
          feito sobre o texto de b1b5139) com um levantamento do texto revisto, feito pela mesma
          ferramenta (levantamento_1883.py levantar 4 PASTA_OCR2 SAIDA LEVANTAMENTO_DEPOIS.json; o segundo
          OCR fica fora do repositório). Cada diferença que resta recebe a sua explicação: a decisão que a
          manteve (1C2-03, 1C2-05, 1C2-06), a conferência das epígrafes (1C2-06), a conferência na imagem
          feita na 1C2-13 (CONFERIDOS_1C2_13), a regra que a deixa para depois (pontuação, V13; ortografia
          e hífens de palavras compostas, V11 e escopo da 1C2-03) ou o ruído do OCR (V18). Distingue, como
          pede a V18, o que foi visto na imagem do que só foi descartado porque o segundo OCR lê como o
          texto. Grava revisao-1883/medida-tomo4.json. Uma diferença sem explicação é erro.
catalogo  atualiza no catálogo os 22 sermões do tomo 4: contagens (parágrafos, notas, palavras), notas por
          origem (1C2-12), cabeçalho (forma de 1883, 1C2-10), cabeçalho de 1893 (forma recebida, com a
          epígrafe), título, ocasião e o estado da revisão; troca a linha @conferencia dos 16 sermões de
          1883. Os inéditos (v80–v85) mantêm «@conferencia só com transcrição (decisão V1)».
conferir  confere o registro da medida e o catálogo com os arquivos (não refaz o levantamento).
"""
import difflib
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict as O

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from montar_etapa1 import titulo_de, ocasiao_de, sem_marcas  # noqa: E402
import camadas_1883  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
RV = os.path.join(V, 'revisao-1883')
REG = os.path.join(RV, 'medida-tomo4.json')
DE_1883 = ['v%d' % i for i in range(64, 80)]
INEDITOS = ['v%d' % i for i in range(80, 86)]
# a linha escrita na 1C2-13 (a auditoria da 1C2-14 refaz o commit dela com esta forma)
CONFERENCIA_1C2_13 = ('@conferencia revisto pela edição de 1883 (tarefas 1C2-03 a 1C2-12): palavras, hífens internos, '
               'números de seção, epígrafe, cabeçalho, notas e chamadas de 1883 conferidos na imagem da página '
               '(revisao-1883/registro-tomo4.json, registro-tomo4-b.json, registro-tomo4-c.json, registro-tomo4-d.json, '
               'registro-notas-tomo4.json, registro-chamadas-tomo4.json, cabecalhos-tomo4.json, origem-notas-tomo4.json); '
               'pontuação pendente (V13); diferenças que o segundo OCR lê como o texto não vistas na imagem (V18); '
               'medida final em revisao-1883/medida-tomo4.json')
# a linha de agora: com a correção dos algarismos no lugar de letras (1C2-15), pedida na ressalva da aprovação (1C2-16)
CONFERENCIA = ('@conferencia revisto pela edição de 1883 (tarefas 1C2-03 a 1C2-12; algarismos no lugar de letras corrigidos na 1C2-15): '
               'palavras, hífens internos, números de seção, epígrafe, cabeçalho, notas e chamadas de 1883 conferidos na imagem da página '
               '(revisao-1883/registro-tomo4.json, registro-tomo4-b.json, registro-tomo4-c.json, registro-tomo4-d.json, registro-tomo4-e.json, '
               'registro-notas-tomo4.json, registro-chamadas-tomo4.json, cabecalhos-tomo4.json, origem-notas-tomo4.json); '
               'pontuação pendente (V13); diferenças que o segundo OCR lê como o texto não vistas na imagem (V18); '
               'medida final em revisao-1883/medida-tomo4.json')

# diferenças novas (sem par no levantamento de antes) vistas na imagem nesta tarefa
CONFERIDOS_1C2_13 = {
    'v67-001': '1883 (p. 69 do PDF) abre o §1 com capitular ornada: «Si nous voyons»; o OCR 1 não lê a capitular. O fim da epígrafe é o conferido na 1C2-06. O texto está de acordo com 1883.',
    'v68-002': '1883 (p. 87 do PDF) abre com capitular ornada: «Voilà, M. F., en deux mots»; o OCR 1 lê «T O ! L A ,». O texto está de acordo com 1883.',
    'v70-001': '1883 (p. 123 do PDF) abre com capitular ornada: «Quelle bonté, M. F., quelle tendresse de la»; o OCR 1 não leu a linha. As palavras estão de acordo com 1883; o texto tem «M F.» onde 1883 imprime «M. F.» (pontuação: V13, já anotado na 1C2-03).',
    'v74-002': '1883 (p. 191 do PDF) abre com capitular ornada: «D’où sortent, M. F.»; o OCR 1 lê «’où». O texto está de acordo com 1883.',
    'v75-001': '1883 (p. 203 do PDF) abre com capitular ornada: «Dieu, M. F., peut-il nous montrer»; o OCR 1 lê letras soltas. O texto está de acordo com 1883.',
}

FORA_DA_1C2 = {
    'pontuacao': ('V13', 'pontuação: passada própria nos quatro tomos, depois da 1C2 (V13); fora do escopo da 1C2-03'),
    'ortografia': ('V11', 'ortografia (maiúsculas, acentos e ligaduras da mesma palavra): não restaurada automaticamente (V11, política de pontuação, opção 1); fora do escopo da 1C2-03'),
    'hifens': ('V11/V14', 'hífen de palavra composta ou palavra junta ou separada sem mudança de palavra: não restaurado automaticamente (V11, opção 1); fora do escopo da 1C2-03 e da 1C2-05 (V14)'),
}


# quinta classe da V18: o que o levantamento deixa fora da contagem (convenções e sinais iguais). A mudança de cada
# contador entre antes e depois foi localizada (registro do levantamento por sermão) e explicada aqui; conferir()
# exige que as mudanças sejam exatamente estas.
FORA_EXPLICADA = O([
    ('aspas (convenção “ ” do texto de trabalho)', (2, 'v66, v76 e v77: uma aspa a mais em cada, porque uma troca decidida '
     'perto dela (v66-b008 «chassé», 1C2-05; v76 «paroles», 1C2-05; v77 «l’infâme», hífen tirado na 1C2-04) permitiu alinhar '
     'o trecho com o OCR 1; as outras só mudaram de número de chamada. v73: uma a menos depois da correção v73-f001 (1C2-15, '
     '«“ 0 mon Dieu» → «“ O mon Dieu»): o OCR 1 lê o algarismo «0» onde 1883 imprime a letra O, e a aspa ao lado deixa de '
     'alinhar (localizado refazendo o levantamento sem essa correção: 592).')),
    ('chamadas no mesmo ponto em 1883 e no texto', (4, 'v64 +2 (v64-k01 e v64-k02, 1C2-11), v72 +1 e v77 +1 (notas de 1883 '
     'incluídas na 1C2-09).')),
    ('chamadas só no texto de trabalho (notas de 1893 ou do projeto)', (4, 'v69, v76 e v79 +1 e v75 +2 (chamadas postas no '
     'vestígio na 1C2-11; em v75 também a chamada própria da nota L nº 2, V20); v64 −1 (a chamada que passou a ser de 1883, v64-k01).')),
    ('números de seção e enumerações iguais', (2, 'v67 e v71: «!°» → «1°» (1C2-06); a enumeração passa a ser igual à de 1883.')),
    ('parenteses: sinais iguais no texto e no OCR 1', (11, 'v64, v65, v67, v68, v69, v70, v71, v75, v76 e v79 +1: o parêntese da '
     'referência da epígrafe, comparada desde que a 1C2-06 a pôs em bloco próprio (V15); v76 +1: «(divine), ô» depois da 1C2-07.')),
    ('parenteses: o OCR 1 não leu como no texto (V11)', (1, 'v77: na referência da epígrafe, «(Ps., XIII, 1.)», o OCR 1 lê «{» '
     'em vez de «(»; a epígrafe foi conferida na imagem na 1C2-06 (p. 243 do PDF: «(Ps., xiii, 1.)», com o parêntese).')),
])
# diferenças de antes que deixam de ser acusadas depois da correção dos algarismos (1C2-15, decisoes-tomo4-e.tsv): eram de
# pontuação, ligadas ao «0» que o OCR 1 também lê; na imagem de 1883 (recortes da 1C2-15) a pontuação é a do texto
RESOLVIDAS_1C2_15 = O([
    ('v64-s016', 'v64-f001'),  # «Sauveur ?... 0» × OCR 1 «Sauveur?.,. 0»; 1883 «Sauveur?... O» (PDF 16)
    ('v73-s022', 'v73-f002'),  # «Fils. 0» × OCR 1 «Fils, 0»; 1883 «Fils. O» (PDF 186)
])
# parênteses da V11 (revisao-1883/parenteses-tomo4.json) cujo trecho registrado já não aparece letra por letra no texto,
# porque uma decisão posterior mudou uma palavra do trecho; o parêntese continua (trecho de agora em «agora»)
V11_TRECHO_MUDADO = O([
    ('v70-p001', ('(S. Matth., XVIII, 10.)', 'epígrafe em bloco próprio, com as maiúsculas dos tomos 1 a 3 e sem o espaço antes de «)», como em 1883 (1C2-06, V15; revisao-1883/epigrafes-tomo4.json)')),
    ('v71-p001', ('(Lévit., xix, 2.)', 'referência de 1883 (1C2-07, V12)')),
    ('v76-p005', ('croix, et (vous) continuez à', '«croit» → «croix» (1C2-05)')),
    ('v76-p014', ('la parole (divine), ô qu’elle', '«oh !» → «ô» (1C2-07, v76-b016)')),
    ('v77-p007', ('un chrétien, (je ne veux pas dire un chrétien lâche, qu’un malheureux respect humain fera transgresser les lois de Dieu et de l’Église autant de fois que l’occasion se présentera, qui, crainte d’être méprisé et raillé, ou dans l’espérance d’avoir quelque service d’un voisin, se prêtera à tout ce qu’il voudra, malgré ses remords de conscience ; ce n’est pas un bon chrétien, mais seulement un fantôme de chrétien, que la colère de Dieu punira par les flammes) ; je veux', 'vírgula de 1883 em «d’un voisin, se prêtera» (1C2-07, v77-s018), dentro do parêntese longo')),
])


def fora_da_contagem(antes, depois):
    """quinta classe da V18: contadores do levantamento antes e depois, e as mudanças explicadas"""
    erros, mud = [], O()
    for k in sorted(set(antes) | set(depois)):
        a, d = antes.get(k, 0), depois.get(k, 0)
        if a != d:
            exp = FORA_EXPLICADA.get(k)
            if not exp or exp[0] != d - a:
                erros.append('fora da contagem: «%s» %d → %d sem explicação' % (k, a, d))
            mud[k] = O([('antes', a), ('depois', d), ('explicacao', exp[1] if exp else None)])
    for k in FORA_EXPLICADA:
        if k not in mud:
            erros.append('fora da contagem: explicação de «%s» sem mudança' % k)
    return O([('antes', O(sorted(antes.items()))), ('depois', O(sorted(depois.items()))), ('mudancas', mud)]), erros


def antes_da_v13(cod, t):
    """o texto sem as trocas da V13 (revisao-1883/pontuacao-aplicacao-tomo4.json), desfeitas pela posição registrada,
    depois de desfeitas as camadas posteriores à V13 (camadas_1883.py)"""
    f = os.path.join(RV, 'pontuacao-aplicacao-tomo4.json')
    if not os.path.exists(f):
        return t
    t = camadas_1883.depois_da_v13(cod, t)
    if t is None:
        return None
    with open(f, encoding='utf-8') as g:
        its = [x for x in json.load(g)['itens'] if x['codigo'] == cod]
    for x in sorted(its, key=lambda x: -x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['depois'])] != x['depois']:
            return None
        t = t[:p] + x['antes'] + t[p + len(x['depois']):]
    return t


def parenteses_v11():
    """os parênteses da V11 continuam no texto; o trecho que mudou por uma decisão posterior fica registrado.
    A medida é do texto revisto pela 1C2: a pontuação de fora dos parênteses que a V13 mudou depois (V11 a deixou
    para a V13) confere-se no texto sem as trocas da V13; a V13 confere-se em pontuacao_1883.py conferir."""
    reg = jl('parenteses-tomo4.json')
    erros, mudados = [], []
    for i in reg['itens']:
        if i['acao'] not in ('A', 'P') or not i['depois']:
            continue
        t = antes_da_v13(i['sermao'], open(os.path.join(V, 'frances', i['sermao'] + '.txt'), encoding='utf-8').read())
        if t is None:
            erros.append('%s: as trocas da V13 não se desfazem no sermão' % i['id'])
            continue
        if i['depois'] in t:
            continue
        m = V11_TRECHO_MUDADO.get(i['id'])
        if not m or m[0] not in t:
            erros.append('%s: parêntese da V11 sem o trecho registrado' % i['id'])
            continue
        mudados.append(O([('id', i['id']), ('trecho_da_V11', i['depois']), ('agora', m[0]), ('decisao', m[1])]))
    if sorted(x['id'] for x in mudados) != sorted(V11_TRECHO_MUDADO):
        erros.append('parênteses da V11: trechos mudados diferentes dos registrados')
    itens = [i for i in reg['itens'] if i['acao'] in ('A', 'P') and i['depois']]
    return O([('registrados', len(itens)), ('trecho_igual', len(itens) - len(mudados)), ('trecho_mudado_por_decisao_posterior', mudados)]), erros


def jl(nome):
    with open(os.path.join(RV, nome), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def decisoes():
    d = {}
    for arq, tarefa in (('decisoes-tomo4.tsv', '1C2-03'), ('decisoes-tomo4-b.tsv', '1C2-05'),
                        ('decisoes-tomo4-c.tsv', '1C2-06'), ('decisoes-tomo4-d.tsv', '1C2-07'),
                        ('decisoes-tomo4-e.tsv', '1C2-15')):
        for linha in open(os.path.join(RV, arq), encoding='utf-8'):
            if linha.startswith('#') or not linha.strip():
                continue
            c = linha.rstrip('\n').split('\t')
            d[c[0]] = O([('tarefa', tarefa), ('arquivo', 'revisao-1883/' + arq), ('acao', c[1]), ('motivo', c[-1])])
            if c[1] == 'R':
                d[c[0]]['destino'] = c[2]
    for e in jl('estrutura-tomo4.json')['itens']:
        if e['id'] not in d or d[e['id']]['acao'] == 'R':
            d[e['id']] = O([('tarefa', '1C2-06'), ('arquivo', 'revisao-1883/estrutura-tomo4.json'),
                            ('acao', e['decisao']['acao'].split()[0]), ('motivo', e['decisao']['descricao'] + ': ' + e.get('justificativa', ''))])
            m = re.match(r'remetido à (1C2-\d+)', e['decisao']['descricao'])
            if m:
                d[e['id']]['destino'] = m.group(1)
    return d


def contexto(i):
    return ' '.join(i.get('contexto') or [])


def parear(antes, depois):
    """-> {id depois: (id antes, como)}: a mesma diferença antes e depois da revisão"""
    usados, par = set(), {}
    sim = lambda a, b: difflib.SequenceMatcher(None, contexto(a), contexto(b)).ratio()
    for d in depois:
        c = [b for b in antes if b['id'] not in usados and b['sermao'] == d['sermao'] and b['categoria'] == d['categoria']
             and b['texto_de_trabalho'] == d['texto_de_trabalho'] and b['ocr1'] == d['ocr1']]
        if c:
            b = max(c, key=lambda b: sim(b, d))
            usados.add(b['id'])
            par[d['id']] = (b['id'], 'a mesma diferença')
    for d in depois:
        if d['id'] in par:
            continue
        c = [b for b in antes if b['id'] not in usados and b['sermao'] == d['sermao'] and b['categoria'] == d['categoria']
             and b['ocr1'] == d['ocr1'] and sim(b, d) > 0.6]
        if c:
            b = max(c, key=lambda b: sim(b, d))
            usados.add(b['id'])
            par[d['id']] = (b['id'], 'a mesma diferença, com o texto mudado ao lado (chamada renumerada, parágrafo renumerado ou troca decidida)')
    return par, usados


def norm_epigrafe(s, trocas):
    for a, b in trocas:
        s = s.replace(a, b)
    s = unicodedata.normalize('NFC', s).lower()
    return re.sub(r'\s+', ' ', s).strip()


def epigrafes_conferidas():
    """-> {sermão: (ok, nota)}: a epígrafe do arquivo é a decidida na 1C2-06 (v71 com a referência da 1C2-07) e
    difere da leitura de 1883 só em maiúsculas (V15) e na ortografia mantida (V11)"""
    E = {e['sermao']: e for e in jl('epigrafes-tomo4.json')['itens']}
    out = {}
    for c in DE_1883:
        t = open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8').read()
        m = re.search(r'(?ms)^@epigrafe\n(.*?)\n\n', t)
        e = E[c]
        atual = m.group(1).split('\n') if m else []
        esperado = list(e['decisao']['depois'])
        if c == 'v71':
            esperado[-1] = '(Lévit., xix, 2.)'
        trocas = [(x['em_1883'], x['texto']) for x in e.get('ortografia_mantida_V11', [])]
        ok = atual == esperado and norm_epigrafe(' '.join(atual), []) == norm_epigrafe(' '.join(e['evidencia_1883']['leitura']), trocas)
        out[c] = (ok, 'epígrafe conferida na imagem na 1C2-06 (revisao-1883/epigrafes-tomo4.json, p. %s do PDF): palavras e pontuação de 1883; '
                      'maiúsculas e numerais do padrão dos tomos 1 a 3 (V15; v71 com a referência de 1883, V12); ortografia mantida (V11)%s'
                  % (e['evidencia_1883']['pagina_1883_pdf'],
                     ': ' + ', '.join('«%s» (1883 «%s»)' % (x['texto'], x['em_1883']) for x in e.get('ortografia_mantida_V11', [])) if e.get('ortografia_mantida_V11') else ''))
    return out


def explicar(d, b, dec, epi):
    """-> (explicação, base, vista_na_imagem, onde foi vista)"""
    if d['categoria'] == 'rodape_no_corpo':
        return ('não é diferença do texto: rodapé de 1883 que o OCR 1 leu no corpo (os rodapés de 1883 foram conferidos na imagem na 1C2-09)',
                'levantamento (rodape_no_corpo); 1C2-09', True, '1C2-09')
    if d['id'] in CONFERIDOS_1C2_13 and not b:
        return (CONFERIDOS_1C2_13[d['id']], '1C2-13 (conferido na imagem)', True, '1C2-13')
    if d['bloco'] == '@epigrafe':
        ok, nota = epi[d['sermao']]
        return (nota if ok else None, '1C2-06 (V15, V12, V11)', True, '1C2-06')
    k = dec.get(b['id']) if b else None
    if k:
        if k['acao'] == 'M':
            return ('mantido na %s: %s' % (k['tarefa'], k['motivo']), '%s (%s)' % (k['tarefa'], k['arquivo']), True, k['tarefa'])
        if k['acao'] in ('R', 'pendência') and b['id'] == 'v64-007':
            return ('pendência V17, sem decisão: %s' % k['motivo'], 'V17 (%s)' % k['arquivo'], True, k['tarefa'])
        if k['acao'] == 'S' and b['id'] == 'v68-e001' and d['texto_de_trabalho'] == '1':
            return ('troca aplicada na 1C2-06 («!°» → «1°», como 1883 imprime na p. 80); a diferença que resta é do OCR (lê «t°» e «4°»)',
                    '1C2-06 (revisao-1883/estrutura-tomo4.json)', True, '1C2-06')
        return (None, 'decisão %s %s ainda presente' % (k['tarefa'], k['acao']), True, k['tarefa'])
    if d['triagem'] == 'ruido':
        return ('não vista na imagem: o segundo OCR lê como o texto de trabalho; a concordância dos OCR não é confirmação documental (V18)',
                'V18', False, None)
    if d['categoria'] in FORA_DA_1C2:
        base, txt = FORA_DA_1C2[d['categoria']]
        return ('não vista na imagem: ' + txt, base, False, None)
    return (None, 'sem regra', False, None)


def medir(arq_depois):
    antes = jl('levantamento-tomo4.json')['itens']
    with open(arq_depois, encoding='utf-8') as f:
        LD = json.load(f)
    depois = LD['itens']
    dec, epi = decisoes(), epigrafes_conferidas()
    par, usados = parear(antes, depois)
    A = {b['id']: b for b in antes}
    itens, erros = [], []
    for d in depois:
        p = par.get(d['id'])
        b = A[p[0]] if p else None
        exp, base, vista, onde = explicar(d, b, dec, epi)
        if exp is None:
            erros.append('%s (%s, %s): sem explicação [%s]' % (d['id'], d['categoria'], d['triagem'], base))
        itens.append(O([('id', d['id']), ('sermao', d['sermao']), ('categoria', d['categoria']), ('subcategoria', d['subcategoria']),
                        ('triagem', d['triagem']), ('bloco', d['bloco']), ('texto_de_trabalho', d['texto_de_trabalho']),
                        ('ocr1', d['ocr1']), ('ocr2', d.get('ocr2')), ('pagina_1883_pdf', d.get('pagina_1883_pdf')),
                        ('item_antes', p[0] if p else None), ('como', p[1] if p else 'diferença nova (sem par no levantamento de antes)'),
                        ('explicacao', exp), ('base', base), ('vista_na_imagem', vista), ('vista_em', onde)]))
    # o que sumiu: cada diferença de antes sem par depois, com a decisão que a resolveu (ou o motivo)
    resolvidas = Counter()
    for b in antes:
        if b['id'] in usados:
            continue
        k = dec.get(b['id'])
        if k:
            resolvidas['%s %s%s' % (k['tarefa'], k['acao'], ' (remetida à %s e resolvida lá)' % k['destino'] if k.get('destino') else
                                    ' (mantida; o levantamento do texto revisto já não a acusa)' if k['acao'] == 'M' else '')] += 1
        elif b['id'] in RESOLVIDAS_1C2_15:
            resolvidas['1C2-15 S (algarismo corrigido; a pontuação junto do «0» lido pelo OCR 1 deixa de ser acusada)'] += 1
        elif b['categoria'] == 'chamadas':
            resolvidas['1C2-11 (chamada posta no ponto de 1883)'] += 1
        else:
            resolvidas['sem decisão: o levantamento do texto revisto já não a acusa (%s, %s)' % (b['categoria'], b['triagem'])] += 1
    for x in itens:
        if x['item_antes']:
            k = dec.get(x['item_antes'])
            if k and k['acao'] in ('A', 'T', 'S', 'H') and x['explicacao'] and not x['explicacao'].startswith('troca aplicada'):
                erros.append('%s: decisão %s %s e a diferença continua' % (x['id'], k['tarefa'], k['acao']))
    cat = lambda L: O(sorted(Counter(i['categoria'] for i in L).items()))
    tri = lambda L: O(sorted(Counter('%s/%s' % (i['categoria'], i['triagem']) for i in L).items()))
    por_sermao = O()
    for c in DE_1883:
        a = [b for b in antes if b['sermao'] == c]
        dd = [x for x in itens if x['sermao'] == c]
        por_sermao[c] = O([('antes', len(a)), ('depois', len(dd)), ('palavras_antes', sum(1 for b in a if b['categoria'] == 'palavras')),
                           ('palavras_depois', sum(1 for x in dd if x['categoria'] == 'palavras')),
                           ('vistas_na_imagem', sum(1 for x in dd if x['vista_na_imagem'])),
                           ('nao_vistas', sum(1 for x in dd if not x['vista_na_imagem']))])
    reg = O()
    reg['_leia'] = [
        'Tarefa 1C2-13: medida final das diferenças entre o texto do tomo 4 e a edição de 1883, antes e depois da revisão (1C2-03 a 1C2-12). Gerado por ferramentas/homilias/vianney/medida_1883.py medir.',
        'Antes: o levantamento da 1C2-02 (levantamento-tomo4.json), feito sobre o texto de b1b5139 (refeito com a ferramenta atual sobre esse texto: o mesmo resultado, item a item). Depois: o mesmo levantamento (levantamento_1883.py, os mesmos dois OCR) sobre o texto revisto.',
        'Cada diferença que resta tem «explicacao» e «base». «vista_na_imagem» separa o que foi conferido na imagem de 1883 (com a tarefa em «vista_em») do que não foi: a pontuação (V13), a ortografia e os hífens de palavras compostas (V11, fora do escopo da 1C2) e o que o segundo OCR lê como o texto (ruído, V18). A concordância dos OCR não é confirmação documental (V18).',
        'O levantamento só compara o corpo (epígrafe e parágrafos); as notas, as chamadas e os cabeçalhos foram conferidos nas suas tarefas (1C2-09 a 1C2-12). As categorias são as da 1C2-02.',
    ]
    reg['tomo'] = 4
    reg['tarefa'] = '1C2-13'
    reg['data'] = '2026-12-15'
    if dec and any(k['tarefa'] == '1C2-15' for k in dec.values()):
        reg['refeita'] = O([('data', '2026-12-15'), ('tarefa', '1C2-15 (correção complementar, autorizada pelo responsável: «Corrigir os 8 casos»)'),
                            ('motivo', 'Oito algarismos no lugar de letras corrigidos pela leitura de 1883 (revisao-1883/decisoes-tomo4-e.tsv, registro-tomo4-e.json); '
                                       'o levantamento foi refeito sobre o texto corrigido, com a mesma ferramenta e os mesmos OCR.'),
                            ('diferencas_antes_da_correcao', 982),
                            ('efeito', 'As oito correções não eram acusadas pelo levantamento; duas diferenças de pontuação junto do «0» deixam de ser '
                                       'acusadas (RESOLVIDAS_1C2_15) e uma aspa deixa de alinhar em v73 (FORA_EXPLICADA).')])
    reg['antes'] = O([('base', 'revisao-1883/levantamento-tomo4.json (1C2-02; texto de b1b5139)'), ('diferencas', len(antes)), ('por_categoria', cat(antes)), ('por_triagem', tri(antes))])
    reg['depois'] = O([('base', 'levantamento do texto revisto (mesma ferramenta e mesmos OCR)'), ('diferencas', len(itens)), ('por_categoria', cat(itens)), ('por_triagem', tri(itens)),
                       ('vistas_na_imagem', sum(1 for x in itens if x['vista_na_imagem'])),
                       ('vistas_por_tarefa', O(sorted(Counter(x['vista_em'] for x in itens if x['vista_na_imagem']).items()))),
                       ('nao_vistas', sum(1 for x in itens if not x['vista_na_imagem'])),
                       ('nao_vistas_por_base', O(sorted(Counter(x['base'] for x in itens if not x['vista_na_imagem']).items()))),
                       ('pareadas_com_antes', sum(1 for x in itens if x['item_antes'])),
                       ('novas', sum(1 for x in itens if not x['item_antes'])),
                       ('sem_explicacao', len(erros))])
    reg['resolvidas'] = O([('total', sum(resolvidas.values())), ('por_decisao', O(sorted(resolvidas.items())))])
    fc, e1 = fora_da_contagem(jl('levantamento-tomo4.json')['fora_da_contagem'], LD['fora_da_contagem'])
    pv, e2 = parenteses_v11()
    erros += e1 + e2
    fc['_leia'] = ('Quinta classe da V18: o que o levantamento não conta como diferença (convenções do texto de trabalho, '
                   'sinais iguais, chamadas). Não são diferenças a conferir; cada mudança de contador entre antes e depois foi '
                   'localizada e tem explicação.')
    fc.move_to_end('_leia', last=False)
    reg['fora_da_contagem'] = fc
    pv['_leia'] = ('Os parênteses repostos ou achados na passada V11 continuam no texto. Os trechos que uma decisão posterior '
                   'mudou não aparecem mais letra por letra; cada um tem o trecho de agora e a decisão.')
    pv.move_to_end('_leia', last=False)
    reg['parenteses_V11'] = pv
    reg['por_sermao'] = por_sermao
    reg['itens'] = itens
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    return reg, erros


def cabecalho(t):
    return re.search(r'(?ms)^@cabecalho\n(.*?)\n\n', t).group(1).split('\n')


def catalogo():
    if os.path.exists(os.path.join(V, 'revisao-1883', 'camadas-posteriores.json')):
        raise SystemExit('há camadas posteriores à V13 (revisao-1883/camadas-posteriores.json): este comando reescreveria a linha '
                         '@conferencia e o catálogo sem elas; nada mudou')
    arq = os.path.join(V, 'catalogo.json')
    cat = json.load(open(arq, encoding='utf-8'), object_pairs_hook=O)
    regs = OrderedDict_regs()
    for s in cat['sermoes']:
        c = s['codigo']
        if c not in DE_1883 + INEDITOS:
            continue
        p = os.path.join(V, 'frances', c + '.txt')
        t = open(p, encoding='utf-8').read()
        if c in DE_1883:
            t = re.sub(r'(?m)^@conferencia .*$', CONFERENCIA, t, count=1)
            open(p, 'w', encoding='utf-8').write(t)
        cab = [sem_marcas(x) for x in cabecalho(t)]
        novo = O()
        for k, v in s.items():
            novo[k] = v
            if k == 'cabecalho' and c in DE_1883 and 'cabecalho_1893' not in s:
                novo['cabecalho_1893'] = v  # a forma recebida (1893), com a epígrafe
        novo['cabecalho'] = cab
        novo['titulo'] = titulo_de(cabecalho(t))
        novo['ocasiao'] = ocasiao_de(cabecalho(t))
        pars = re.findall(r'(?m)^@paragrafo \d+\n(.*)$', t)
        novo['paragrafos'] = len(pars)
        novo['notas'] = len(re.findall(r'(?m)^@nota \d+(?: (?:1883|1893|projeto))?$', t))
        novo['palavras'] = len(re.findall(r'[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+', ' '.join(pars)))
        orig = Counter(re.findall(r'(?m)^@nota(?: \d+|-sem-chamada) (1883|1893|projeto)$', t))
        novo['notas_por_origem'] = O((o, orig[o]) for o in ('1883', '1893', 'projeto') if orig[o])
        if c in DE_1883:
            cont = Counter(r['acao'] for _, rr in regs for r in rr if r['codigo'] == c)
            novo['revisao_1883'] = O([('estado', 'aplicada'), ('registros', [n for n, _ in regs]),
                                      ('diferencas_conferidas', sum(cont.values())),
                                      ('trocadas', cont['A'] + cont['T'] + cont['S']),
                                      ('hifens_tirados', cont['H']),
                                      ('mantidas_ruido_do_ocr', cont['M']), ('agrupadas', cont['X']),
                                      ('remetidas', cont['R']), ('em_duvida', cont['D']),
                                      ('outros_registros', ['revisao-1883/registro-notas-tomo4.json', 'revisao-1883/registro-chamadas-tomo4.json',
                                                            'revisao-1883/cabecalhos-tomo4.json', 'revisao-1883/epigrafes-tomo4.json',
                                                            'revisao-1883/origem-notas-tomo4.json']),
                                      ('medida_final', 'revisao-1883/medida-tomo4.json')])
        s.clear()
        s.update(novo)
    with open(arq, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')


def OrderedDict_regs():
    regs = []
    for nome in sorted(os.listdir(RV)):
        if re.fullmatch(r'registro-tomo4(?:-[a-z])?\.json', nome):
            with open(os.path.join(RV, nome), encoding='utf-8') as f:
                regs.append(('revisao-1883/' + nome, json.load(f)['itens']))
    return regs


def conferir():
    erros = []
    r = json.load(open(REG, encoding='utf-8'))
    for x in r['itens']:
        if not x['explicacao'] or not x['base']:
            erros.append('%s: sem explicação' % x['id'])
        if x['vista_na_imagem'] != bool(x['vista_em']):
            erros.append('%s: vista_na_imagem e vista_em não batem' % x['id'])
        if not x['vista_na_imagem'] and x['triagem'] != 'ruido' and x['categoria'] not in FORA_DA_1C2:
            erros.append('%s: não vista e fora das regras' % x['id'])
    if r['depois']['diferencas'] != len(r['itens']) or r['depois']['vistas_na_imagem'] + r['depois']['nao_vistas'] != len(r['itens']):
        erros.append('resumo: contagens diferentes dos itens')
    fc, e1 = fora_da_contagem(r['fora_da_contagem']['antes'], r['fora_da_contagem']['depois'])
    pv, e2 = parenteses_v11()
    erros += e1 + e2
    if fc['mudancas'] != r['fora_da_contagem']['mudancas'] or pv['trecho_mudado_por_decisao_posterior'] != r['parenteses_V11']['trecho_mudado_por_decisao_posterior']:
        erros.append('fora da contagem ou parênteses da V11: registro diferente do refeito')
    cat = {s['codigo']: s for s in json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']}
    for c in DE_1883 + INEDITOS:
        t = open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8').read()
        s = cat[c]
        pars = re.findall(r'(?m)^@paragrafo \d+\n(.*)$', t)
        if s['paragrafos'] != len(pars) or s['notas'] != len(re.findall(r'(?m)^@nota \d+(?: (?:1883|1893|projeto))?$', t)):
            erros.append('%s: contagens do catálogo' % c)
        if s['cabecalho'] != [sem_marcas(x) for x in cabecalho(t)]:
            erros.append('%s: cabeçalho do catálogo' % c)
        if s['titulo'] != titulo_de(s['cabecalho']) or s['ocasiao'] != ocasiao_de(s['cabecalho']):
            erros.append('%s: título ou ocasião do catálogo' % c)
        orig = Counter(re.findall(r'(?m)^@nota(?: \d+|-sem-chamada) (1883|1893|projeto)$', t))
        if s.get('notas_por_origem') != {o: orig[o] for o in ('1883', '1893', 'projeto') if orig[o]}:
            erros.append('%s: notas_por_origem' % c)
        # a linha da 1C2 confere-se no texto aplicado da V13 (sem as camadas posteriores; a documentação da V13 troca a
        # linha e confere-se em pontuacao_1883.py conferir)
        linha = re.search(r'(?m)^@conferencia .*$', (camadas_1883.depois_da_v13(c, t) if c in DE_1883 else t) or '').group(0)
        if c in DE_1883 and linha != CONFERENCIA:
            erros.append('%s: linha @conferencia' % c)
        if c in INEDITOS and linha != '@conferencia só com transcrição (decisão V1)':
            erros.append('%s: linha @conferencia do inédito' % c)
        if c in DE_1883 and (not s.get('cabecalho_1893') or not s.get('revisao_1883')):
            erros.append('%s: cabecalho_1893 ou revisao_1883 ausente' % c)
    for e in erros:
        print('ERRO', e)
    print('medida: %d diferenças depois (%d vistas na imagem, %d não vistas) | erros: %d' % (
        len(r['itens']), r['depois']['vistas_na_imagem'], r['depois']['nao_vistas'], len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'medir' and len(sys.argv) == 3:
        reg, erros = medir(sys.argv[2])
        for e in erros:
            print('ERRO', e)
        print('antes: %d; depois: %d (vistas na imagem %d, não vistas %d; novas %d) | sem explicação: %d' % (
            reg['antes']['diferencas'], reg['depois']['diferencas'], reg['depois']['vistas_na_imagem'],
            reg['depois']['nao_vistas'], reg['depois']['novas'], len(erros)))
        sys.exit(1 if erros else 0)
    if cmd == 'catalogo':
        catalogo()
        sys.exit(0 if conferir() else 1)
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    print(__doc__)
    sys.exit(2)
