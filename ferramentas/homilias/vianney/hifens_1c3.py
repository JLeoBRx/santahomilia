"""Tarefa 1C3-04: hífens no meio da palavra (V16), tomos 1 a 3 e inéditos, e as duas correções de hífen da V24.

Levantamento (levantar):
  hifen          tomos 1 a 3: cada palavra com hífen do texto (no estado da 1C3-03) alinhada com a camada de texto (OCR)
                 das páginas do sermão no PDF de 1883; sai candidato o hífen que 1883 não imprime no meio da linha
                 (palavra inteira, ou partida só no fim da linha), fora os compostos e as inversões pronominais que 1883
                 imprime com hífen no meio de uma linha e quatro compostos que só aparecem partidos no fim da linha
                 («quatre-vingt-quatorze», «Fête-Dieu», «belle-fille», «belle-mère»); as palavras que o alinhamento não
                 acha (OCR) entram quando juntar duas partes vizinhas dá uma palavra do corpus;
  inedito        v14, v17, v80 a v85 (não estão em 1883): palavra com hífen em que juntar duas partes vizinhas dá uma
                 palavra do corpus, ou, em minúsculas, com uma parte que não é palavra do corpus;
  espacado       hífen com espaço de um lado só, entre letras («nous- même», «coupez -le»);
  entre_palavras tomos 1 a 3: palavra com hífen que 1883 imprime como duas palavras (busca automática, só informativa:
                 quase todas são compostos e inversões que 1883 escreve com espaço, diferença ortográfica fora do escopo,
                 V11).
O OCR não decide nada: cada candidato dos tomos 1 a 3 foi visto na imagem (recortes com a palavra marcada, «folhas»).

Decisões (revisao-1883/hifens-1c3.tsv, uma linha por caso, com a leitura de 1883 e a evidência):
  tirar_hifen        a imagem de 1883 mostra a palavra inteira numa linha, ou partida só no fim da linha: sai o hífen
                     (V14, V16);
  indeterminada      a imagem não permite conclusão segura: o texto não muda (V14, V16);
  v24                as duas correções pontuais da V24 (v13 «lui : même» → «lui-même»; v38 «coupez -le» → «coupez-le»);
  registrar          caso fora do escopo (hífen entre duas palavras, espaço junto ao hífen) sem decisão que o cubra: o
                     texto não muda; vai para o relatório final;
  registrar_inedito  inédito, sem imagem de 1883: registrado sem mudança (V16, V1; em v80 «conse-quetur», V19).
Só mudam hífens e, nos dois casos da V24, o espaço e os dois-pontos junto ao hífen: as letras, as notas, as chamadas
e os parágrafos ficam como estão. As decisões da V21 (v21, v28, v42) são da 1C3-06 e não são tocadas aqui.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-03.

    python3 ferramentas/homilias/vianney/hifens_1c3.py levantar [saida.json]  # refaz o levantamento (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/hifens_1c3.py folhas PASTA           # recortes das imagens (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/hifens_1c3.py simular                # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/hifens_1c3.py aplicar                # grava sermões, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/hifens_1c3.py conferir               # confere sermões, registro e camada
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
NOME_REG = 'revisao-1883/hifens-1c3.json'
REG = os.path.join(V, NOME_REG)
TSV = os.path.join(V, 'revisao-1883', 'hifens-1c3.tsv')
CAMADA = '1C3-04'
ANTERIOR = '1C3-03'
DATA = '2026-12-17'
CAMPOS = ['id', 'sermao', 'tomo', 'grupo', 'antes', 'texto', 'depois', 'novo', 'decisao', 'pagina_1883_pdf',
          'leitura_1883', 'evidencia']
GRUPOS = ('hifen', 'v24', 'observacao', 'inedito')
DECISOES_VALIDAS = ('tirar_hifen', 'indeterminada', 'v24', 'registrar', 'registrar_inedito')
MUDAM = ('tirar_hifen', 'v24')
V24 = {('v13', 'lui : même'): 'lui-même', ('v38', 'coupez -le'): 'coupez-le'}
# V21: aplicadas na 1C3-06; aqui não mudam
V21_TRECHOS = {'v21': '(non seulement) comme Dieu', 'v28': '(non) seulement il ne m’en', 'v42': 'croyez (vous que) Joseph'}
LET = 'A-Za-zÀ-ÖØ-öø-ÿŒœÆæ'
TOKEN = re.compile(r'[%s]+(?:-[%s]+)+' % (LET, LET))
SUF = set('moi toi lui nous vous le la les en y il elle ils elles on ce t même mêmes là ci leur tu je'.split())
COMPOSTOS_NO_FIM_DA_LINHA = {'quatre-vingt-quatorze', 'fête-dieu', 'belle-fille', 'belle-mère'}

OBSERVACOES = [
    O([('assunto', 'hífens entre duas palavras e espaços junto ao hífen'),
       ('texto', 'H081 a H097 (15 nos tomos 1 a 3, vistos na imagem; 2 nos inéditos)'),
       ('tratamento', 'fora do escopo da 1C3-04 (hífen no meio da palavra) e da V24, que só cobre v13 e v38; sem decisão '
                      'que os cubra, o texto não muda; registrados para o relatório final com a leitura de 1883')]),
    O([('assunto', 'compostos e inversões que 1883 imprime com espaço'),
       ('texto', '«Notre-Seigneur», «au-devant», «au-dessus», «pensez-vous» e outros (levantamento «entre_palavras»)'),
       ('tratamento', 'diferença ortográfica (V11, opção 1: sem normalizar a ortografia nem restaurar ou tirar hífens '
                      'lexicais): fora do escopo, sem mudança')]),
    O([('assunto', 'v80 «Sain-Esprit»'),
       ('texto', '«Sain-Esprit» (inédito)'),
       ('tratamento', 'letra a menos, não hífen: fora do escopo da 1C3-04; sem mudança; registrado para o relatório '
                      'final')]),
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


def valida(d):
    """a decisão só pode tirar um hífen (tirar_hifen) ou fazer a troca da V24; as demais não mudam nada"""
    t, n = d['texto'], d['novo']
    if d['decisao'] == 'tirar_hifen':
        return d['grupo'] == 'hifen' and any(t[i] == '-' and t[:i] + t[i + 1:] == n for i in range(len(t)))
    if d['decisao'] == 'v24':
        return d['grupo'] == 'v24' and V24.get((d['sermao'], t)) == n
    if d['decisao'] == 'registrar_inedito':
        return d['grupo'] == 'inedito' and n == t
    if d['decisao'] == 'indeterminada':
        return d['grupo'] == 'hifen' and n == t
    return d['grupo'] == 'observacao' and n == t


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
    """aplica as decisões de um sermão ao texto da 1C3-03; devolve (texto novo, trocas)"""
    ops = []
    for d in ds:
        if d['decisao'] not in MUDAM:
            continue
        p = lugar(t, d)
        a, b = d['texto'], d['novo']
        i = 0
        while i < min(len(a), len(b)) and a[i] == b[i]:
            i += 1
        j = 0
        while j < min(len(a), len(b)) - i and a[len(a) - 1 - j] == b[len(b) - 1 - j]:
            j += 1
        ops.append((p + i, a[i:len(a) - j], b[i:len(b) - j], d['id']))
    ops.sort()
    out, trocas, pos, desl = [], [], 0, 0
    for p, antes, depois, did in ops:
        assert p >= pos, '%s: trocas sobrepostas' % c
        out.append(t[pos:p])
        out.append(depois)
        pos = p + len(antes)
        trocas.append(O([('codigo', c), ('decisao', did), ('posicao_antes', p), ('posicao_depois', p + desl),
                         ('antes', antes), ('depois', depois)]))
        desl += len(depois) - len(antes)
    out.append(t[pos:])
    return ''.join(out), trocas


def letras(t):
    return re.sub(r'[\W_]', '', t)


def montar(textos, decs):
    itens, novos = [], O()
    for c, ds in por_sermao(decs).items():
        if not any(d['decisao'] in MUDAM for d in ds):
            continue
        a = textos[c]
        b, its = novo_texto(c, a, ds)
        assert letras(a) == letras(b), '%s: letras mudaram' % c
        assert separar(a)[1] == separar(b)[1], '%s: notas mudaram' % c
        assert chamadas(a) == chamadas(b), '%s: chamadas mudaram' % c
        assert re.findall(r'(?m)^@.*$', a) == re.findall(r'(?m)^@.*$', b), '%s: cabeçalhos mudaram' % c
        k = Counter(d['decisao'] for d in ds)
        v24 = sum(1 for d in ds if d['decisao'] == 'v24' and d['texto'] == 'lui : même')
        assert b.count('-') == a.count('-') - k['tirar_hifen'] + v24, '%s: contagem de hífens' % c
        for i, x in enumerate(its, 1):
            x['id'] = '%s-h%03d' % (c, i)
            x.move_to_end('id', last=False)
        itens += its
        novos[c] = b
    return itens, novos


def checar(textos, decs):
    erros = []
    for d in decs:
        if not valida(d):
            erros.append('%s: decisão «%s» incompatível com «%s» → «%s»' % (d['id'], d['decisao'], d['texto'], d['novo']))
        if d['sermao'] not in textos:
            erros.append('%s: sermão desconhecido' % d['id'])
        elif lugar(textos[d['sermao']], d) is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
    if [d['id'] for d in decs] != ['H%03d' % i for i in range(1, len(decs) + 1)]:
        erros.append('ids das decisões fora de ordem')
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    for d in decs:
        ined = cat[d['sermao']]['inedito']
        if ined != (d['grupo'] == 'inedito' or (d['grupo'] == 'observacao' and not d['pagina_1883_pdf'])):
            erros.append('%s: grupo e sermão não combinam (inédito: %s)' % (d['id'], ined))
        if not ined and not d['pagina_1883_pdf']:
            erros.append('%s: sem página de 1883' % d['id'])
    return erros


def resumo(decs, itens, novos):
    k = Counter((d['grupo'], d['decisao']) for d in decs)
    return O([
        ('casos', len(decs)),
        ('vistos_na_imagem', sum(1 for d in decs if d['pagina_1883_pdf'])),
        ('por_grupo', O((g, sum(1 for d in decs if d['grupo'] == g)) for g in GRUPOS)),
        ('por_decisao', O((x, sum(1 for d in decs if d['decisao'] == x)) for x in DECISOES_VALIDAS)),
        ('hifens_tirados_por_tomo', O((str(t), sum(1 for d in decs if d['decisao'] == 'tirar_hifen' and d['tomo'] == t))
                                      for t in (1, 2, 3))),
        ('por_grupo_e_decisao', O(('%s/%s' % g, n) for g, n in sorted(k.items()))),
        ('sermoes_alterados', len(novos)),
        ('trocas', len(itens)),
    ])


def textos_anteriores():
    """o texto de cada sermão logo depois da 1C3-03 (antes desta camada)"""
    ids = [c[0] for c in camadas_1883.camadas()]
    return {c: (camadas_1883.depois_de(c, ANTERIOR) if CAMADA in ids else ler(c)) for c in todos()}


def registro(decs, itens, novos, head, lev):
    return O([
        ('_leia', [
            'Tarefa 1C3-04: hífens no meio da palavra (V16) nos tomos 1 a 3 e nos inéditos, e as duas correções de hífen '
            'da V24. Gerado por ferramentas/homilias/vianney/hifens_1c3.py aplicar, a partir de '
            'revisao-1883/hifens-1c3.tsv.',
            'Cada caso dos tomos 1 a 3 foi visto na imagem de 1883 («leitura_1883»: «|» marca o fim da linha impressa) e '
            'decidido («decisoes», com a evidência). «antes», «texto» e «depois» localizam o caso, uma vez só, no texto da '
            '1C3-03.',
            'Só saem hífens (e, na V24, o espaço e os dois-pontos junto ao hífen): as letras, as notas, as chamadas e os '
            'parágrafos não mudam. Inéditos e casos fora do escopo ficam registrados sem mudança.',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-04», depois da «1C3-03»): «itens» tem '
            'cada troca com posicao_antes e posicao_depois; desfeitas da última para a primeira, volta o texto da 1C3-03.',
        ]),
        ('tarefa', '1C3-04'),
        ('fase', 'levantamento, conferência na imagem, decisão e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', 'Documento do responsável de 16/12/2026 («Vianney — Aprovação da V13, atualização documental e '
                        'execução da 1C3»), 1C3-04; «Iniciar 1C3-04».'),
        ('metodo', O([
            ('levantamento', lev),
            ('estimativa_da_v16', 'A V16 estimava 1 caso no tomo 1, 54 no tomo 2, 2 no tomo 3 e 17 nos inéditos, sem método '
                                  'guardado; o levantamento próprio achou 4, 72, 2 e 24 (os do tomo 1 incluem v12 '
                                  '«mal-embouché», indeterminado).'),
            ('observacoes_de_onde_vieram', 'As 17 observações (H081 a H097): 3 da busca «espacado» (v10, v22, v83; o '
                                           'quarto, v38, é da V24); 11 da busca «entre_palavras» que não são '
                                           'compostos nem inversões; v16 «la-sainte», v60 «croyez-peut-être» e v84 '
                                           '«seriez-damné» da leitura da lista de palavras com hífen (o OCR não as '
                                           'alinhou ou são inéditos). As outras 73 da busca «entre_palavras» são '
                                           'compostos e inversões que 1883 escreve com espaço: diferença ortográfica, '
                                           'fora do escopo (V11), sem mudança.'),
            ('conferencia', 'Cada caso dos tomos 1 a 3 (hifen, V24 e observações) visto na imagem de 1883: recorte das '
                            'linhas em volta, com a palavra marcada, e a linha seguinte quando a palavra fecha a linha ou '
                            'a página («folhas»). O OCR lê mal letras e itálico: decide a imagem.'),
        ])),
        ('criterios', O([
            ('tirar_hifen', 'a imagem mostra a palavra inteira numa linha, ou partida só no fim da linha (V14, V16): o '
                            'hífen do texto é de translineação'),
            ('indeterminada', 'a imagem não permite conclusão segura (o corte de 1883 cai no lugar do hífen de uma palavra '
                              'que pode ser composta): o texto não muda (V14, V16)'),
            ('v24', 'as duas correções pontuais da V24; não autorizam normalização geral dos hífens'),
            ('registrar', 'caso visto fora do escopo e sem decisão que o cubra: o texto não muda (documento de '
                          '16/12/2026, seção 6)'),
            ('registrar_inedito', 'inédito, sem imagem de 1883: sem mudança (V16, V1; V19 para a epígrafe de v80)'),
            ('regras', 'Sem normalizar a ortografia: compostos e hífens lexicais ficam (V11, opção 1); as decisões da V21 '
                       '(v21, v28, v42) ficam para a 1C3-06.'),
        ])),
        ('resumo', resumo(decs, itens, novos)),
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


def aplicar(lev_json):
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'), object_pairs_hook=O)
    if any(c['id'] == CAMADA for c in ind['camadas']):
        print('ERRO a camada %s já existe' % CAMADA)
        return False
    if ind['camadas'][-1]['id'] != ANTERIOR:
        print('ERRO a última camada não é a %s' % ANTERIOR)
        return False
    with open(lev_json, encoding='utf-8') as f:
        lev = json.load(f, object_pairs_hook=O)
    decs, itens, novos = simular()
    erros = comparar_levantamento(lev, decs)
    for e in erros:
        print('ERRO', e)
    if erros:
        return False
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(decs, itens, novos, head, lev), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-04: hífens no meio da palavra (V16) tirados onde a imagem de 1883 mostra a '
                                        'palavra inteira ou partida só no fim da linha (tomos 1 a 3); V24 (v13, v38)')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        if s['codigo'] in novos and NOME_REG not in s['revisao_1883']['registros']:
            s['revisao_1883']['registros'].append(NOME_REG)
        if s['codigo'] in novos:
            # «palavras» do catálogo (sequências de letras nos parágrafos): o hífen tirado junta duas em uma. Faltou na
            # aplicação de 2026-12-17; o catálogo foi corrigido na 1C3-05 (algarismos_1c3.py)
            s['palavras'] = len(re.findall(r'[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+', ' '.join(re.findall(r'(?m)^@paragrafo \d+\n(.*)$',
                                                                                         novos[s['codigo']]))))
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('aplicado: %d sermões' % len(novos))
    return True


def comparar_levantamento(lev, decs):
    """cada candidato do levantamento (hifen, inedito, espacado) tem a sua decisão, e vice-versa"""
    erros = []
    chave = lambda c, f, a: (c, f, a)  # noqa: E731
    cand = Counter()
    for g in ('hifen', 'inedito', 'espacado'):
        for x in lev['candidatos'][g]:
            cand[chave(x['sermao'], x['texto'], x['antes'][-8:])] += 1
    dec = Counter()
    for d in decs:
        if d['grupo'] in ('hifen', 'inedito') or ' ' in d['texto'] and '-' in d['texto'] and ':' not in d['texto']:
            dec[chave(d['sermao'], d['texto'], d['antes'][-8:])] += 1
    for k in cand - dec:
        erros.append('candidato sem decisão: %s «%s»' % (k[0], k[1]))
    for k in dec - cand:
        erros.append('decisão sem candidato no levantamento: %s «%s»' % (k[0], k[1]))
    return erros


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
        erros += comparar_levantamento(r['metodo']['levantamento'], decs)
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
    por = por_sermao(decs)
    ultima = ids[-1] == CAMADA
    for c in todos():
        agora = ler(c)
        depois = camadas_1883.depois_de(c, CAMADA)
        # o texto da camada: o de agora, se ela é a última; senão, o de agora com as camadas seguintes desfeitas
        if depois is None or (ultima and depois != agora):
            erros.append('%s: o texto de agora não é o da camada %s' % (c, CAMADA))
            continue
        if c in novos:
            if novos[c] != depois:
                erros.append('%s: o texto da camada não é o das decisões aplicadas ao texto da %s' % (c, ANTERIOR))
            if NOME_REG not in cat[c]['revisao_1883']['registros']:
                erros.append('%s: registro ausente do catálogo' % c)
            if cat[c]['inedito']:
                erros.append('%s: inédito com troca nesta camada' % c)
        elif depois != antes[c] or NOME_REG in (cat[c].get('revisao_1883') or {}).get('registros', []):
            erros.append('%s: sermão sem decisão de mudança mudou nesta camada' % c)
        # cada decisão no texto de agora: a forma nova no lugar, uma vez; as demais como estavam
        for d in por.get(c, []):
            novo = dict(d, texto=d['novo'])
            if lugar(depois, novo) is None:
                erros.append('%s: «%s» não está no texto, no lugar' % (d['id'], d['novo']))
            if d['decisao'] in MUDAM and (d['antes'] + d['texto'] + d['depois']) in depois:
                erros.append('%s: a forma antiga «%s» continua no texto' % (d['id'], d['texto']))
    for c, tr in V21_TRECHOS.items():
        if (camadas_1883.depois_de(c, CAMADA) or '').count(tr) != 1:
            erros.append('%s: trecho da V21 («%s») mudou: é da 1C3-06' % (c, tr))
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('1C3-04: %d casos (%s); %d trocas em %d sermões | erros: %d' % (
        k['casos'], ', '.join('%s %d' % x for x in k['por_decisao'].items()), k['trocas'], k['sermoes_alterados'],
        len(erros)))
    return not erros


# --- levantamento (precisa dos PDFs de 1883 e de pymupdf)

def _vocabulario():
    voc = Counter()
    for c in todos():
        for m in re.finditer(r'[%s]+(?:-[%s]+)*' % (LET, LET), ler(c)):
            if '-' not in m.group(0):
                voc[m.group(0).lower()] += 1
    return voc


def _linhas_do_corpo(t):
    """(posição, linha) das linhas do corpo fora das de metadados; as posições são as do texto inteiro"""
    corpo, _ = separar(t)
    assert t.startswith(corpo)
    out, pos = [], 0
    for linha in corpo.split('\n'):
        if not linha.startswith('@'):
            out.append((pos, linha))
        pos += len(linha) + 1
    return out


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


def _corte(w, linha):
    """índice logo depois do hífen de fim de linha numa palavra que o OCR juntou de duas linhas; 0 se não"""
    for i in range(1, len(w)):
        if w[i - 1] == '-' and linha.rstrip().endswith(w[:i]) and w[:i].strip('-'):
            return i
    return 0


def _hifens(s):
    """posições (em letras) depois das quais a forma tem hífen, e o número de letras"""
    s = re.sub(r'[^%s-]' % LET, '', s)
    out, n = set(), 0
    for ch in s:
        if ch == '-':
            out.add(n)
        else:
            n += 1
    return out, n


def levantar(saida=None):
    import difflib
    import paragrafos_1c3 as P
    cat = catalogo()['sermoes']
    voc = _vocabulario()
    Pg = P.Paginas()
    toks_lex, bruto = set(), []
    for s in cat:
        if s['inedito'] or s['tomo'] not in (1, 2, 3):
            continue
        c = s['codigo']
        t = ler(c)
        A = []
        for pos, linha in _linhas_do_corpo(t):
            for m in re.finditer(r'\S+', re.sub(r'\[\^[^\]]+\]', lambda x: ' ' * len(x.group(0)), linha)):
                n = P.nz(m.group(0))
                if n:
                    A.append(dict(n=n, ini=pos + m.start(), fim=pos + m.end()))
        p0, p1 = s['paginas_1883_pdf']
        B = P.palavras_1883(Pg, s['tomo'], p0, p1)
        sm = difflib.SequenceMatcher(None, [x['n'] for x in A], [x['n'] for x in B], autojunk=False)
        mp = {}
        for a, b, n in sm.get_matching_blocks():
            for i in range(n):
                mp[a + i] = b + i
        for pos, linha in _linhas_do_corpo(t):
            for m in TOKEN.finditer(linha):
                f, p = m.group(0), pos + m.start()
                i = next(j for j, x in enumerate(A) if x['ini'] <= p < x['fim'])
                k = O([('sermao', c), ('tomo', s['tomo']), ('texto', f), ('pos', p)])
                if i in mp:
                    o = B[mp[i]]
                    w = re.sub(r"^[%s]['’]" % LET, '', o['w'])
                    j = _corte(w, o['linha'])
                    hO, nO = _hifens(f)
                    hB, nB = _hifens(w[:j - 1] + w[j:] if j else w)
                    corte = len(re.sub(r'[^%s]' % LET, '', w[:j])) if j else None
                    k.update(pagina_1883_pdf=o['p'], ocr_1883=o['w'])
                    if not j:
                        toks_lex.add(re.sub(r'[^%s-]' % LET, '', w).lower())
                    if nO != nB:
                        k['classe'] = 'letras_diferentes'
                    elif not hO - hB:
                        k['classe'] = 'igual_1883'
                    else:
                        k['classe'] = 'fim_de_linha' if (hO - hB) == {corte} else 'ausente_1883'
                        k['hifens_a_mais'] = sorted(hO - hB)
                else:
                    k['classe'] = 'sem_alinhar'
                k['partes_1883'] = None
                if k['classe'] in ('letras_diferentes', 'sem_alinhar'):
                    partes = [P.nz(x) for x in f.split('-')]
                    b0 = next((mp[i + d] - d for d in (0, 1, -1, 2, -2, 3, -3, 4, -4) if i + d in mp), None)
                    if b0 is not None:
                        for q in range(max(0, b0 - 8), min(len(B), b0 + 9) - len(partes) + 1):
                            if all(B[q + r]['n'] == partes[r] for r in range(len(partes))):
                                k['partes_1883'] = ' '.join(B[q + r]['w'] for r in range(len(partes)))
                                k['pagina_1883_pdf'] = B[q]['p']
                                break
                bruto.append(k)
    cand = O([('hifen', []), ('inedito', []), ('espacado', []), ('entre_palavras', [])])

    def junta_palavra(f):
        p = f.lower().split('-')
        return any(voc.get(p[i] + p[i + 1]) for i in range(len(p) - 1))

    def lexical(f, h=None):
        """o hífen (h: posição em letras; None: a forma toda) é de composto ou de inversão"""
        p = f.lower().split('-')
        if f.lower() in toks_lex or f.lower() in COMPOSTOS_NO_FIM_DA_LINHA:
            return True
        if h is None:
            return p[-1] in SUF or p[1] in SUF
        n = 0
        for i, x in enumerate(p[:-1]):
            n += len(re.sub(r'[^%s]' % LET, '', x))
            if n == h:
                return p[i + 1] in SUF
        return False

    for k in bruto:
        f = k['texto']
        if k['classe'] in ('fim_de_linha', 'ausente_1883'):
            ok = any(not lexical(f, h) for h in k['hifens_a_mais'])
        elif k['classe'] in ('sem_alinhar', 'letras_diferentes'):
            ok = not lexical(f) and (junta_palavra(f) or any(not voc.get(x) for x in f.lower().split('-')))
        else:
            ok = False
        if ok:
            cand['hifen'].append(k)
        elif k.get('partes_1883'):
            cand['entre_palavras'].append(k)
    for s in cat:
        c, t = s['codigo'], ler(s['codigo'])
        if not s['inedito'] and s['tomo'] not in (1, 2, 3):
            continue
        if s['inedito']:
            corpo, notas = separar(t)
            for pos, linha in _linhas_do_corpo(t):
                for m in TOKEN.finditer(linha):
                    f = m.group(0)
                    p = f.lower().split('-')
                    if p[-1] in SUF or p[1] in SUF:
                        continue
                    if junta_palavra(f) or (f == f.lower() and any(not voc.get(x) for x in p)):
                        cand['inedito'].append(O([('sermao', c), ('tomo', s['tomo']), ('texto', f),
                                                  ('pos', pos + m.start())]))
        for m in re.finditer(r'[%s]+(?:-[%s]+)*(?:- | -)[%s]+(?:-[%s]+)*' % (LET, LET, LET, LET), t):
            cand['espacado'].append(O([('sermao', c), ('tomo', s['tomo']), ('texto', m.group(0)), ('pos', m.start())]))
    for g, xs in cand.items():
        for x in xs:
            t = ler(x['sermao'])
            x['antes'], x['depois'] = _contexto(t, x['pos'], x['texto'])
    out = O([
        ('criterio', 'tomos 1 a 3: hífen que 1883 não imprime no meio da linha (palavra inteira ou partida só no fim da '
                     'linha), fora compostos e inversões; inéditos: parte a parte com o vocabulário do corpus; espaço junto '
                     'ao hífen entre letras; entre_palavras: hífen que 1883 imprime como espaço entre duas palavras '
                     '(informativo)'),
        ('contagem', O((g, len(x)) for g, x in cand.items())),
        ('por_classe_nos_tomos_1_a_3', O(sorted(Counter(k['classe'] for k in bruto).items()))),
        ('candidatos', cand),
    ])
    if saida:
        with open(saida, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print('levantamento: %s; palavras com hífen nos tomos 1 a 3: %d (%s)' % (
        dict(out['contagem']), len(bruto), dict(out['por_classe_nos_tomos_1_a_3'])))
    return out


def folhas(pasta):
    """recortes das imagens de 1883, um por caso dos tomos 1 a 3, com a palavra marcada, em folhas de até 1800 px"""
    import difflib
    import pymupdf
    from PIL import Image, ImageDraw
    import paragrafos_1c3 as P
    os.makedirs(pasta, exist_ok=True)
    Pg = P.Paginas()
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    Z = 2.4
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
        i = next(j for j, x in enumerate(A) if x['ini'] <= pos < x['fim'])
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
    ims = []
    for d in decisoes():
        if cat[d['sermao']]['inedito']:
            continue
        o = onde(d['sermao'], lugar(textos[d['sermao']], d))
        t, p, k = d['tomo'], o['p'], o['k']
        L = Pg.linhas(t, p)
        partes = []
        if k == 0 and Pg.linhas(t, p - 1):
            n = len(Pg.linhas(t, p - 1))
            partes.append(faixa(t, p - 1, n - 1, n - 1))
        partes.append(faixa(t, p, k - 1, k + 1, o['wb']))
        if k >= len(L) - 2 and Pg.linhas(t, p + 1):
            partes.append(faixa(t, p + 1, 0, 0))
        out = Image.new('RGB', (max(i.width for i in partes), sum(i.height for i in partes) + 8 * len(partes) + 30), 'white')
        y = 30
        for i in partes:
            out.paste(i, (0, y))
            y += i.height + 8
        ImageDraw.Draw(out).text((6, 6), '%s %s p.%d  texto: %s' % (d['id'], d['sermao'], p, d['texto']), fill=(0, 0, 200),
                                       font=fonte)
        ims.append(out)
    grupos, atual, alt = [], [], 0
    for im in ims:
        if atual and alt + im.height > 1800:
            grupos.append(atual)
            atual, alt = [], 0
        atual.append(im)
        alt += im.height + 12
    if atual:
        grupos.append(atual)
    for n, g in enumerate(grupos, 1):
        out = Image.new('RGB', (max(i.width for i in g), sum(i.height for i in g) + 12 * len(g)), (200, 200, 200))
        y = 0
        for i in g:
            out.paste(i, (0, y))
            y += i.height + 12
        out.save(os.path.join(pasta, 'folha%02d.png' % n))
    print('%d recortes em %d folhas em %s' % (len(ims), len(grupos), pasta))
    return True


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar':
        levantar(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'folhas' and len(sys.argv) > 2:
        folhas(sys.argv[2])
    elif cmd == 'simular':
        simular()
    elif cmd == 'aplicar' and len(sys.argv) > 2:
        sys.exit(0 if aplicar(sys.argv[2]) else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    else:
        print(__doc__)
        sys.exit(2)
