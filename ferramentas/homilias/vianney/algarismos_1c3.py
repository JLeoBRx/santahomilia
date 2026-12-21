"""Tarefa 1C3-05: algarismos confundidos com letras nos tomos 1 a 3 e a V22 nos inéditos.

Levantamento (levantar; só o texto, no estado da 1C3-04, fora das linhas de metadados e das chamadas de nota):
  misto  palavra com algarismo e letra («I1», «1a», «1’on», «donne-t-i1», «9-1O», «1er», «22a»…), no corpo, nas
         notas e nos cabeçalhos dos 85 sermões;
  secao  parágrafo que começa por número arábico de seção seguido de « – » (os números de seção do texto são
         romanos: «I. – »);
  solto  algarismo solto antes de aspas de fecho («moi 1 ”»).
O levantamento acha também ordinais legítimos («1er», «2e», «22e», «3ème»…): ficam registrados sem mudança.

Decisões (revisao-1883/algarismos-1c3.tsv, uma linha por caso, com a leitura de 1883 e a evidência):
  letra_1883  tomos 1 a 4, texto de 1883: a imagem de 1883 mostra a letra no lugar do algarismo; muda só o
              algarismo pela letra impressa (a pontuação e o espaçamento do texto ficam, V11, V13);
  v22         inéditos v82, v84 e v85: «I1» → «Il», sem imagem de 1883, por decisão expressa (V22: erro mecânico de
              representação de caractere; só estes três casos);
  ordinal     número ordinal legítimo: sem mudança;
  sem_prova   nota de 1893 que 1883 não imprime, sem imagem que confirme a leitura: sem mudança; vai para o relatório
              final (a V22 só cobre os três casos dos inéditos);
  registrar   caso fora do escopo (algarismo no lugar de um sinal de pontuação), sem decisão que o cubra: sem
              mudança; vai para o relatório final.
Só mudam algarismos, trocados por letras: as notas (fora a nota 6 de v82, da V22), as chamadas, os parágrafos e a
pontuação ficam como estão.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-04.

    python3 ferramentas/homilias/vianney/algarismos_1c3.py levantar [saida.json]  # refaz o levantamento (só o texto)
    python3 ferramentas/homilias/vianney/algarismos_1c3.py folhas PASTA           # recortes das imagens (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/algarismos_1c3.py simular                # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/algarismos_1c3.py aplicar                # grava sermões, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/algarismos_1c3.py conferir               # confere sermões, registro e camada
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict as O

sys.path.insert(0, os.path.dirname(__file__))
import camadas_1883  # noqa: E402
from notas_origem import separar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
NOME_REG = 'revisao-1883/algarismos-1c3.json'
REG = os.path.join(V, NOME_REG)
TSV = os.path.join(V, 'revisao-1883', 'algarismos-1c3.tsv')
CAMADA = '1C3-05'
ANTERIOR = '1C3-04'
DATA = '2026-12-17'
CAMPOS = ['id', 'sermao', 'tomo', 'grupo', 'onde', 'antes', 'texto', 'depois', 'novo', 'decisao', 'pagina_1883_pdf',
          'leitura_1883', 'evidencia']
GRUPOS = ('misto', 'secao', 'solto')
DECISOES_VALIDAS = ('letra_1883', 'v22', 'ordinal', 'sem_prova', 'registrar')
MUDAM = ('letra_1883', 'v22')
V22 = {'v82', 'v84', 'v85'}
LET = 'A-Za-zÀ-ÖØ-öø-ÿŒœÆæ'
MISTO = re.compile(r"[\w’']+")
SECAO = re.compile(r'(?m)^(\d+)\. – ')
SOLTO = re.compile(r'(?<![\w°.,\-–(])(\d+)(?= [”»])')

OBSERVACOES = [
    O([('assunto', 'notas de 1893 com letra no lugar de algarismo'),
       ('texto', 'v47 «9-1O», v49 «1l», v51 «3O septembre» (notas de 1893)'),
       ('tratamento', '1883 não imprime essas notas e não há imagem da edição de 1893; a transcrição de 1893 recebida (fonte '
                      'interna) já traz as mesmas formas. Sem imagem, o texto não muda («o OCR não é prova»); a V22 só '
                      'cobre os três «I1» dos inéditos. Vão para o relatório final como casos sem solução documental.')]),
    O([('assunto', 'v74 «moi 1 ”»'),
       ('texto', '«malheur à moi 1 ” Le pape» (tomo 4)'),
       ('tratamento', 'algarismo no lugar de um sinal: 1883 imprime «moi ! »» (p. 197 do PDF do tomo 4). Anotado para a V13 '
                      '(1C2-11, 1C2-15), não entrou no levantamento da V13 (que compara sinais de pontuação) nem foi '
                      'aplicado. Fora do escopo da 1C3-05 (algarismo no lugar de letra); sem decisão que o cubra, o texto '
                      'não muda; vai para o relatório final.')]),
    O([('assunto', 'ordinais'),
       ('texto', '«1er», «2e», «22e», «13e», «54e», «3ème», «2ème» e, nas notas de 1893, «Epist. 22a» (v15) e «Hom. 1a» '
                 '(v52)'),
       ('tratamento', 'números ordinais, não algarismos no lugar de letras: sem mudança. «22a» e «1a» são as abreviaturas '
                      'latinas de ordinal; o próprio corpus cita as mesmas obras com ordinal francês (v58: «Lettre 22e, à '
                      'Eustochie»; «Hom. 2e super Missus est»).')]),
    O([('assunto', '«palavras» do catálogo'),
       ('texto', '26 sermões: v43 e v64 por esta tarefa; 25 dos tomos 1 a 3 pela 1C3-04'),
       ('tratamento', 'o campo «palavras» (sequências de letras nos parágrafos) passa a seguir o texto de agora. Nesta tarefa, '
                      'v43 (+1: «l’on» conta duas, «1’on» contava uma) e v64 (+1: o «I» de «I. – Avant»); nas outras trocas '
                      'a contagem não muda. A aplicação da 1C3-04 não atualizou o campo: os 77 hífens tirados juntaram duas '
                      'sequências em uma em 25 sermões (−77 no total); corrigido agora, com a conferência passando a cobrir '
                      'os 85 sermões.')]),
]


def ler(c):
    with open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8') as f:
        return f.read()


def catalogo():
    with open(os.path.join(V, 'catalogo.json'), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def todos():
    return [s['codigo'] for s in catalogo()['sermoes']]


def decisoes():
    out = []
    with open(TSV, encoding='utf-8') as f:
        for linha in f:
            linha = linha.rstrip('\n')
            if not linha or linha.startswith('#'):
                continue
            x = linha.split('\t')
            if x == CAMPOS:
                continue
            assert len(x) == len(CAMPOS), linha[:80]
            d = O(zip(CAMPOS, x))
            d['tomo'] = int(d['tomo'])
            assert d['grupo'] in GRUPOS and d['decisao'] in DECISOES_VALIDAS, d['id']
            out.append(d)
    return out


def so_algarismo_por_letra(a, b):
    """mesmo tamanho; cada diferença é um algarismo trocado por uma letra; nenhuma diferença fora disso"""
    if len(a) != len(b) or a == b:
        return False
    return all(x == y or (x.isdigit() and re.fullmatch('[%s]' % LET, y)) for x, y in zip(a, b))


def valida(d):
    t, n = d['texto'], d['novo']
    if d['decisao'] == 'letra_1883':
        return so_algarismo_por_letra(t, n) and bool(d['pagina_1883_pdf']) and d['sermao'] not in V22
    if d['decisao'] == 'v22':
        return d['sermao'] in V22 and t == 'I1' and n == 'Il' and not d['pagina_1883_pdf']
    if d['decisao'] == 'ordinal':
        return n == t and re.fullmatch(r'\d+(?:er|e|ème|a)', t) is not None
    if d['decisao'] == 'sem_prova':
        return n == t and d['onde'] == 'nota 1893' and not d['pagina_1883_pdf']
    return n == t and d['grupo'] == 'solto'


def lugar(t, d):
    """posição do «texto» da decisão, achado uma vez só com o contexto; None se não"""
    tr = d['antes'] + d['texto'] + d['depois']
    return t.index(tr) + len(d['antes']) if t.count(tr) == 1 else None


def por_sermao(decs):
    out = O()
    for d in decs:
        out.setdefault(d['sermao'], []).append(d)
    return out


def chamadas(t):
    return re.findall(r'\[\^[^\]]+\]', t)


def novo_texto(c, t, ds):
    """aplica as decisões de um sermão ao texto da 1C3-04; devolve (texto novo, trocas), uma troca por algarismo"""
    ops = []
    for d in ds:
        if d['decisao'] not in MUDAM:
            continue
        p = lugar(t, d)
        for i, (x, y) in enumerate(zip(d['texto'], d['novo'])):
            if x != y:
                ops.append((p + i, x, y, d['id']))
    ops.sort()
    out, trocas, pos = [], [], 0
    for p, antes, depois, did in ops:
        assert p >= pos, '%s: trocas sobrepostas' % c
        out.append(t[pos:p])
        out.append(depois)
        pos = p + len(antes)
        trocas.append(O([('codigo', c), ('decisao', did), ('posicao_antes', p), ('posicao_depois', p),
                         ('antes', antes), ('depois', depois)]))
    out.append(t[pos:])
    return ''.join(out), trocas


def notas_1893_trocadas(decs, textos):
    """[(sermão, texto da nota antes, texto da nota depois)] das trocas que caem em nota de 1893 (só a V22, em v82)"""
    out = []
    for d in decs:
        if d['decisao'] not in MUDAM or d['onde'] != 'nota 1893':
            continue
        tr = d['antes'] + d['texto'] + d['depois']
        _, notas = separar(textos[d['sermao']])
        achadas = [n['texto'] for n in notas if n['origem'] == '1893' and tr in n['texto']]
        assert len(achadas) == 1, d['id']
        out.append((d['sermao'], achadas[0], achadas[0].replace(tr, d['antes'] + d['novo'] + d['depois'], 1)))
    return out


def palavras(t):
    """o campo «palavras» do catálogo: sequências de letras nos parágrafos (como em medida_1883.py e montar_etapa1.py)"""
    return len(re.findall(r'[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+', ' '.join(re.findall(r'(?m)^@paragrafo \d+\n(.*)$', t))))


def notas_1893_trocadas_registradas():
    """[(sermão, texto antes, texto depois)] das notas de 1893 que esta camada muda, como estão no registro (vazio
    antes da aplicação); usado pelas conferências que guardam o texto das notas (inventário de 1893, origem das notas
    do tomo 4). A conferência desta tarefa confere o registro com o recálculo."""
    ids = [c[0] for c in camadas_1883.camadas()]
    if CAMADA not in ids:
        return []
    with open(REG, encoding='utf-8') as f:
        return [(x['sermao'], x['antes'], x['depois']) for x in json.load(f)['notas_1893_trocadas']]


def montar(textos, decs):
    itens, novos = [], O()
    for c, ds in por_sermao(decs).items():
        if not any(d['decisao'] in MUDAM for d in ds):
            continue
        a = textos[c]
        b, its = novo_texto(c, a, ds)
        assert len(a) == len(b), '%s: tamanho mudou' % c
        assert re.sub(r'[\d%s]' % LET, '', a) == re.sub(r'[\d%s]' % LET, '', b), '%s: pontuação ou espaços mudaram' % c
        assert chamadas(a) == chamadas(b), '%s: chamadas mudaram' % c
        assert re.findall(r'(?m)^@.*$', a) == re.findall(r'(?m)^@.*$', b), '%s: cabeçalhos mudaram' % c
        na, nb = separar(a)[1], separar(b)[1]
        mudadas = [(x['num'], x['origem']) for x, y in zip(na, nb) if x != y]
        em_nota = [d for d in ds if d['decisao'] in MUDAM and d['onde'].startswith('nota')]
        assert len(na) == len(nb) and len(mudadas) == len(em_nota), '%s: notas mudaram' % c
        assert all(o == '1893' and c in V22 for _, o in mudadas), '%s: nota mudada fora da V22' % c
        for i, x in enumerate(its, 1):
            x['id'] = '%s-a%03d' % (c, i)
            x.move_to_end('id', last=False)
        itens += its
        novos[c] = b
    return itens, novos


def checar(textos, decs):
    erros = []
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    for d in decs:
        if not valida(d):
            erros.append('%s: decisão «%s» incompatível com «%s» → «%s»' % (d['id'], d['decisao'], d['texto'], d['novo']))
        if d['sermao'] not in textos:
            erros.append('%s: sermão desconhecido' % d['id'])
            continue
        if lugar(textos[d['sermao']], d) is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
        ined = cat[d['sermao']]['inedito']
        if ined and d['decisao'] == 'letra_1883' or ined and d['pagina_1883_pdf']:
            erros.append('%s: inédito com leitura de 1883' % d['id'])
        if d['decisao'] in MUDAM and d['onde'].startswith('nota') and d['decisao'] != 'v22':
            erros.append('%s: troca em nota fora da V22' % d['id'])
    if [d['id'] for d in decs] != ['A%03d' % i for i in range(1, len(decs) + 1)]:
        erros.append('ids das decisões fora de ordem')
    if sorted(d['sermao'] for d in decs if d['decisao'] == 'v22') != sorted(V22):
        erros.append('V22: as decisões não são exatamente uma em cada um de v82, v84 e v85')
    return erros


def resumo(decs, itens, novos):
    k = Counter((d['grupo'], d['decisao']) for d in decs)
    return O([
        ('casos', len(decs)),
        ('vistos_na_imagem', sum(1 for d in decs if d['pagina_1883_pdf'])),
        ('por_grupo', O((g, sum(1 for d in decs if d['grupo'] == g)) for g in GRUPOS)),
        ('por_decisao', O((x, sum(1 for d in decs if d['decisao'] == x)) for x in DECISOES_VALIDAS)),
        ('trocas_por_tomo', O((str(t), sum(1 for d in decs if d['decisao'] == 'letra_1883' and d['tomo'] == t))
                              for t in (1, 2, 3, 4))),
        ('por_grupo_e_decisao', O(('%s/%s' % g, n) for g, n in sorted(k.items()))),
        ('sermoes_alterados', len(novos)),
        ('trocas', len(itens)),
    ])


def textos_anteriores():
    """o texto de cada sermão logo depois da 1C3-04 (antes desta camada)"""
    ids = [c[0] for c in camadas_1883.camadas()]
    return {c: (camadas_1883.depois_de(c, ANTERIOR) if CAMADA in ids else ler(c)) for c in todos()}


def _onde(t, pos):
    corpo, notas = separar(t)
    if pos >= len(corpo):
        # a nota que contém a posição: o cabeçalho «@nota N origem» mais próximo antes dela
        cab = t[:pos].rsplit('\n@nota', 1)[1].split('\n', 1)[0].split()
        return 'nota ' + (cab[-1] if cab[-1] in ('1883', '1893', 'projeto') else 'sem_origem')
    bloco = t[:pos].rsplit('\n\n', 1)[-1].split('\n', 1)[0]
    return bloco.split()[0].lstrip('@') if bloco.startswith('@') else 'texto'


def _contexto(t, pos, f):
    """o menor contexto (de 12 em diante, de 4 em 4 caracteres, sem passar da linha) que acha o caso uma vez só"""
    a0 = t.rfind('\n', 0, pos) + 1
    d1 = t.find('\n', pos + len(f))
    d1 = len(t) if d1 < 0 else d1
    for n in range(12, 80, 4):
        a, d = t[max(a0, pos - n):pos], t[pos + len(f):min(d1, pos + len(f) + n)]
        if t.count(a + f + d) == 1:
            return a, d
    raise SystemExit('contexto não único: %d «%s»' % (pos, f))


def levantar(saida=None, textos=None):
    """os casos de cada grupo, na ordem dos sermões e da posição no texto; só o texto, sem os PDFs"""
    textos = textos_anteriores() if textos is None else textos
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    cand = O((g, []) for g in GRUPOS)
    for c in todos():
        t = textos[c]
        sem = re.sub(r'\[\^[^\]]+\]', lambda m: ' ' * len(m.group(0)), t)  # as chamadas não entram
        meta = set()
        for m in re.finditer(r'(?m)^@.*$', sem):
            meta.update(range(m.start(), m.end()))
        achados = []
        for m in MISTO.finditer(sem):
            s = m.group(0)
            if m.start() not in meta and re.search(r'\d', s) and re.search('[%s]' % LET, s):
                achados.append(('misto', m.start(), s))
        for rx, g in ((SECAO, 'secao'), (SOLTO, 'solto')):
            for m in rx.finditer(sem):
                if m.start(1) not in meta:
                    achados.append((g, m.start(1), m.group(1) + ('.' if g == 'secao' else '')))
        for g, pos, s in sorted(achados, key=lambda x: x[1]):
            a, d = _contexto(t, pos, s)
            cand[g].append(O([('sermao', c), ('tomo', cat[c]['tomo']), ('inedito', cat[c]['inedito']),
                              ('onde', _onde(t, pos)), ('antes', a), ('texto', s), ('depois', d)]))
    lev = O([
        ('como', 'Busca no texto de cada sermão no estado da 1C3-04, fora das linhas de metadados e das chamadas de nota: '
                 '«misto», palavra (letras, algarismos e apóstrofo) com algarismo e letra; «secao», parágrafo que começa '
                 'por número arábico de seção seguido de « – »; «solto», algarismo solto antes de aspas de fecho. O '
                 'contexto («antes», «depois») é o menor que acha o caso uma vez só no texto.'),
        ('contagem', O((g, len(v)) for g, v in cand.items())),
        ('candidatos', cand),
    ])
    if saida:
        with open(saida, 'w', encoding='utf-8') as f:
            json.dump(lev, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print('levantamento: %s → %s' % (dict(lev['contagem']), saida))
    return lev


def comparar_levantamento(lev, decs):
    """cada candidato do levantamento tem a sua decisão (mesmo grupo, sermão, lugar e contexto), e vice-versa"""
    chave = lambda g, x: (g, x['sermao'], x['onde'], x['antes'], x['texto'], x['depois'])  # noqa: E731
    cand = Counter(chave(g, x) for g, v in lev['candidatos'].items() for x in v)
    dec = Counter(chave(d['grupo'], d) for d in decs)
    return (['candidato sem decisão: %s «%s»' % (k[1], k[4]) for k in cand - dec] +
            ['decisão sem candidato no levantamento: %s «%s»' % (k[1], k[4]) for k in dec - cand])


def registro(decs, itens, novos, head, lev):
    return O([
        ('_leia', [
            'Tarefa 1C3-05: algarismos confundidos com letras nos tomos 1 a 3 (e o número de seção de v64, remetido pela '
            '1C3-03) e a V22 nos inéditos. Gerado por ferramentas/homilias/vianney/algarismos_1c3.py aplicar, a partir de '
            'revisao-1883/algarismos-1c3.tsv.',
            'Cada caso do texto de 1883 a mudar foi visto na imagem de 1883 («leitura_1883»: «|» marca o fim da linha '
            'impressa) e decidido («decisoes», com a evidência). «antes», «texto» e «depois» localizam o caso, uma vez só, '
            'no texto da 1C3-04; «onde» diz em que parte do sermão ele está.',
            'Só mudam algarismos, trocados por letras: a pontuação, as chamadas, os parágrafos e as notas não mudam, fora a '
            'nota 6 de v82, um dos três casos da V22. Os casos sem prova e os fora do escopo ficam registrados sem mudança.',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-05», depois da «1C3-04»): «itens» tem '
            'cada troca com posicao_antes e posicao_depois; desfeitas da última para a primeira, volta o texto da 1C3-04.',
        ]),
        ('tarefa', '1C3-05'),
        ('fase', 'levantamento, conferência na imagem, decisão e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', 'Documento do responsável de 16/12/2026 («Vianney — Aprovação da V13, atualização documental e '
                        'execução da 1C3»), 1C3-05; «Iniciar 1C3-05». V22 decidida pelo responsável (correção de «I1» '
                        'para «Il» em v82, v84 e v85, com registro da forma anterior, da correção e da justificativa).'),
        ('metodo', O([
            ('levantamento', lev),
            ('lista_de_partida', 'O registro editorial (1C3, acréscimos) listava 12 casos no corpo dos tomos 1 a 3, 5 nas '
                                 'notas de 1893 (v15 e v52 talvez ordinais) e os 3 dos inéditos; a 1C3-03 remeteu v64 '
                                 '«1. – Avant». O levantamento próprio acha os mesmos 21 e mais 14 ordinais e v74 «moi 1 ”».'),
            ('conferencia', 'Cada caso do texto de 1883 a mudar visto na imagem de 1883: recorte das linhas em volta, com a '
                            'palavra marcada, e ampliação a 7× onde o OCR de 1883 lê «11» ou a forma é ambígua (v32, v40, '
                            'v42, v53). O OCR não decide nada. As notas de 1893 de v15, v47, v49, v51 e v52 foram procuradas '
                            'nas páginas do sermão em 1883: 1883 não as imprime.'),
        ])),
        ('criterios', O([
            ('letra_1883', 'a imagem de 1883 mostra a letra no lugar do algarismo; muda só o algarismo pela letra impressa '
                           '(V11: palavras seguem 1883; a pontuação e o espaçamento do texto de trabalho ficam, V11, V13), '
                           'como na correção dos oito do tomo 4 (1C2-15)'),
            ('v22', '«I1» → «Il» nos três inéditos, sem imagem de 1883: erro mecânico inequívoco de representação de '
                    'caractere, exceção expressa à conferência por imagem; só estes três casos'),
            ('ordinal', 'número ordinal legítimo: sem mudança'),
            ('sem_prova', 'nota de 1893 que 1883 não imprime, sem imagem: o texto não muda («aplicado só quando a imagem '
                          'confirma; o OCR não é prova»); vai para o relatório final'),
            ('registrar', 'caso fora do escopo e sem decisão que o cubra: o texto não muda (documento de 16/12/2026, seção '
                          '6); vai para o relatório final'),
        ])),
        ('resumo', resumo(decs, itens, novos)),
        ('notas_1893_trocadas', [O([('sermao', c), ('antes', a), ('depois', b)])
                                 for c, a, b in notas_1893_trocadas(decs, textos_anteriores())]),
        ('observacoes', OBSERVACOES),
        ('decisoes', decs),
        ('itens', itens),
    ])


def simular():
    decs = decisoes()
    textos = textos_anteriores()
    erros = checar(textos, decs)
    for e in erros:
        print('ERRO', e)
    if erros:
        raise SystemExit(1)
    itens, novos = montar(textos, decs)
    for c, b in novos.items():
        assert camadas_1883.refazer_itens(textos[c], itens, c) == b, c
        assert camadas_1883.desfazer_itens(b, itens, c) == textos[c], c
    r = resumo(decs, itens, novos)
    print('simulação: %d casos (%s); %d trocas em %d sermões; refazer e desfazer conferem' % (
        r['casos'], ', '.join('%s %d' % x for x in r['por_decisao'].items()), r['trocas'], r['sermoes_alterados']))
    return decs, itens, novos


def aplicar():
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'), object_pairs_hook=O)
    if any(c['id'] == CAMADA for c in ind['camadas']):
        print('ERRO a camada %s já existe' % CAMADA)
        return False
    if ind['camadas'][-1]['id'] != ANTERIOR:
        print('ERRO a última camada não é a %s' % ANTERIOR)
        return False
    decs, itens, novos = simular()
    lev = levantar()
    erros = comparar_levantamento(lev, decs)
    for e in erros:
        print('ERRO', e)
    if erros:
        return False
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    reg = registro(decs, itens, novos, head, lev)
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-05: algarismos no lugar de letras trocados pela letra que a imagem de 1883 '
                                        'mostra (tomos 1 a 3 e v64); V22 nos inéditos v82, v84 e v85')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        # os inéditos não têm «revisao_1883»: a V22 fica no registro desta tarefa
        if s['codigo'] in novos and not s['inedito'] and NOME_REG not in s['revisao_1883']['registros']:
            s['revisao_1883']['registros'].append(NOME_REG)
        # «palavras» segue o texto de agora (o «I» de v64 passa a contar; os hífens tirados na 1C3-04 também mudaram a
        # contagem, que a 1C3-04 não atualizou)
        s['palavras'] = palavras(ler(s['codigo']))
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('aplicado: %d sermões' % len(novos))
    return True


def conferir():
    erros = []
    decs = decisoes()
    r = json.load(open(REG, encoding='utf-8'), object_pairs_hook=O)
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'))
    ids = [c['id'] for c in ind['camadas']]
    if CAMADA not in ids or ids.index(CAMADA) != ids.index(ANTERIOR) + 1:
        print('ERRO camada %s ausente do índice ou fora do lugar (logo depois da %s)' % (CAMADA, ANTERIOR))
        return False
    if json.loads(json.dumps(decs)) != json.loads(json.dumps(r['decisoes'])):
        erros.append('decisões do registro diferentes das do TSV')
    antes = textos_anteriores()
    erros += ['%s: as camadas não se desfazem' % c for c, t in antes.items() if t is None]
    if not erros:
        erros += checar(antes, decs)
        lev = levantar(textos=antes)
        if json.loads(json.dumps(lev)) != json.loads(json.dumps(r['metodo']['levantamento'])):
            erros.append('levantamento do registro diferente do refeito')
        erros += comparar_levantamento(lev, decs)
    if erros:
        for e in erros:
            print('ERRO', e)
        return False
    itens, novos = montar(antes, decs)
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    if json.loads(json.dumps(itens)) != json.loads(json.dumps(r['itens'])):
        erros.append('trocas do registro diferentes das recalculadas')
    if json.loads(json.dumps(resumo(decs, itens, novos))) != json.loads(json.dumps(r['resumo'])):
        erros.append('resumo do registro diferente do recalculado')
    nt = [O([('sermao', c), ('antes', a), ('depois', b)]) for c, a, b in notas_1893_trocadas(decs, antes)]
    if json.loads(json.dumps(nt)) != json.loads(json.dumps(r['notas_1893_trocadas'])):
        erros.append('notas de 1893 trocadas: registro diferente do recalculado')
    por = por_sermao(decs)
    for c in todos():
        depois = camadas_1883.depois_de(c, CAMADA)
        if depois is None:
            erros.append('%s: as camadas não se desfazem' % c)
            continue
        regs = (cat[c].get('revisao_1883') or {}).get('registros', [])
        if c in novos:
            if novos[c] != depois:
                erros.append('%s: o texto da camada não é o das decisões aplicadas ao texto da %s' % (c, ANTERIOR))
            if cat[c]['inedito'] != (c in V22):
                erros.append('%s: inédito com troca fora da V22' % c)
            if not cat[c]['inedito'] and NOME_REG not in regs:
                erros.append('%s: registro ausente do catálogo' % c)
        elif depois != antes[c] or NOME_REG in regs:
            erros.append('%s: sermão sem decisão de mudança mudou nesta camada' % c)
        # cada decisão no texto da camada: a forma nova no lugar, uma vez; a antiga, nunca, quando muda
        for d in por.get(c, []):
            if lugar(depois, dict(d, texto=d['novo'])) is None:
                erros.append('%s: «%s» não está no texto, no lugar' % (d['id'], d['novo']))
            if d['decisao'] in MUDAM and (d['antes'] + d['texto'] + d['depois']) in depois:
                erros.append('%s: a forma antiga «%s» continua no texto' % (d['id'], d['texto']))
    # «palavras» do catálogo igual à contagem do texto de agora, nos 85 sermões
    for c in todos():
        if cat[c]['palavras'] != palavras(ler(c)):
            erros.append('%s: «palavras» do catálogo (%d) diferente do texto (%d)' % (c, cat[c]['palavras'], palavras(ler(c))))
    # nenhum algarismo no lugar de letra sobra nos sermões que 1883 imprime, fora os registrados sem mudança
    resto = levantar(textos={c: camadas_1883.depois_de(c, CAMADA) for c in todos()})
    fica = Counter((d['sermao'], d['texto']) for d in decs if d['decisao'] not in MUDAM)
    acha = Counter((x['sermao'], x['texto']) for v in resto['candidatos'].values() for x in v)
    if acha != fica:
        erros.append('depois da camada, o levantamento não acha só os casos registrados sem mudança')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('1C3-05: %d casos (%s); %d trocas em %d sermões | erros: %d' % (
        k['casos'], ', '.join('%s %d' % x for x in k['por_decisao'].items()), k['trocas'], k['sermoes_alterados'],
        len(erros)))
    return not erros


def folhas(pasta):
    """recortes das imagens de 1883, um por caso com página de 1883, com a palavra marcada"""
    import difflib
    import pymupdf
    from PIL import Image, ImageDraw
    import paragrafos_1c3 as P
    os.makedirs(pasta, exist_ok=True)
    Pg = P.Paginas()
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    Z = 3
    textos = textos_anteriores()
    al = {}

    def onde(c, pos):
        if c not in al:
            t = textos[c]
            A = []
            for m in re.finditer(r'\S+', re.sub(r'\[\^[^\]]+\]', lambda x: ' ' * len(x.group(0)), t)):
                n = P.nz(m.group(0))
                if n and not m.group(0).startswith('@'):
                    A.append(dict(n=n, ini=m.start(), fim=m.end()))
            p0, p1 = cat[c]['paginas_1883_pdf']
            B = P.palavras_1883(Pg, cat[c]['tomo'], p0, p1)
            sm = difflib.SequenceMatcher(None, [x['n'] for x in A], [x['n'] for x in B], autojunk=False)
            mp = {}
            for a, b, n in sm.get_matching_blocks():
                for i in range(n):
                    mp[a + i] = b + i
            al[c] = (A, B, mp)
        A, B, mp = al[c]
        i = next(j for j, x in enumerate(A) if x['fim'] > pos)
        j = next((mp[i + d] - d for d in (0, 1, -1, 2, -2, 3, -3, 4, -4) if i + d in mp), 0)
        return B[max(0, min(len(B) - 1, j))]

    def faixa(t, p, a, b, wb=None):
        L = Pg.linhas(t, p)
        W = Pg.doc(t)[p - 1].rect.width
        a, b = max(0, a), min(len(L) - 1, b)
        r = pymupdf.Rect(0, L[a]['y'] - 3, W, L[b]['y1'] + 3)
        pix = Pg.doc(t)[p - 1].get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=r)
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
        if wb:
            x0, y0, x1, y1 = wb
            ImageDraw.Draw(im).rectangle([(x0 - r.x0) * Z - 3, (y0 - r.y0) * Z - 2, (x1 - r.x0) * Z + 3,
                                          (y1 - r.y0) * Z + 2], outline=(230, 0, 0), width=3)
        return im

    try:
        from PIL import ImageFont
        fonte = ImageFont.truetype('DejaVuSans.ttf', 22)
    except OSError:
        fonte = None
    n = 0
    for d in decisoes():
        if not d['pagina_1883_pdf']:
            continue
        o = onde(d['sermao'], lugar(textos[d['sermao']], d))
        t, p, k = d['tomo'], o['p'], o['k']
        L = Pg.linhas(t, p)
        partes = [faixa(t, p, k - 1, k + 1, o['wb'])]
        if k >= len(L) - 2 and Pg.linhas(t, p + 1):
            partes.append(faixa(t, p + 1, 0, 0))
        out = Image.new('RGB', (max(i.width for i in partes), sum(i.height for i in partes) + 8 * len(partes) + 30), 'white')
        y = 30
        for i in partes:
            out.paste(i, (0, y))
            y += i.height + 8
        ImageDraw.Draw(out).text((6, 6), '%s %s p.%d  texto: %s' % (d['id'], d['sermao'], p, d['texto']), fill=(0, 0, 200),
                                 font=fonte)
        out.save(os.path.join(pasta, '%s.png' % d['id']))
        n += 1
    print('%d recortes em %s' % (n, pasta))
    return True


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar':
        levantar(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'folhas' and len(sys.argv) > 2:
        folhas(sys.argv[2])
    elif cmd == 'simular':
        simular()
    elif cmd == 'aplicar':
        sys.exit(0 if aplicar() else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    else:
        print(__doc__)
        sys.exit(2)
