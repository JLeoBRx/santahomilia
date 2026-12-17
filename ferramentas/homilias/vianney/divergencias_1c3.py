"""Tarefa 1C3-06: divergências adiadas da V11 e decisões específicas (V21, V23, V24 e a regra geral da Etapa 1).

Os casos são os que as decisões nomeiam, um a um (AUTORIZADAS); não há levantamento. Cada um foi visto na imagem de
1883 (comando «folhas») e registrado em revisao-1883/divergencias-1c3.tsv com a leitura de 1883 e a evidência:
  v01 «les victimes» → «la victime» (1883; V24, regra geral da Etapa 1);
  v01 «I – Nous» e v66 «I – Si» → «I. – » (V24: números de seção, com o travessão do projeto);
  v04 (V23): a referência «(Dan. IV, 24).» volta ao corpo, depois das aspas, como em 1883; o parêntese solto de
      «aumône [^4]).» é o fecho dessa referência (a imagem de 1883 demonstra); a nota 4 de 1893 e a sua chamada ficam;
  v21 «(non-seulement)», v28 «(non-)seulement», v42 «croyez-(vous que)» (V21: só estes três);
  v78 «Dieu’ !» → «Dieu !» (V24: apóstrofo solto da digitação de 1893);
  v19 «nuit. ” ” Allez» → «nuit. ” “ Allez» (V24: direção das aspas; 1883 não imprime aspas aqui, mas mostra que a
      fala do Padre começa em «Allez» e acaba em «Vierge ;»).
Nada mais muda: as notas, as chamadas e os parágrafos ficam como estão.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-05.

    python3 ferramentas/homilias/vianney/divergencias_1c3.py folhas PASTA   # recortes das imagens (precisa dos PDFs)
    python3 ferramentas/homilias/vianney/divergencias_1c3.py simular        # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/divergencias_1c3.py aplicar        # grava sermões, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/divergencias_1c3.py conferir       # confere sermões, registro e camada
"""
import json
import os
import re
import subprocess
import sys
from collections import OrderedDict as O

sys.path.insert(0, os.path.dirname(__file__))
import camadas_1883  # noqa: E402
from notas_origem import separar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
NOME_REG = 'revisao-1883/divergencias-1c3.json'
REG = os.path.join(V, NOME_REG)
TSV = os.path.join(V, 'revisao-1883', 'divergencias-1c3.tsv')
CAMADA = '1C3-06'
ANTERIOR = '1C3-05'
DATA = '2026-12-17'
CAMPOS = ['id', 'sermao', 'tomo', 'decisao', 'antes', 'texto', 'depois', 'novo', 'pagina_1883_pdf', 'leitura_1883',
          'evidencia']
# o que cada decisão autoriza, caso a caso: (sermão, decisão, texto, forma nova, busca na página de 1883)
AUTORIZADAS = O([
    ('D01', ('v01', 'V24', 'I – Nous lisons', 'I. – Nous lisons', r'Nous lisons dans')),
    ('D02', ('v01', 'V24', '(serez) les victimes de ma colère', '(serez) la victime de ma colère', r'victime')),
    ('D03', ('v04', 'V23', 'par l’aumône [^4]). ” Il y a', 'par l’aumône [^4]. ” (Dan. IV, 24). Il y a', r'Rachetez')),
    ('D04', ('v19', 'V24', 'cette nuit. ” ” Allez, mon ami', 'cette nuit. ” “ Allez, mon ami', r'mon temps vient')),
    ('D05', ('v21', 'V21', '(non seulement) comme Dieu', '(non-seulement) comme Dieu', r'comme Dieu, mais')),
    ('D06', ('v28', 'V21', '(non) seulement il ne m’en', '(non-)seulement il ne m’en', r'fâcher')),
    ('D07', ('v42', 'V21', 'croyez (vous que) Joseph', 'croyez-(vous que) Joseph', r'Joseph f')),
    ('D08', ('v66', 'V24', 'I – Si nous ouvrons', 'I. – Si nous ouvrons', r'Si nous ouvrons')),
    ('D09', ('v78', 'V24', 'ô mon Dieu’ ! comment', 'ô mon Dieu ! comment', r'comment l.ont-ils')),
])
# o que fica de fora, registrado sem mudança
OBSERVACOES = [
    O([('assunto', 'v04: grafia da referência e espaço antes da chamada'),
       ('texto', '«par l’aumône [^4]. ” (Dan. IV, 24). Il y a»'),
       ('tratamento', 'A referência segue a forma escrita na V23, «(Dan. IV, 24).»; 1883 imprime o numeral em versalete '
                      '(«iv»). A pontuação é a de 1883 («aumône. » (Dan. iv, 24).»): ponto antes das aspas de fecho e '
                      'referência depois delas. A chamada [^4] fica onde estava, com o espaço que a camada recebida tem antes '
                      'dela (há outros seis casos de espaço antes da chamada no corpus, fora do escopo, como na V13); a nota 4 '
                      'de 1893 («Dan. IV, 24.») fica como variante (V23, V10).')]),
    O([('assunto', 'v19: aspas'),
       ('texto', '«en lui disant : “ Oh ! mon Père, … cette nuit. ” “ Allez, mon ami, lui dit le Père, recommandez-vous à '
                 'la sainte Vierge ; ” il lui donna»'),
       ('tratamento', '1883 não imprime aspas neste trecho (p. 354 do PDF do tomo 1). A imagem mostra o fim da fala do '
                      'pecador («cette nuit.») e a fala do Padre, de «Allez» a «Vierge ;», com a incisa «lui dit le Père» e '
                      'a narração depois: a aspa antes de «Allez» abre uma fala. Só ela muda de direção (V24); as aspas, que '
                      'são da camada recebida, ficam.')]),
]


def ler(c):
    with open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8') as f:
        return f.read()


def catalogo():
    with open(os.path.join(V, 'catalogo.json'), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def todos():
    return [s['codigo'] for s in catalogo()['sermoes']]


def palavras(t):
    """o campo «palavras» do catálogo: sequências de letras nos parágrafos"""
    return len(re.findall(r'[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+', ' '.join(re.findall(r'(?m)^@paragrafo \d+\n(.*)$', t))))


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
            out.append(d)
    return out


def lugar(t, d, forma=None):
    tr = d['antes'] + (d['texto'] if forma is None else forma) + d['depois']
    return t.index(tr) + len(d['antes']) if t.count(tr) == 1 else None


def novo_texto(c, t, ds):
    """aplica as decisões de um sermão; uma troca por decisão, só o trecho que difere"""
    ops = []
    for d in ds:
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


def chamadas(t):
    return re.findall(r'\[\^[^\]]+\]', t)


def montar(textos, decs):
    por = O()
    for d in decs:
        por.setdefault(d['sermao'], []).append(d)
    itens, novos = [], O()
    for c, ds in por.items():
        a = textos[c]
        b, its = novo_texto(c, a, ds)
        assert separar(a)[1] == separar(b)[1], '%s: notas mudaram' % c
        assert chamadas(a) == chamadas(b), '%s: chamadas mudaram' % c
        assert re.findall(r'(?m)^@.*$', a) == re.findall(r'(?m)^@.*$', b), '%s: cabeçalhos mudaram' % c
        for i, x in enumerate(its, 1):
            x['id'] = '%s-d%03d' % (c, i)
            x.move_to_end('id', last=False)
        itens += its
        novos[c] = b
    return itens, novos


def checar(textos, decs):
    erros = []
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    if [d['id'] for d in decs] != list(AUTORIZADAS):
        erros.append('as decisões do TSV não são exatamente as autorizadas (D01 a D%02d)' % len(AUTORIZADAS))
        return erros
    for d in decs:
        c, dec, texto, novo, _ = AUTORIZADAS[d['id']]
        if (d['sermao'], d['decisao'], d['texto'], d['novo']) != (c, dec, texto, novo):
            erros.append('%s: diferente do autorizado' % d['id'])
        if d['tomo'] != cat[c]['tomo'] or cat[c]['inedito']:
            erros.append('%s: tomo errado ou inédito' % d['id'])
        if not d['pagina_1883_pdf'] or not d['leitura_1883'] or len(d['evidencia']) < 40:
            erros.append('%s: sem página, leitura de 1883 ou evidência' % d['id'])
        if lugar(textos[c], d) is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
    return erros


def resumo(decs, itens, novos):
    por = O()
    for d in decs:
        por[d['decisao']] = por.get(d['decisao'], 0) + 1
    return O([('casos', len(decs)), ('vistos_na_imagem', sum(1 for d in decs if d['pagina_1883_pdf'])),
              ('por_decisao', por), ('sermoes_alterados', len(novos)), ('trocas', len(itens))])


def textos_anteriores():
    """o texto de cada sermão logo depois da 1C3-05 (antes desta camada)"""
    ids = [c[0] for c in camadas_1883.camadas()]
    return {c: (camadas_1883.depois_de(c, ANTERIOR) if CAMADA in ids else ler(c)) for c in todos()}


def registro(decs, itens, novos, head):
    return O([
        ('_leia', [
            'Tarefa 1C3-06: divergências adiadas da V11 e decisões específicas (V21, V23, V24 e a regra geral da Etapa 1). '
            'Gerado por ferramentas/homilias/vianney/divergencias_1c3.py aplicar, a partir de '
            'revisao-1883/divergencias-1c3.tsv.',
            'Cada caso é um dos nomeados pelas decisões e foi visto na imagem de 1883 («leitura_1883»: «|» marca o fim da '
            'linha impressa). «antes», «texto» e «depois» localizam o caso, uma vez só, no texto da 1C3-05.',
            'As notas, as chamadas e os parágrafos não mudam; a nota 4 de v04 (1893) fica como variante.',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-06», depois da «1C3-05»): «itens» tem '
            'cada troca com posicao_antes e posicao_depois; desfeitas da última para a primeira, volta o texto da 1C3-05.',
        ]),
        ('tarefa', '1C3-06'),
        ('fase', 'conferência na imagem, decisão e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', 'Documento do responsável de 16/12/2026 («Vianney — Aprovação da V13, atualização documental e '
                        'execução da 1C3»), 1C3-06; «Iniciar 1C3-06». Decisões V21, V23 e V24 do responsável.'),
        ('criterios', O([
            ('V21', 'v21, v28 e v42 seguem a forma impressa em 1883, hífen e posição; só estes três casos'),
            ('V23', 'a referência «(Dan. IV, 24).» de 1883 pertence ao corpo; a nota 4 de 1893 fica como variante; o '
                    'parêntese solto só muda se a imagem de 1883 demonstrar a solução'),
            ('V24', 'números de seção de v01 e v66 com ponto («I. – »); v78, apóstrofo solto retirado; v19, direção das '
                    'aspas conferida na imagem, sem mudar palavras nem outra pontuação; v01 «la victime» de 1883 (regra '
                    'geral da Etapa 1)'),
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
    for x in itens:
        print('  %s %s: «%s» → «%s»' % (x['id'], x['decisao'], x['antes'], x['depois']))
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
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(decs, itens, novos, head), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-06: divergências adiadas da V11 e decisões específicas (V21 em v21, v28, v42; '
                                        'V23 em v04; V24 em v01, v19, v66, v78; v01 «la victime»)')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        if s['codigo'] in novos:
            if NOME_REG not in s['revisao_1883']['registros']:
                s['revisao_1883']['registros'].append(NOME_REG)
            s['palavras'] = palavras(novos[s['codigo']])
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
    por = {}
    for d in decs:
        por.setdefault(d['sermao'], []).append(d)
    for c in todos():
        depois = camadas_1883.depois_de(c, CAMADA)
        if depois is None:
            erros.append('%s: as camadas não se desfazem' % c)
            continue
        regs = (cat[c].get('revisao_1883') or {}).get('registros', [])
        if c in novos:
            if novos[c] != depois:
                erros.append('%s: o texto da camada não é o das decisões aplicadas ao texto da %s' % (c, ANTERIOR))
            if NOME_REG not in regs:
                erros.append('%s: registro ausente do catálogo' % c)
        elif depois != antes[c] or NOME_REG in regs:
            erros.append('%s: sermão sem decisão de mudança mudou nesta camada' % c)
        for d in por.get(c, []):
            if lugar(depois, d, d['novo']) is None:
                erros.append('%s: «%s» não está no texto, no lugar' % (d['id'], d['novo']))
            if d['antes'] + d['texto'] + d['depois'] in depois:
                erros.append('%s: a forma antiga «%s» continua no texto' % (d['id'], d['texto']))
        if cat[c]['palavras'] != palavras(ler(c)):
            erros.append('%s: «palavras» do catálogo (%d) diferente do texto (%d)' % (c, cat[c]['palavras'], palavras(ler(c))))
    # v04: a nota 4 de 1893 e a sua chamada ficam (V23)
    _, notas = separar(camadas_1883.depois_de('v04', CAMADA))
    if not any(n['num'] == '4' and n['origem'] == '1893' and n['texto'] == 'Dan. IV, 24.' for n in notas):
        erros.append('v04: a nota 4 de 1893 não está como estava')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('1C3-06: %d casos (%s); %d trocas em %d sermões | erros: %d' % (
        k['casos'], ', '.join('%s %d' % x for x in k['por_decisao'].items()), k['trocas'], k['sermoes_alterados'],
        len(erros)))
    return not erros


def folhas(pasta):
    """recorte da página de 1883 de cada caso: a linha achada pela busca e duas de cada lado"""
    import pymupdf
    from PIL import Image, ImageDraw
    import paragrafos_1c3 as P
    os.makedirs(pasta, exist_ok=True)
    Pg = P.Paginas()
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    try:
        from PIL import ImageFont
        fonte = ImageFont.truetype('DejaVuSans.ttf', 22)
    except OSError:
        fonte = None
    n = 0
    for did, (c, _, _, _, busca) in AUTORIZADAS.items():
        t = cat[c]['tomo']
        p0, p1 = cat[c]['paginas_1883_pdf']
        for p in range(p0, p1 + 1):
            pg = Pg.doc(t)[p - 1]
            g = {}
            for w in pg.get_text('words'):
                g.setdefault((w[5], w[6]), []).append(w)
            linhas = sorted(([min(w[1] for w in v), max(w[3] for w in v), ' '.join(w[4] for w in sorted(v, key=lambda w: w[0]))]
                             for v in g.values()), key=lambda x: x[0])
            for k, (_, _, s) in enumerate(linhas):
                if not re.search(busca, s):
                    continue
                a, b = max(0, k - 2), min(len(linhas) - 1, k + 2)
                r = pymupdf.Rect(0, linhas[a][0] - 3, pg.rect.width, linhas[b][1] + 3)
                pix = pg.get_pixmap(matrix=pymupdf.Matrix(3, 3), clip=r)
                im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                out = Image.new('RGB', (im.width, im.height + 30), 'white')
                out.paste(im, (0, 30))
                ImageDraw.Draw(out).text((6, 3), '%s %s p.%d' % (did, c, p), fill=(0, 0, 200), font=fonte)
                out.save(os.path.join(pasta, '%s-p%d.png' % (did, p)))
                n += 1
                break
    print('%d recortes em %s' % (n, pasta))
    return True


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'folhas' and len(sys.argv) > 2:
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
