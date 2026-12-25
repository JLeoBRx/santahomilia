"""Catena Aurea, Marcos: leitura das quatro fontes em listas de palavras, sem cabeçalhos, números de página,
ornamentos e notas de rodapé (Etapa 1, tarefa 1-02).

Cada palavra é um dicionário: 'txt' (como está na fonte, com a pontuação), 'nucleo' (só letras e algarismos),
'n' (forma normalizada para comparar) e, no OCR novo de Parma, 'img' (número da imagem), 'caixa' (left, top, width,
height na imagem em tamanho cheio) e 'linha' (índice da linha na ordem de leitura).

O livro (Marcos ou João) vem de livros.py; em João as fontes são três, sem Turim.
"""
import csv
import os
import re
import statistics
import tempfile

from livros import LIVRO

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
M = os.path.join(RAIZ, 'dados', 'homilias', 'catena-aurea', LIVRO['pasta'])
F = os.path.join(M, 'fontes')
CACHE = os.environ.get('CATENA_CACHE') or os.path.join(tempfile.gettempdir(), 'catena-aurea')
# as imagens de Parma e o OCR novo delas: na pasta do cache (Marcos) ou numa subpasta do livro (João)
CACHE_DO_LIVRO = os.path.join(CACHE, LIVRO['pasta_do_cache'])

# o texto do livro na Vulgata Clementina (Clementine Vulgate Project), para o léxico e para achar os começos de seção
VULGATA_URL = 'https://raw.githubusercontent.com/BibleGet-I-O/Clementine-Vulgate/master/src/utf8/' + LIVRO['vulgata']


def vulgata():
    """o texto do livro na Vulgata, como baixado (fica no cache), e o mesmo texto com as ligaduras æ e œ reparadas:
    o arquivo traz «œ» como o caractere de controle U+009C (e «Œ» como U+008C), herança de uma conversão de código"""
    arq = os.path.join(CACHE, 'vulgata-' + LIVRO['vulgata'])
    if not os.path.exists(arq):
        import urllib.request
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(VULGATA_URL, timeout=120) as r:
            dados = r.read().decode('utf-8')
        with open(arq, 'w', encoding='utf-8') as f:
            f.write(dados)
    with open(arq, encoding='utf-8') as f:
        bruto = f.read()
    return bruto, bruto.replace('\x9c', 'œ').replace('\x8c', 'Œ')

# os livros da Vulgata Clementina, como estão no Clementine Vulgate Project: em João, a Vulgata inteira entra no
# léxico da colação (é texto limpo, sem erros de OCR, e cobre o vocabulário bíblico citado pelos Padres)
LIVROS_DA_VULGATA = ['Gn', 'Ex', 'Lv', 'Nm', 'Dt', 'Jos', 'Jdc', 'Rt', '1Rg', '2Rg', '3Rg', '4Rg', '1Par', '2Par', 'Esr',
                     'Neh', 'Tob', 'Jdt', 'Est', 'Job', 'Ps', 'Pr', 'Ecl', 'Ct', 'Sap', 'Sir', 'Is', 'Jr', 'Lam', 'Bar',
                     'Ez', 'Dn', 'Os', 'Joel', 'Am', 'Abd', 'Jon', 'Mch', 'Nah', 'Hab', 'Soph', 'Agg', 'Zach', 'Mal',
                     '1Mcc', '2Mcc', 'Mt', 'Mc', 'Lc', 'Jo', 'Act', 'Rom', '1Cor', '2Cor', 'Gal', 'Eph', 'Phlp', 'Col',
                     '1Thes', '2Thes', '1Tim', '2Tim', 'Tit', 'Phlm', 'Hbr', 'Jac', '1Ptr', '2Ptr', '1Jo', '2Jo', '3Jo',
                     'Jud', 'Apc']


def vulgata_inteira():
    """o texto dos 73 livros da Vulgata Clementina, um depois do outro (cada livro fica no cache), com as ligaduras
    reparadas"""
    import urllib.request
    pasta = os.path.join(CACHE, 'vulgata')
    os.makedirs(pasta, exist_ok=True)
    partes = []
    for livro in LIVROS_DA_VULGATA:
        arq = os.path.join(pasta, livro + '.lat')
        if not os.path.exists(arq):
            url = 'https://raw.githubusercontent.com/BibleGet-I-O/Clementine-Vulgate/master/src/utf8/' + livro + '.lat'
            with urllib.request.urlopen(url, timeout=120) as r:
                dados = r.read().decode('utf-8')
            with open(arq, 'w', encoding='utf-8') as f:
                f.write(dados)
        with open(arq, encoding='utf-8') as f:
            partes.append(f.read())
    bruto = ''.join(partes)
    return bruto, bruto.replace('\x9c', 'œ').replace('\x8c', 'Œ')


NOTA = re.compile(r'^\W{0,2}\(\s*[\w&]{1,2}\s*[\)\]j]')          # «(1) Al. ...», com as variantes do OCR
CHAMADA = re.compile(r'^\(\s*[\w&]{1,2}\s*\)([\.,:;»?!]*)$')       # «(1)» dentro do texto
# o título corrente como o OCR o lê no alto da página («CATENA. AUREA», «CXTENA», «IN MARCI EVANGELIUM CAP. IV.»)
# e o número da página («536», «A18»)
TITULO_CORRENTE = re.compile(r'\b[A-Z]{1,2}TENA\b|\bAUREA\b|EVANGEL\w*\s*,?\s+(CAP|PR)|^\W*[A\d]\d{1,3}\W*$|'
                             r'^\W*\d{1,4}\s+\S+\W+AUREA')
CABECALHO = re.compile(r'CATENA\s+AUR|EVANGEL\w*\s*,?\s+(CAP|PR)|Opera\s+omnia|^\W*\d{1,4}\W*$', re.I)


def normalizar(s):
    s = s.lower().replace('æ', 'ae').replace('œ', 'oe').replace('ë', 'e')
    s = re.sub(r'[^a-z0-9]', '', s)
    s = s.replace('ae', 'e').replace('oe', 'e').replace('j', 'i').replace('v', 'u')
    return s


def nucleo(s):
    return re.sub(r'[^A-Za-zÀ-ÿæœÆŒ0-9]', '', s)


def palavra(txt, **extra):
    d = {'txt': txt, 'nucleo': nucleo(txt), 'n': normalizar(txt)}
    d.update(extra)
    return d


def juntar_hifens(palavras):
    """une a palavra partida no fim da linha («baptiz-» + «abantur»)"""
    out = []
    for p in palavras:
        # o «« » que Parma repete no começo da linha de uma citação fica entre as duas metades da palavra partida
        # («ignis pro-» + «« babit. »»): sai, e a palavra se une
        if out and out[-1].get('fim_de_linha') and out[-1]['txt'].endswith(('-', '¬')) and p['txt'].strip() == '«':
            continue
        if out and out[-1].get('fim_de_linha') and out[-1]['txt'].endswith(('-', '¬')) and p['nucleo'] \
                and p['nucleo'][0].isalpha() and len(out[-1]['nucleo']) >= 1:
            a = out[-1]
            t = a['txt'].rstrip('-¬') + p['txt']
            novo = palavra(t, **{k: v for k, v in a.items() if k not in ('txt', 'nucleo', 'n', 'fim_de_linha')})
            if p.get('fim_de_linha'):
                novo['fim_de_linha'] = True
            out[-1] = novo
        else:
            out.append(p)
    return out


def reunir_fragmentos(palavras, lex):
    """une as palavras partidas que o OCR não uniu: o pedaço que termina em hífen, ou que não é palavra conhecida,
    com o seguinte (passando por cima de um sinal solto, como «:», «*» ou as aspas do começo da linha), quando a união
    é palavra conhecida e o segundo pedaço sozinho não é"""
    out = []
    i = 0
    while i < len(palavras):
        p = palavras[i]
        feito = False
        for salto in (1, 2):
            if i + salto >= len(palavras) or not p['nucleo'] or not p['nucleo'][-1:].isalpha():
                break
            if salto == 2 and palavras[i + 1]['nucleo']:
                break
            q = palavras[i + salto]
            if not q['nucleo'] or not q['nucleo'][0].islower():
                continue
            hifen = p['txt'].rstrip().endswith(('-', '¬', ':')) or salto == 2
            junto = normalizar(p['nucleo'] + q['nucleo'])
            if junto in lex and (hifen or p['n'] not in lex) and q['n'] not in lex:
                t = re.sub(r'\W+$', '', p['txt']) + q['txt'].lstrip('«*:—-')
                novo = palavra(t, **{k: v for k, v in p.items() if k not in ('txt', 'nucleo', 'n')})
                if q.get('fim_de_linha'):
                    novo['fim_de_linha'] = True
                out.append(novo)
                i += salto + 1
                feito = True
                break
        if not feito:
            out.append(p)
            i += 1
    return out


def tirar_aspas_de_linha(palavras):
    """tira as aspas « que Parma repete no começo de cada linha de uma citação"""
    out = []
    aberta = False
    for p in palavras:
        t = p['txt']
        if t.strip() == '«' and p.get('inicio_de_linha') and aberta:
            continue
        if '«' in t:
            aberta = True
        if '»' in t:
            aberta = False
        out.append(p)
    return out


def tirar_chamadas(palavras):
    """tira as chamadas de nota «(1)» do texto, passando a pontuação seguinte à palavra anterior"""
    out = []
    for p in palavras:
        m = CHAMADA.match(p['txt'])
        if m:
            if out and m.group(1):
                a = out[-1]
                out[-1] = dict(a, txt=a['txt'] + m.group(1))
            continue
        out.append(p)
    return out


# ---------- OCR novo de Parma (TSV do Tesseract, com a posição das palavras) ----------

def linhas_da_imagem(n):
    arq = os.path.join(CACHE_DO_LIVRO, 'parma-tsv', f'l{n}.tsv')
    with open(arq, encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    W, H = int(rows[0]['width']), int(rows[0]['height'])
    linhas = {}
    for r in rows:
        if r['level'] == '5' and r['text'].strip():
            k = (int(r['block_num']), int(r['par_num']), int(r['line_num']))
            linhas.setdefault(k, []).append(r)
    out = []
    for ws in linhas.values():
        ws.sort(key=lambda w: int(w['left']))
        caixa = [(int(w['left']), int(w['top']), int(w['width']), int(w['height'])) for w in ws]
        # a altura da linha é a das palavras: as aspas e os sinais soltos são baixos, e numa linha curta de citação
        # («« babit. »») a mediana com eles tomava a linha por ruído
        alturas = [c[3] for w, c in zip(ws, caixa) if re.search(r'[A-Za-z0-9]', w['text'])] or [c[3] for c in caixa]
        # e numa linha de palavras curtas sem haste («an mane ); ne cum») a mediana é a do olho da letra: para não a
        # tomar por ruído, vale também a altura das palavras com haste, maiúscula ou algarismo
        plenas = [c[3] for w, c in zip(ws, caixa) if re.search(r'[A-Zbdfhklgjpqty0-9]', w['text'])]
        # e numa linha de uma palavra só com sujeira ao lado («mitteretur. . E»), as alturas dos pontos baixam a mediana:
        # vale também a das palavras de três letras ou mais
        longas = [c[3] for w, c in zip(ws, caixa) if len(re.findall(r'[A-Za-z]', w['text'])) >= 3]
        h = statistics.median(alturas)
        if h < 24 and plenas:
            h = max(h, statistics.median(plenas))
        if h < 24 and longas:
            h = max(h, statistics.median(longas))
        out.append({'top': min(c[1] for c in caixa), 'left': min(c[0] for c in caixa),
                    'right': max(c[0] + c[2] for c in caixa), 'h': h,
                    'texto': ' '.join(w['text'] for w in ws), 'ws': list(zip([w['text'] for w in ws], caixa))})
    return W, H, out


def ordem_de_leitura(W, H, linhas):
    """faixas separadas pelas linhas que atravessam a medianiz (títulos); em cada faixa, a coluna da esquerda e
    depois a da direita; sem cabeçalho, número de página, ornamentos e blocos de notas"""
    g = medianiz(W, linhas)
    sep = sorted([l for l in linhas if l['left'] < g - 30 and l['right'] > g + 30], key=lambda l: l['top'])
    cortes = [-1] + [l['top'] for l in sep] + [H + 1]
    # o passo de uma linha à outra no corpo do texto, medido na página inteira (cada coluna, linhas em letra do corpo)
    corpo = statistics.median([l['h'] for l in linhas if l['h'] >= 24] or [40])
    passos = []
    for col in (True, False):
        ls = sorted([l for l in linhas if l not in sep and l['h'] > 0.9 * corpo and
                     ((l['left'] + l['right']) / 2 < g) == col], key=lambda l: l['top'])
        passos += [b['top'] - a['top'] for a, b in zip(ls, ls[1:]) if 45 <= b['top'] - a['top'] <= 70]
    passo = statistics.median(passos) if len(passos) >= 10 else None
    ordem = []
    for i in range(len(cortes) - 1):
        a, b = cortes[i], cortes[i + 1]
        if i > 0:
            ordem.append(('titulo', sep[i - 1]))
        limite = max(a, 0) + 0.4 * (min(b, H) - max(a, 0))
        cols = {}
        for col in ('e', 'd'):
            ls = sorted([l for l in linhas if l not in sep and a < l['top'] < b
                         and (((l['left'] + l['right']) / 2 < g) == (col == 'e'))], key=lambda l: l['top'])
            cols[col] = sem_rodape(ls, limite, passo)
        # faixas menores, separadas por um espaço em branco que corta as duas colunas (a epígrafe do prefácio, o
        # bloco do Evangelho no começo de cada capítulo): cada uma se lê coluna da esquerda e depois da direita
        todas = sorted(cols['e'] + cols['d'], key=lambda l: l['top'])
        esp = [todas[k + 1]['top'] - todas[k]['top'] for k in range(len(todas) - 1)]
        passo = statistics.median([x for x in esp if x > 20]) if any(x > 20 for x in esp) else 56
        sub = [a] + [todas[k + 1]['top'] - 1 for k, x in enumerate(esp) if x > max(1.9 * passo, 100)] + [b]
        for m in range(len(sub) - 1):
            for col in ('e', 'd'):
                for l in cols[col]:
                    if sub[m] <= l['top'] < sub[m + 1] or (m == len(sub) - 2 and l['top'] == sub[m + 1]):
                        ordem.append((col, l))
    out = []
    for tipo, l in ordem:
        t = l['texto']
        n = len(t.replace(' ', ''))
        boas = len(re.findall(r'[A-Za-z0-9.,;:?!()«»\'-]', t))
        letras = len(re.findall(r'[A-Za-z]', t))
        if l['h'] < 24 or boas < 0.6 * n or letras < 3 or (letras < 0.4 * n and not (n <= 15 and re.search(r'[A-Za-z]{3}', t))):
            continue  # ornamento ou ruído (fica uma linha curta como «Isa. 49, 6.»)
        if l['top'] < H * 0.058 and (TITULO_CORRENTE.search(t) or l['top'] < H * LIVRO['cabecalho_ate']):
            # cabeçalho da página (título corrente e número), numa linha só ou em pedaços; nas páginas ímpares o
            # cabeçalho fica mais alto, e a primeira linha do texto cai na faixa de cima: ela fica
            continue
        if l['top'] > H * 0.88 and (CABECALHO.search(t) or len(t) < 6):
            continue  # número da página, assinatura do caderno
        out.append((tipo, l))
    return out


def medianiz(W, linhas):
    """a posição x entre as colunas: o meio da faixa, entre 35% e 65% da largura, que menos linhas atravessam
    (as páginas pares e ímpares têm margens diferentes)"""
    xs = range(int(W * 0.35), int(W * 0.65), 10)
    cont = [sum(1 for l in linhas if l['left'] < x - 30 and l['right'] > x + 30) for x in xs]
    m = min(cont)
    melhores = [x for x, c in zip(xs, cont) if c == m]
    # a faixa contínua mais longa entre as melhores
    faixas, atual = [], [melhores[0]]
    for x in melhores[1:]:
        if x - atual[-1] == 10:
            atual.append(x)
        else:
            faixas.append(atual); atual = [x]
    faixas.append(atual)
    f = max(faixas, key=len)
    return (f[0] + f[-1]) / 2


RODAPE = re.compile(r'^\W{0,2}\(\s*[^\s()]{1,3}\s*[\)\];j]|^\(\w{0,2}\s+A[lLIJ1i4/]\b|^\d{1,2}\)\s|^\(?\s*\d{1,2}\)?\s*A[lL]\.')


MARCA_DE_NOTA = re.compile(r'Nicol|edit\.|\bA[lL]\.|Opera omnia|Veneta|exempla')
NOTAS_TIRADAS = []  # as linhas de nota tiradas (em parma_tesseract: pares imagem, linha), para conferir


def sem_rodape(ls, limite, passo_da_pagina=None):
    """as linhas da coluna sem as notas de rodapé dos editores (variantes «Al. ...», observações «Ex edit. P.
    Nicolai»): o bloco depois do último espaço em branco, em letra menor e com as linhas mais juntas; e, como antes,
    a linha que começa por «(1)» (ou o que o OCR fizer dele) no início de um bloco ou em letra menor, com as
    seguintes (limite: a altura abaixo da qual a nota pode começar, 40% da faixa da página)"""
    out = []
    em_nota = False
    ls = [l for l in ls if l['h'] >= 24 and len(re.findall(r'[A-Za-z]', l['texto'])) >= 3]  # fora os fios «|»
    corpo = statistics.median([l['h'] for l in ls]) if ls else 40
    # a nota é composta em letra menor, com as linhas mais juntas (uns 45 pontos de uma à outra, contra 55 no corpo);
    # o passo do corpo se mede só entre linhas em letra do corpo (a epígrafe e o bloco do Evangelho também são
    # compostos mais juntos)
    passos = [b['top'] - a['top'] for a, b in zip(ls, ls[1:])
              if 20 <= b['top'] - a['top'] <= 90 and a['h'] > 0.9 * corpo and b['h'] > 0.9 * corpo]
    passo = passo_da_pagina or (statistics.median(passos) if passos else 56)
    # o bloco de notas fica depois do último espaço em branco da coluna (abaixo do limite), com as linhas mais juntas
    # e a letra menor; o bloco logo acima, se também é assim, também é nota
    def junto(bl):
        esp = [b['top'] - a['top'] for a, b in zip(bl, bl[1:]) if b['top'] - a['top'] >= 20]
        return statistics.median(esp) <= 0.9 * passo if esp else None
    vaos = [k for k in range(1, len(ls)) if ls[k]['top'] > limite and (ls[k]['top'] - ls[k - 1]['top'] > 1.15 * passo or
            (ls[k]['top'] - ls[k - 1]['top'] > 1.08 * passo and RODAPE.match(ls[k]['texto'])))]
    corte = None
    fim_bloco = len(ls)
    for k in reversed(vaos):
        bl = ls[k:fim_bloco]
        h = statistics.median([l['h'] for l in bl])
        j = junto(bl)
        nota = (j and len(bl) >= 2 and (h <= 0.95 * corpo or RODAPE.match(bl[0]['texto']))) or \
            (j is None and (RODAPE.match(bl[0]['texto']) or bl[0]['h'] <= 0.85 * corpo))
        # o bloco de cima só é nota se começa como nota ou traz as marcas dos editores (no fim de um parágrafo o
        # corpo também pode ter duas linhas mais baixas e juntas)
        if nota and corte is not None and not RODAPE.match(bl[0]['texto']) and \
                not MARCA_DE_NOTA.search(' '.join(l['texto'] for l in bl)):
            nota = False
        if not nota or k < 2:
            break
        corte, fim_bloco = k, k
    if corte is not None:
        NOTAS_TIRADAS.extend(ls[corte:])
        ls = ls[:corte]
    blocos = blocos_por_espaco(ls)
    # os blocos do fim da coluna em letra menor, depois de um espaço, também são nota (a nota que continua da página
    # anterior não traz número); nunca o primeiro bloco (o do Evangelho, também em letra menor, abre a faixa)
    while len(blocos) > 1 and blocos[-1][0]['top'] > limite and len(blocos[-1]) <= 14 and \
            statistics.median([l['h'] for l in blocos[-1]]) <= corpo * 0.88:
        NOTAS_TIRADAS.extend(blocos.pop())
    for bloco in blocos:
        if em_nota and not RODAPE.match(bloco[0]['texto']):
            em_nota = False
        for k, l in enumerate(bloco):
            if not em_nota and l['top'] > limite and RODAPE.match(l['texto']) and \
                    (k == 0 or l['h'] <= corpo * 0.92 or l['top'] - bloco[k - 1]['top'] > 1.25 * linha_media(bloco)):
                em_nota = True
            if not em_nota:
                out.append(l)
            else:
                NOTAS_TIRADAS.append(l)
    return out


def linha_media(bloco):
    esp = [bloco[i + 1]['top'] - bloco[i]['top'] for i in range(len(bloco) - 1)]
    return statistics.median(esp) if esp else 50


def blocos_por_espaco(ls):
    if not ls:
        return []
    esp = [ls[i + 1]['top'] - ls[i]['top'] for i in range(len(ls) - 1)]
    med = statistics.median(esp) if esp else 50
    blocos, atual = [], [ls[0]]
    for i in range(1, len(ls)):
        if esp[i - 1] > 1.6 * med:
            blocos.append(atual)
            atual = []
        atual.append(ls[i])
    blocos.append(atual)
    return blocos


def parma_tesseract(imagens):
    palavras = []
    nlin = 0
    for n in imagens:
        arq = os.path.join(CACHE_DO_LIVRO, 'parma-tsv', f'l{n}.tsv')
        if not os.path.exists(arq):
            continue
        W, H, linhas = linhas_da_imagem(n)
        antes = len(NOTAS_TIRADAS)
        ordem = ordem_de_leitura(W, H, linhas)
        NOTAS_TIRADAS[antes:] = [(n, l) for l in NOTAS_TIRADAS[antes:]]
        margem = {}
        for col in ('e', 'd'):
            lefts = [l['left'] for t, l in ordem if t == col]
            margem[col] = statistics.median(lefts) if lefts else 0
        for tipo, l in ordem:
            nlin += 1
            # a primeira palavra de verdade da linha (o OCR às vezes põe um ponto ou um traço solto na margem)
            k0 = next((k for k, (t, c) in enumerate(l['ws']) if re.search(r'[A-Za-z0-9]', t)), 0)
            for k, (t, c) in enumerate(l['ws']):
                # o que vem antes fica de fora, menos as aspas «: a de abrir uma citação no começo da linha é texto
                # (a repetida nas linhas seguintes da citação sai em tirar_aspas_de_linha)
                if k < k0 and t.strip() != '«':
                    continue
                if k < k0:
                    palavras.append(palavra(t, img=n, caixa=c, linha=nlin, titulo=(tipo == 'titulo'),
                                            inicio_de_linha=True, altura=l['h']))
                    continue
                # o E maiúsculo desta fonte sai «£» no OCR novo
                p = palavra(re.sub(r'^(\W*)£', r'\1E', t), img=n, caixa=c, linha=nlin, titulo=(tipo == 'titulo'),
                            inicio_de_linha=(k == k0), altura=l['h'])
                if k == k0 and tipo != 'titulo':
                    # o começo de parágrafo tem recuo de 60 a 90 pontos; as aspas que abrem cada linha de uma citação
                    # («« ne abieritis») ficam na margem e não são recuo; o OCR novo lê algumas como «*» ou «•»; o mesmo
                    # vale para o parêntese que abre a linha depois delas («« ( inquit Joan. 8 )»)
                    x = l['ws'][0][1][0] if k0 and all(re.fullmatch(r'[«»"“”„\'*•·(]+', w) for w, _ in l['ws'][:k0]) \
                        else c[0]
                    p['recuo'] = x - margem[tipo]
                if k == len(l['ws']) - 1:
                    p['fim_de_linha'] = True
                palavras.append(p)
    return tirar_chamadas(juntar_hifens([p for p in palavras if p['txt'].strip()]))


# ---------- OCRs do archive.org (texto corrido) ----------

def ocr_archive(chave):
    with open(os.path.join(F, chave + '.txt'), encoding='utf-8') as f:
        linhas = f.read().split('\n')
    palavras = []
    for l in linhas:
        t = l.strip()
        if not t:
            continue
        if CABECALHO.search(t) and len(t) < 60:
            continue
        if NOTA.match(t) or re.match(r'^\W{0,2}[\'\*«]\s*\w', t) and chave == 'vives':
            continue
        letras = len(re.findall(r'[A-Za-z]', t))
        if letras < 0.5 * len(t.replace(' ', '')):
            continue
        ws = t.split()
        for k, w in enumerate(ws):
            p = palavra(w, inicio_de_linha=(k == 0))
            if k == len(ws) - 1:
                p['fim_de_linha'] = True
            palavras.append(p)
    return tirar_chamadas(juntar_hifens(palavras))
