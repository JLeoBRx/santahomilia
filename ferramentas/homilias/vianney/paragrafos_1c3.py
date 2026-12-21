"""Tarefa 1C3-03: paragrafação dos 77 sermões de 1883 conferida com os recuos e as divisões de 1883.

Levantamento (levantar): as palavras do texto (no estado da 1C3-02) alinhadas com as da camada de texto (OCR) das
páginas do sermão no PDF de 1883, com a posição de cada linha impressa. Sai um candidato em cada ponto onde as duas
divisões podem divergir:
  meio          o nosso parágrafo começa no meio de uma linha de 1883;
  inicio_linha  o nosso parágrafo começa no começo de uma linha de 1883 sem recuo;
  topo          idem, na primeira linha da página;
  recuo         linha de 1883 recuada (de 9 a 50 pt além da margem das linhas vizinhas; fora o 1º parágrafo da primeira
                página, por causa da letra capitular) no meio de um parágrafo nosso;
  curta         linha de 1883 depois de uma linha curta, no meio de um parágrafo nosso;
  nao_alinhado  começo de parágrafo nosso sem palavra correspondente em 1883.
O OCR lê mal o itálico, as capitulares e os algarismos romanos («0» por «O», «11» por «Il», «1.» por «I.»): o sinal
só aponta o lugar; cada candidato foi visto na imagem (recortes com a palavra marcada, folhas). As linhas recuadas de
1883 que o alinhamento não achou também foram vistas (complemento do levantamento).

Decisões (revisao-1883/paragrafos-1c3.tsv, uma linha por candidato, com a evidência):
  juntar        1883 continua o texto na mesma linha, ou a linha seguinte começa sem recuo depois de uma linha cheia:
                a quebra do texto de trabalho não é de parágrafo; os dois parágrafos viram um;
  separar       1883 abre parágrafo (linha recuada): o parágrafo do texto de trabalho divide-se nesse ponto;
  separar_num   idem, com o parágrafo novo começando na enumeração («2°») que 1883 põe no começo da linha recuada;
  mover_numero  a enumeração («I. –», «III. –», «IV. –») está grudada no fim do parágrafo anterior e 1883 a põe no
                começo da linha recuada do parágrafo seguinte: ela passa para lá (V24, v05);
  ok            a divisão do texto de trabalho é a de 1883 (o sinal veio do OCR ou da composição da página);
  manter_v24    ponto coberto por decisão do responsável (V24): fica como está.
Só mudam espaços e cabeçalhos de parágrafo: o conteúdo (tudo menos os espaços e os cabeçalhos «@paragrafo N») é o
mesmo antes e depois, e as notas não mudam. Os parágrafos são renumerados.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-02.

    python3 ferramentas/homilias/vianney/paragrafos_1c3.py levantar [saida.json]  # refaz os candidatos (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/paragrafos_1c3.py folhas PASTA           # recortes das imagens (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/paragrafos_1c3.py simular                # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/paragrafos_1c3.py aplicar                # grava sermões, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/paragrafos_1c3.py conferir               # confere sermões, registro e camada
"""
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter, OrderedDict as O
from statistics import median

sys.path.insert(0, os.path.dirname(__file__))
import camadas_1883  # noqa: E402
from notas_origem import separar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
PDF = os.path.join(RAIZ, 'Homilia dos Santos', 'Homilia de Santos', 'São João Maria Vianney (1786–1859)')
NOME_REG = 'revisao-1883/paragrafos-1c3.json'
REG = os.path.join(V, NOME_REG)
TSV = os.path.join(V, 'revisao-1883', 'paragrafos-1c3.tsv')
CAMADA = '1C3-03'
ANTERIOR = '1C3-02'
DATA = '2026-12-16'
CAMPOS = ['id', 'sermao', 'tomo', 'paragrafo', 'sinal', 'pagina_1883_pdf', 'linha_1883', 'decisao', 'fim', 'inicio',
          'evidencia']
MUDAM = ('juntar', 'separar', 'separar_num', 'mover_numero')
DECISOES_VALIDAS = MUDAM + ('ok', 'manter_v24')
NUMERO_GRUDADO = re.compile(r' ?[IVX]+\. –$')  # «… reconnaissance ! I. –», «… sensualité.III. –»

# Pontos que a 1C3-03 não resolve: registrados, sem mudança no texto, para o relatório final (1C3-07).
EXCECOES = [
    O([('id', 'P007'), ('sermao', 'v02'), ('tipo', 'caixa na junção'),
       ('texto', '«…jusqu’au milieu de ses plaisirs ; Il fait tout ce qu’il peut…» (parágrafos juntados)'),
       ('imagem_1883', 'p. 45 do PDF do tomo 1: «plaisirs;» fecha a linha, «il fait» abre a seguinte, sem recuo e em minúscula'),
       ('tratamento', 'junção aplicada (decisão de parágrafo); a maiúscula de «Il» fica como está: nenhuma decisão cobre a '
                      'caixa depois de uma junção (regra das divergências não cobertas: não alterar, registrar)')]),
    O([('id', 'P050'), ('sermao', 'v06'), ('tipo', 'caixa na junção'),
       ('texto', '«…qui n’avait pas voulu recevoir le Sauveur : “ Voulez-vous, lui dirent ses disciples…» (parágrafos '
                 'juntados)'),
       ('imagem_1883', 'p. 142 do PDF do tomo 1: «le Sauveur : voulez-vous» na mesma linha, em minúscula'),
       ('tratamento', 'junção aplicada; a maiúscula de «Voulez-vous» fica como está (não coberta; registrada)')]),
    O([('id', 'P252'), ('sermao', 'v74'), ('tipo', 'caixa na junção'),
       ('texto', '«…ces cris si tendres et si déchirants ? Hélas ! M.F., non ;…» (parágrafos juntados)'),
       ('imagem_1883', 'p. 191 do PDF do tomo 4: «si déchirants? hélas! M. F., non» na mesma linha, em minúscula'),
       ('tratamento', 'junção aplicada; a maiúscula de «Hélas» fica como está (não coberta; registrada)')]),
    O([('id', 'P006'), ('sermao', 'v02'), ('tipo', 'ponto da V24 (caixa da V13)'),
       ('texto', '«…ce n’est plus de même :» / «La brièveté de la vie…» (dois parágrafos)'),
       ('imagem_1883', 'p. 45 do PDF do tomo 1: «ce n’est plus de même; la» na mesma linha'),
       ('tratamento', 'fica como está, com a quebra de parágrafo: é o item de caixa v02-s020 da V13, que a V24 manda deixar '
                      'como está')]),
    O([('id', 'P071'), ('sermao', 'v10'), ('tipo', 'ponto da V24 (caixa da V13)'),
       ('texto', '«…ce chrétien menteur.» / «Voyons sa foi et son espérance.» (dois parágrafos)'),
       ('imagem_1883', 'p. 221 do PDF do tomo 1: «menteur; voyons» na mesma linha'),
       ('tratamento', 'fica como está, com a quebra de parágrafo: é o item de caixa v10-s085 da V13 (V24)')]),
    O([('id', 'P237 e P238'), ('sermao', 'v64'), ('tipo', 'ponto da V24 («(Note du Saint.)»)'),
       ('texto', '«…miracles. Saint Jean» / «(Note du Saint.)» / «Chrysostome l’appelle…» (três parágrafos)'),
       ('imagem_1883', 'p. 26 do PDF do tomo 4: «Saint Jean Chrysostome l’appelle» na mesma linha, sem a nota'),
       ('tratamento', 'fica exatamente como está (V24: não mover, excluir, reclassificar nem atribuir); vai ao relatório '
                      'final')]),
]
OBSERVACOES = [
    O([('sermao', 'v28'), ('id', 'P140'),
       ('texto', '«En troisième lieu, dans ce monde, si nous goûtons…»'),
       ('imagem_1883', 'p. 113 do PDF do tomo 2: «3° Dans ce monde, si» (na mesma linha de «de tout cela.»; a junção dos '
                       'parágrafos foi aplicada)'),
       ('tratamento', 'diferença de palavras, fora do escopo da 1C3-03; não alterada; registrada para o relatório final')]),
    O([('sermao', 'v29'), ('id', None),
       ('texto', '«Oh ! que ce jour est consolant pour nous, M.F. !»'),
       ('imagem_1883', 'p. 134 do PDF do tomo 2: «O que ce jour est consolant pour nous, M. F.!» (o OCR lê «0»)'),
       ('tratamento', 'diferença de palavra e pontuação vista durante a conferência dos parágrafos (a divisão confere); '
                      'fora do escopo da 1C3-03; não alterada; registrada para o relatório final')]),
    O([('sermao', 'v64'), ('id', None),
       ('texto', '«1. – Avant que la croix fût sanctifiée…» (começo do §2)'),
       ('imagem_1883', 'p. 10 do PDF do tomo 4: «I. Avant que la croix»'),
       ('tratamento', 'algarismo no lugar de letra: remetido à 1C3-05')]),
]


def ler(c):
    with open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8') as f:
        return f.read()


def catalogo():
    with open(os.path.join(V, 'catalogo.json'), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def de_1883():
    return [s['codigo'] for s in catalogo()['sermoes'] if not s['inedito']]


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
            d['tomo'], d['paragrafo'] = int(d['tomo']), int(d['paragrafo'])
            d['pagina_1883_pdf'] = int(d['pagina_1883_pdf']) if d['pagina_1883_pdf'] else None
            assert d['decisao'] in DECISOES_VALIDAS, d['id']
            out.append(d)
    return out


def lugar(t, d):
    """('fronteira', começo de «\\n\\n@paragrafo N\\n») ou ('ponto', posição do espaço); (None, None) se o trecho não
    estiver uma vez só"""
    fr = d['fim'] + '\n\n@paragrafo %d\n' % d['paragrafo'] + d['inicio']
    pt = d['fim'] + ' ' + d['inicio']
    a, b = t.count(fr), t.count(pt)
    if a == 1 and b == 0:
        return 'fronteira', t.index(fr) + len(d['fim'])
    if b == 1 and a == 0:
        return 'ponto', t.index(pt) + len(d['fim'])
    return None, None


def novo_texto(c, t, decs):
    """aplica as decisões de um sermão ao texto da 1C3-02; devolve (texto novo, trocas)"""
    ops = []  # [posição, antes, depois (texto, ou «H» para cabeçalho novo, ou «N» para número renumerado), decisão]
    apagados = set()
    for d in decs:
        if d['decisao'] not in MUDAM:
            continue
        forma, p = lugar(t, d)
        if d['decisao'] in ('juntar', 'mover_numero'):
            assert forma == 'fronteira', '%s: fronteira não achada' % d['id']
            cab = '\n\n@paragrafo %d\n' % d['paragrafo']
            if d['decisao'] == 'juntar':
                ops.append([p, cab, ' ', d['id']])
                apagados.add(p + 2)
            else:
                m = NUMERO_GRUDADO.search(d['fim'])
                assert m, '%s: enumeração não achada no fim do parágrafo' % d['id']
                ops.append([p - len(m.group(0)), m.group(0), '', d['id']])
                ops.append([p + len(cab), '', m.group(0).strip() + ' ', d['id']])
        else:
            assert forma == 'ponto' and t[p] == ' ', '%s: ponto não achado' % d['id']
            if d['decisao'] == 'separar_num':
                assert re.match(r'\d°', d['inicio']), d['id']
            ops.append([p, ' ', 'H', d['id']])
    for m in re.finditer(r'(?m)^@paragrafo (\d+)$', t):
        if m.start() not in apagados:
            ops.append([m.start(1), m.group(1), 'N', 'numeração'])
    ops.sort(key=lambda o: (o[0], o[1] != ''))
    for a, b in zip(ops, ops[1:]):
        assert a[0] + len(a[1]) <= b[0] and (a[0] < b[0] or a[1] == ''), '%s: trocas sobrepostas em %d' % (c, b[0])
    n = 0
    for o in ops:
        if o[2] == 'H':
            n += 1
            o[2] = '\n\n@paragrafo %d\n' % n
        elif o[2] == 'N':
            n += 1
            o[2] = str(n)
    out, trocas, pos, desl = [], [], 0, 0
    for p, antes, depois, dec in ops:
        out.append(t[pos:p])
        out.append(depois)
        pos = p + len(antes)
        if antes != depois:
            trocas.append(O([('codigo', c), ('decisao', dec), ('posicao_antes', p), ('posicao_depois', p + desl),
                             ('antes', antes), ('depois', depois)]))
        desl += len(depois) - len(antes)
    out.append(t[pos:])
    return ''.join(out), trocas


def conteudo(t):
    """o texto sem espaços e sem os cabeçalhos de parágrafo: o que a paragrafação não pode mudar"""
    return re.sub(r'\s+', '', re.sub(r'(?m)^@paragrafo \d+$', '', t))


def npar(t):
    return len(re.findall(r'(?m)^@paragrafo \d+$', t))


def por_sermao(decs):
    out = O()
    for d in decs:
        out.setdefault(d['sermao'], []).append(d)
    return out


def montar(textos, decs):
    itens, novos, pars = [], O(), O()
    for c, ds in por_sermao(decs).items():
        if not any(d['decisao'] in MUDAM for d in ds):
            continue
        a = textos[c]
        b, its = novo_texto(c, a, ds)
        assert conteudo(a) == conteudo(b), '%s: conteúdo mudou' % c
        assert separar(a)[1] == separar(b)[1], '%s: notas mudaram' % c
        k = Counter(d['decisao'] for d in ds)
        assert npar(b) == npar(a) - k['juntar'] + k['separar'] + k['separar_num'], c
        assert re.findall(r'(?m)^@paragrafo (\d+)$', b) == [str(i) for i in range(1, npar(b) + 1)], c
        for i, x in enumerate(its, 1):
            x['id'] = '%s-p%03d' % (c, i)
            x.move_to_end('id', last=False)
        itens += its
        novos[c] = b
        pars[c] = O([('antes', npar(a)), ('depois', npar(b))])
    return itens, novos, pars


def checar_lugares(textos, decs):
    """cada decisão acha o seu ponto, uma vez, no texto da 1C3-02, na forma que a decisão pede"""
    erros = []
    for d in decs:
        forma, _ = lugar(textos[d['sermao']], d)
        if forma is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
        elif d['decisao'] in ('juntar', 'mover_numero') and forma != 'fronteira':
            erros.append('%s: %s fora de uma fronteira de parágrafo' % (d['id'], d['decisao']))
        elif d['decisao'] in ('separar', 'separar_num') and forma != 'ponto':
            erros.append('%s: %s fora do meio de um parágrafo' % (d['id'], d['decisao']))
    return erros


def resumo(decs, itens, pars):
    k = Counter(d['decisao'] for d in decs)
    return O([
        ('candidatos', len(decs)),
        ('do_levantamento', sum(1 for d in decs if d['sinal'] != 'recuo_nao_alinhado')),
        ('do_complemento', sum(1 for d in decs if d['sinal'] == 'recuo_nao_alinhado')),
        ('vistos_na_imagem', len(decs)),
        ('por_decisao', O((x, k[x]) for x in DECISOES_VALIDAS)),
        ('por_sinal', O(sorted(Counter(d['sinal'] for d in decs).items()))),
        ('por_tomo', O((str(t), O(sorted(Counter(d['decisao'] for d in decs if d['tomo'] == t).items())))
                       for t in (1, 2, 3, 4))),
        ('sermoes_alterados', len(pars)),
        ('paragrafos_antes', sum(p['antes'] for p in pars.values())),
        ('paragrafos_depois', sum(p['depois'] for p in pars.values())),
        ('trocas', len(itens)),
        ('trocas_de_numeracao', sum(1 for x in itens if x['decisao'] == 'numeração')),
    ])


def registro(decs, itens, pars, head):
    return O([
        ('_leia', [
            'Tarefa 1C3-03: paragrafação dos 77 sermões de 1883 conferida com os recuos e as divisões de 1883. Gerado por '
            'ferramentas/homilias/vianney/paragrafos_1c3.py aplicar, a partir de revisao-1883/paragrafos-1c3.tsv.',
            'Cada candidato do levantamento (alinhamento do texto com a camada de texto do PDF de 1883, «metodo») foi visto '
            'na imagem e decidido («decisoes», com a evidência). «fim» e «inicio» são o texto dos dois lados do ponto no '
            'texto da 1C3-02; «paragrafo» é o número do parágrafo nesse texto.',
            'Só mudam espaços e cabeçalhos de parágrafo: o conteúdo é o mesmo e as notas não mudam; os parágrafos são '
            'renumerados. Pontos não resolvidos aqui estão em «excecoes» e «observacoes», sem mudança no texto.',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-03», depois da «1C3-02»): «itens» tem '
            'cada troca com posicao_antes e posicao_depois; desfeitas da última para a primeira, volta o texto da 1C3-02.',
        ]),
        ('tarefa', '1C3-03'),
        ('fase', 'levantamento, conferência na imagem, decisão e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', 'Documento do responsável de 16/12/2026 («Vianney — Aprovação da V13, atualização documental e '
                        'execução da 1C3»), 1C3-03; «Iniciar 1C3-03» (16/12/2026).'),
        ('metodo', O([
            ('levantamento', 'Palavras do texto da 1C3-02 alinhadas (difflib, palavras sem acento, caixa e pontuação) com '
                             'as da camada de texto (OCR) das páginas do sermão no PDF de 1883, com a posição de cada linha. '
                             'Margem de cada linha: o quartil inferior do começo das linhas vizinhas (6 para cada lado); '
                             'recuo: começo da linha menos a margem; linha curta: termina 25 pt antes do fim típico das '
                             'linhas da página.'),
            ('sinais', O([
                ('meio', 'o parágrafo do texto começa no meio de uma linha de 1883'),
                ('inicio_linha', 'o parágrafo do texto começa no começo de uma linha de 1883 sem recuo (até 9 pt)'),
                ('topo', 'idem, na primeira linha da página'),
                ('recuo', 'linha de 1883 recuada de 9 a 50 pt, no meio de um parágrafo do texto (fora o 1º parágrafo da '
                          'primeira página: capitular)'),
                ('curta', 'linha de 1883 depois de uma linha curta, no meio de um parágrafo do texto'),
                ('nao_alinhado', 'começo de parágrafo do texto sem palavra correspondente em 1883'),
                ('recuo_nao_alinhado', 'linha recuada de 1883 que o alinhamento não achou (complemento)'),
            ])),
            ('complemento', 'As linhas recuadas de 1883 cuja primeira palavra não se alinhou foram listadas à parte (fora '
                            'as que não têm palavra alinhada logo depois — títulos, epígrafes, cabeços, rodapés —, as notas '
                            'de rodapé, as capitulares do 1º parágrafo e as que caem num começo de parágrafo do texto): 4 '
                            'linhas, vistas na imagem. Uma abre parágrafo (P263); nas outras três a imagem não tem recuo, '
                            'o OCR partiu a linha.'),
            ('complemento_visto', [
                O([('sermao', 'v35'), ('pagina_1883_pdf', 270), ('tomo', 2), ('linha_1883', 'Oh! M. F., si nous avions une '
                                                                                         'fois bien compris'),
                   ('na_imagem', 'linha recuada depois da linha curta «haute tribune.»: abre parágrafo'),
                   ('decisao', 'P263 (separar)')]),
                O([('sermao', 'v28'), ('pagina_1883_pdf', 112), ('tomo', 2), ('linha_1883', '.....d’une ivresse si ravissante '
                                                                                         'qu’ils en oublient qu’ils'),
                   ('na_imagem', 'linha sem recuo, começada por pontos de supressão; o OCR separou os pontos'),
                   ('decisao', 'nenhuma mudança')]),
                O([('sermao', 'v42'), ('pagina_1883_pdf', 416), ('tomo', 2), ('linha_1883', 'il n’a pas trop bonne réputation. '
                                                                                         'Il conclut, en disant :'),
                   ('na_imagem', 'linha sem recuo, no meio do parágrafo; o OCR separou «il n’»'),
                   ('decisao', 'nenhuma mudança')]),
                O([('sermao', 'v65'), ('pagina_1883_pdf', 48), ('tomo', 4), ('linha_1883', 'mort de Jean. La fille impudique, '
                                                                                        'traversant un jour une'),
                   ('na_imagem', 'linha sem recuo, no meio do parágrafo; o OCR separou «mo»'),
                   ('decisao', 'nenhuma mudança')]),
            ]),
            ('conferencia', 'Cada candidato visto na imagem de 1883 (recorte das linhas em volta, com a palavra marcada; '
                            '«folhas»). O OCR lê mal o itálico, as capitulares e os algarismos romanos: o sinal só aponta o '
                            'lugar, a decisão é pela imagem.'),
        ])),
        ('criterios', O([
            ('juntar', '1883 continua o texto na mesma linha, ou a linha seguinte começa sem recuo depois de uma linha '
                       'cheia (também no alto da página, depois da última linha cheia da página anterior): a quebra do '
                       'texto de trabalho não é de parágrafo'),
            ('separar', '1883 abre parágrafo (linha recuada, em geral depois de linha curta): o parágrafo do texto divide-se'),
            ('separar_num', 'idem, começando o parágrafo novo na enumeração que 1883 põe no começo da linha recuada'),
            ('mover_numero', 'a enumeração grudada no fim do parágrafo anterior passa para o começo do parágrafo seguinte, '
                             'onde 1883 a imprime, na linha recuada depois de um espaço em branco (V24, v05)'),
            ('ok', 'a divisão do texto é a de 1883'),
            ('manter_v24', 'ponto coberto pela V24: fica como está'),
            ('regras', 'Não se converte toda quebra visual em parágrafo nem se junta por continuidade sintática: decide a '
                       'imagem (recuo, continuação na linha). O conteúdo verbal não muda; a caixa e a pontuação ficam como '
                       'estão (V11, opção 1; V13).'),
        ])),
        ('resumo', resumo(decs, itens, pars)),
        ('paragrafos', pars),
        ('excecoes', EXCECOES),
        ('observacoes', OBSERVACOES),
        ('decisoes', decs),
        ('itens', itens),
    ])


def textos_anteriores():
    """o texto de cada sermão de 1883 logo depois da 1C3-02 (antes desta camada)"""
    ids = [c[0] for c in camadas_1883.camadas()]
    out = {}
    for c in de_1883():
        out[c] = camadas_1883.depois_de(c, ANTERIOR) if CAMADA in ids else ler(c)
    return out


def simular():
    decs = decisoes()
    textos = textos_anteriores()
    erros = checar_lugares(textos, decs)
    for e in erros:
        print('ERRO', e)
    if erros:
        raise SystemExit(1)
    itens, novos, pars = montar(textos, decs)
    for c, b in novos.items():
        assert camadas_1883.refazer_itens(textos[c], itens, c) == b, c
        assert camadas_1883.desfazer_itens(b, itens, c) == textos[c], c
    for c, p in pars.items():
        print('%s: %d → %d parágrafos' % (c, p['antes'], p['depois']))
    r = resumo(decs, itens, pars)
    print('simulação: %s; %d trocas (%d de numeração) em %d sermões; %d → %d parágrafos; refazer e desfazer conferem' % (
        dict(r['por_decisao']), r['trocas'], r['trocas_de_numeracao'], r['sermoes_alterados'], r['paragrafos_antes'],
        r['paragrafos_depois']))
    return decs, itens, novos, pars


def aplicar():
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'), object_pairs_hook=O)
    if any(c['id'] == CAMADA for c in ind['camadas']):
        print('ERRO a camada %s já existe' % CAMADA)
        return False
    if ind['camadas'][-1]['id'] != ANTERIOR:
        print('ERRO a última camada não é a %s' % ANTERIOR)
        return False
    decs, itens, novos, pars = simular()
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(decs, itens, pars, head), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-03: paragrafação dos 77 sermões de 1883 conferida com os recuos e as divisões '
                                        'de 1883 (juntar, separar, enumerações no começo do parágrafo); renumeração dos '
                                        'parágrafos')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        if s['codigo'] in novos:
            s['paragrafos'] = npar(novos[s['codigo']])
            if NOME_REG not in s['revisao_1883']['registros']:
                s['revisao_1883']['registros'].append(NOME_REG)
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
        erros.append('camada %s ausente do índice ou fora do lugar (logo depois da %s)' % (CAMADA, ANTERIOR))
        for e in erros:
            print('ERRO', e)
        return False
    if json.loads(json.dumps(decs)) != json.loads(json.dumps(r['decisoes'])):
        erros.append('decisões do registro diferentes das do TSV')
    if [d['id'] for d in decs] != ['P%03d' % i for i in range(1, len(decs) + 1)]:
        erros.append('ids das decisões fora de ordem')
    antes = textos_anteriores()
    erros += ['%s: as camadas não se desfazem' % c for c, t in antes.items() if t is None]
    if not erros:
        erros += checar_lugares(antes, decs)
    if erros:
        for e in erros:
            print('ERRO', e)
        return False
    itens, novos, pars = montar(antes, decs)
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    if json.loads(json.dumps(itens)) != json.loads(json.dumps(r['itens'])):
        erros.append('trocas do registro diferentes das recalculadas')
    if json.loads(json.dumps(pars)) != json.loads(json.dumps(r['paragrafos'])):
        erros.append('contagem de parágrafos do registro diferente da recalculada')
    if json.loads(json.dumps(resumo(decs, itens, pars))) != json.loads(json.dumps(r['resumo'])):
        erros.append('resumo do registro diferente do recalculado')
    por = por_sermao(decs)
    for c in de_1883():
        depois = camadas_1883.depois_de(c, CAMADA)
        if depois is None:
            erros.append('%s: as camadas não se desfazem' % c)
            continue
        if c in novos:
            if novos[c] != depois:
                erros.append('%s: o texto da camada não é o das decisões aplicadas ao texto da %s' % (c, ANTERIOR))
            if cat[c]['paragrafos'] != npar(ler(c)):
                erros.append('%s: «paragrafos» do catálogo diferente do texto' % c)
            if NOME_REG not in cat[c]['revisao_1883']['registros']:
                erros.append('%s: registro ausente do catálogo' % c)
        elif depois != antes[c] or NOME_REG in cat[c]['revisao_1883']['registros']:
            erros.append('%s: sermão sem decisão de mudança mudou nesta camada' % c)
        # cada decisão no estado de depois: juntado = mesmo parágrafo; separado = parágrafo novo; ok e V24 = como antes
        for d in por.get(c, []):
            junto = (d['fim'] + ' ' + d['inicio']) in depois
            quebra = re.search(re.escape(d['fim']) + r'\n\n@paragrafo \d+\n' + re.escape(d['inicio']), depois)
            forma_antes, _ = lugar(antes[c], d)
            if d['decisao'] == 'juntar' and not (junto and not quebra):
                erros.append('%s: parágrafos não juntados' % d['id'])
            if d['decisao'] in ('separar', 'separar_num') and not (quebra and not junto):
                erros.append('%s: parágrafo não separado' % d['id'])
            if d['decisao'] == 'mover_numero':
                m = NUMERO_GRUDADO.search(d['fim'])
                fim = d['fim'][:m.start()]
                if not re.search(re.escape(fim) + r'\n\n@paragrafo \d+\n' + re.escape(m.group(0).strip() + ' ' + d['inicio']),
                                 depois):
                    erros.append('%s: enumeração não passou ao começo do parágrafo' % d['id'])
            if d['decisao'] in ('ok', 'manter_v24') and (bool(quebra) != (forma_antes == 'fronteira') or
                                                         bool(junto) != (forma_antes == 'ponto')):
                erros.append('%s: ponto «%s» mudou' % (d['id'], d['decisao']))
    for c in [s for s in cat if cat[s]['inedito']]:
        if any(x['codigo'] == c for x in r['itens']):
            erros.append('%s: inédito com troca nesta camada' % c)
    # V24, v05: o «I.» do fim do 2º parágrafo abre o 3º
    v05 = ler('v05')
    if not re.search(r'(?m)^@paragrafo 3\nI\. – Je dis donc', v05) or 'reconnaissance ! I. –' in v05:
        erros.append('v05: o «I. –» não está no começo do 3º parágrafo')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('1C3-03: %d candidatos (%s); %d sermões alterados, %d → %d parágrafos; %d trocas | erros: %d' % (
        k['candidatos'], ', '.join('%s %d' % x for x in k['por_decisao'].items()), k['sermoes_alterados'],
        k['paragrafos_antes'], k['paragrafos_depois'], k['trocas'], len(erros)))
    return not erros


# --- levantamento (precisa dos PDFs de 1883 e de pymupdf)

def nz(w):
    w = unicodedata.normalize('NFKD', w.lower())
    return ''.join(ch for ch in w if ch.isalpha()).replace('œ', 'oe').replace('æ', 'ae')


def documento(tomo):
    import pymupdf
    pdf = [n for n in os.listdir(PDF) if n.startswith('Sermons_du_venerable') and '(tome_%d)' % tomo in n][0]
    return pymupdf.open(os.path.join(PDF, pdf))


class Paginas:
    def __init__(self):
        self.docs, self.cache = {}, {}

    def doc(self, t):
        if t not in self.docs:
            self.docs[t] = documento(t)
        return self.docs[t]

    def linhas(self, t, p):
        """linhas do corpo da página (sem cabeço e sem rodapé de corpo menor), com margem, recuo e «curta»"""
        if (t, p) in self.cache:
            return self.cache[(t, p)]
        ws_ = self.doc(t)[p - 1].get_text('words')
        grupos = {}
        for w in ws_:
            grupos.setdefault((w[5], w[6]), []).append(w)
        out = []
        for ws in grupos.values():
            ws.sort(key=lambda w: w[0])
            out.append(dict(p=p, x0=min(w[0] for w in ws), x1=max(w[2] for w in ws), y=min(w[1] for w in ws),
                            y1=max(w[3] for w in ws), h=median([w[3] - w[1] for w in ws]), wt=ws, ws=[w[4] for w in ws]))
        out.sort(key=lambda x: (round(x['y']), x['x0']))
        corpo = []
        if out:
            hm = median([x['h'] for x in out])
            corpo = [x for x in out if x['y'] > 35 and x['h'] >= 0.85 * hm]
            for i, x in enumerate(corpo):
                viz = sorted(y['x0'] for y in corpo[max(0, i - 6):i + 7])
                x['margem'] = viz[len(viz) // 4] if viz else x['x0']
                x['recuo'] = x['x0'] - x['margem']
            xmax = sorted(x['x1'] for x in corpo)[int(len(corpo) * 0.75)] if corpo else 0
            for x in corpo:
                x['curta'] = x['x1'] < xmax - 25
        self.cache[(t, p)] = corpo
        return corpo


def palavras_1883(P, t, p0, p1):
    toks = []
    for p in range(p0, p1 + 1):
        L = P.linhas(t, p)
        for k, x in enumerate(L):
            primeiro = next((i for i, w in enumerate(x['ws']) if nz(w)), None)
            for i, w in enumerate(x['wt']):
                toks.append(dict(w=w[4], n=nz(w[4]), p=p, li=(p, k), k=k, ini=(i == primeiro), wb=list(w[:4]),
                                 recuo=x['recuo'], topo=(k == 0), prev_curta=(L[k - 1]['curta'] if k > 0 else None),
                                 linha=' '.join(x['ws'])))
    out, i = [], 0
    while i < len(toks):  # junta a palavra cortada no fim da linha
        a = toks[i]
        if a['w'].endswith('-') and i + 1 < len(toks) and toks[i + 1]['ini'] and toks[i + 1]['li'] != a['li']:
            b = dict(a)
            b['n'], b['w'] = a['n'] + toks[i + 1]['n'], a['w'] + toks[i + 1]['w']
            out.append(b)
            i += 2
            continue
        out.append(a)
        i += 1
    return [x for x in out if x['n']]


def palavras_texto(t):
    corpo, _ = separar(t)
    toks = []
    for bloco in corpo.split('\n\n'):
        m = re.match(r'@paragrafo (\d+)\n', bloco)
        if not m:
            continue
        txt = re.sub(r'\[\^[^\]]+\]', '', bloco[m.end():])
        pal = txt.split()
        for i, w in enumerate(pal):
            if nz(w):
                toks.append(dict(w=w, n=nz(w), par=int(m.group(1)), ini=not any(nz(x) for x in pal[:i])))
    return toks


def levantar(saida=None):
    P = Paginas()
    textos = textos_anteriores()
    C, complemento = [], []
    for s in catalogo()['sermoes']:
        if s['inedito']:
            continue
        c, t = s['codigo'], s['tomo']
        p0, p1 = s['paginas_1883_pdf']
        A, B = palavras_texto(textos[c]), palavras_1883(P, t, p0, p1)
        sm = difflib.SequenceMatcher(None, [x['n'] for x in A], [x['n'] for x in B], autojunk=False)
        mp = {}
        for a, b, n in sm.get_matching_blocks():
            for k in range(n):
                mp[a + k] = b + k
        inv = {v: k for k, v in mp.items()}
        novos, feitos = [], set()
        for i, x in enumerate(A):
            if not x['ini'] or x['par'] == 1:
                continue
            j = None
            for d in range(5):
                if i + d in mp and all(A[i + e]['par'] == x['par'] for e in range(d + 1)):
                    j = mp[i + d] - d
                    break
            if j is None or j < 0:
                novos.append(dict(c=c, t=t, tipo='nao_alinhado', par=x['par'], i=i))
                continue
            o = B[j]
            if o['ini'] and o['recuo'] > 9:
                continue
            tipo = 'topo' if o['ini'] and o['topo'] else ('inicio_linha' if o['ini'] else 'meio')
            feitos.add(o['li'])
            novos.append(dict(c=c, t=t, tipo=tipo, par=x['par'], i=i, j=j))
        vistos = set()
        for j, o in enumerate(B):
            if o['ini'] and 9 < o['recuo'] < 50 and not (o['p'] == p0 and A[inv.get(j, 0)]['par'] == 1) \
                    and o['li'] not in vistos and o['li'] not in feitos:
                vistos.add(o['li'])
                i = inv.get(j)
                if i is None or A[i]['ini']:
                    continue
                novos.append(dict(c=c, t=t, tipo='recuo', par=A[i]['par'], i=i, j=j))
        for j, o in enumerate(B):
            if o['ini'] and o['prev_curta'] and not o['recuo'] > 9 and not o['topo'] and o['li'] not in feitos:
                i = inv.get(j)
                if i is None or A[i]['ini']:
                    continue
                novos.append(dict(c=c, t=t, tipo='curta', par=A[i]['par'], i=i, j=j))
        for k in novos:
            i = k['i']
            k['antes'] = ' '.join(y['w'] for y in A[max(0, i - 7):i])
            k['depois'] = ' '.join(y['w'] for y in A[i:i + 7])
            if k.get('j') is not None:
                o = B[k['j']]
                k.update(p=o['p'], k=o['k'], wb=o['wb'], linha=o['linha'], recuo=round(o['recuo'], 1))
        C += novos
        # complemento: linhas recuadas de 1883 cuja primeira palavra não se alinhou. Ficam de fora as que não têm
        # palavra alinhada logo depois (títulos, epígrafes, cabeços, rodapés, capitulares), as notas de rodapé e as
        # que caem num começo de parágrafo do texto; as outras foram vistas na imagem.
        vistos = set()
        for j, o in enumerate(B):
            if o['ini'] and 9 < o['recuo'] < 50 and o['li'] not in vistos:
                vistos.add(o['li'])
                if j in inv:
                    continue
                perto = [inv[j + d] for d in (1, 2, 3) if j + d in inv and B[j + d]['li'] == o['li']]
                if not perto or re.match(r'\(\s*[0-9i*]\s*\)', o['linha']):
                    continue
                antes_ = [inv[j - d] for d in range(1, 30) if j - d in inv]
                de = antes_[0] + 1 if antes_ else 0
                if any(A[k]['ini'] for k in range(de, perto[0] + 1)) or (o['p'] == p0 and A[perto[0]]['par'] == 1):
                    continue
                complemento.append(dict(c=c, t=t, p=o['p'], recuo=round(o['recuo'], 1), linha=o['linha'],
                                        par=A[perto[0]]['par']))
    C.sort(key=lambda k: (k['c'], k['par'], k['i']))
    for n, k in enumerate(C, 1):
        k['id'] = 'P%03d' % n
    if saida:
        with open(saida, 'w', encoding='utf-8') as f:
            json.dump({'candidatos': C, 'complemento': complemento}, f, ensure_ascii=False, indent=0)
    # os candidatos são os das decisões (o complemento entra como «recuo_nao_alinhado»)
    decs = [d for d in decisoes() if d['sinal'] != 'recuo_nao_alinhado']
    a = [(k['id'], k['c'], k['par'], k['tipo'], k.get('p')) for k in C]
    b = [(d['id'], d['sermao'], d['paragrafo'], d['sinal'], d['pagina_1883_pdf']) for d in decs]
    print('levantamento: %d candidatos %s; complemento: %d linhas recuadas não alinhadas' % (
        len(C), dict(Counter(k['tipo'] for k in C)), len(complemento)))
    for x in complemento:
        print('  complemento: %s p. %d (recuo %.1f) «%s» §%s' % (x['c'], x['p'], x['recuo'], x['linha'][:60], x['par']))
    if a != b:
        print('ERRO candidatos diferentes dos do TSV: %s' % [x for x in a if x not in b][:5])
        return False
    print('candidatos iguais aos do TSV')
    return C


def folhas(pasta):
    """recortes das imagens de 1883, um por candidato, com a palavra marcada, em folhas de até 1700 px"""
    import pymupdf
    from PIL import Image, ImageDraw
    os.makedirs(pasta, exist_ok=True)
    P = Paginas()
    C = levantar()
    if not C:
        return False
    Z = 2.5

    def recorte(k):
        t, p, ki = k['t'], k['p'], k['k']
        L = P.linhas(t, p)
        W = P.doc(t)[p - 1].rect.width
        partes = []
        if ki == 0 and p > 1 and P.linhas(t, p - 1):
            Lp = P.linhas(t, p - 1)
            partes.append((p - 1, pymupdf.Rect(0, Lp[max(0, len(Lp) - 2)]['y'] - 3, W, Lp[-1]['y1'] + 3), None))
            partes.append((p, pymupdf.Rect(0, L[0]['y'] - 3, W, L[min(1, len(L) - 1)]['y1'] + 3), k['wb']))
        else:
            partes.append((p, pymupdf.Rect(0, L[max(0, ki - 2)]['y'] - 3, W, L[min(len(L) - 1, ki + 1)]['y1'] + 3), k['wb']))
        ims = []
        for pp, r, wb in partes:
            pix = P.doc(t)[pp - 1].get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=r)
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            if wb:
                x0, y0, x1, y1 = wb
                ImageDraw.Draw(im).rectangle([(x0 - r.x0) * Z - 3, (y0 - r.y0) * Z - 2, (x1 - r.x0) * Z + 3,
                                              (y1 - r.y0) * Z + 2], outline=(230, 0, 0), width=3)
            ims.append(im)
        out = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims) + 6 * (len(ims) - 1) + 34), 'white')
        y = 34
        for i in ims:
            out.paste(i, (0, y))
            y += i.height + 6
        ImageDraw.Draw(out).text((6, 6), '%s %s §%d p.%d %s' % (k['id'], k['c'], k['par'], p, k['tipo']), fill=(0, 0, 200))
        return out

    grupos, atual, alt = [], [], 0
    for k in C:
        if k.get('p') is None:
            continue
        im = recorte(k)
        if atual and alt + im.height > 1700:
            grupos.append(atual)
            atual, alt = [], 0
        atual.append(im)
        alt += im.height + 10
    if atual:
        grupos.append(atual)
    for n, ims in enumerate(grupos, 1):
        F = Image.new('RGB', (max(i.width for i in ims), sum(i.height + 10 for i in ims)), (200, 200, 200))
        y = 0
        for i in ims:
            F.paste(i, (0, y))
            y += i.height + 10
        F.save(os.path.join(pasta, 'f%02d.png' % n))
    print('%d folhas em %s' % (len(grupos), pasta))
    return True


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar':
        sys.exit(0 if levantar(sys.argv[2] if len(sys.argv) > 2 else None) else 1)
    if cmd == 'folhas' and len(sys.argv) == 3:
        sys.exit(0 if folhas(sys.argv[2]) else 1)
    if cmd == 'simular':
        simular()
        sys.exit(0)
    if cmd == 'aplicar':
        sys.exit(0 if aplicar() else 1)
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    print(__doc__)
    sys.exit(2)
