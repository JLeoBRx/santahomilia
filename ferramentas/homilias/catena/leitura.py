"""Catena Aurea, Marcos: leitura das quatro fontes em listas de palavras, sem cabeçalhos, números de página,
ornamentos e notas de rodapé (Etapa 1, tarefa 1-02).

Cada palavra é um dicionário: 'txt' (como está na fonte, com a pontuação), 'nucleo' (só letras e algarismos),
'n' (forma normalizada para comparar) e, no OCR novo de Parma, 'img' (número da imagem), 'caixa' (left, top, width,
height na imagem em tamanho cheio) e 'linha' (índice da linha na ordem de leitura).
"""
import csv
import os
import re
import statistics
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
M = os.path.join(RAIZ, 'dados', 'homilias', 'catena-aurea', 'marcos')
F = os.path.join(M, 'fontes')
CACHE = os.environ.get('CATENA_CACHE') or os.path.join(tempfile.gettempdir(), 'catena-aurea')

NOTA = re.compile(r'^\W{0,2}\(\s*[\w&]{1,2}\s*[\)\]j]')          # «(1) Al. ...», com as variantes do OCR
CHAMADA = re.compile(r'^\(\s*[\w&]{1,2}\s*\)([\.,:;»]*)$')       # «(1)» dentro do texto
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
    arq = os.path.join(CACHE, 'parma-tsv', f'l{n}.tsv')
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
        out.append({'top': min(c[1] for c in caixa), 'left': min(c[0] for c in caixa),
                    'right': max(c[0] + c[2] for c in caixa), 'h': statistics.median(c[3] for c in caixa),
                    'texto': ' '.join(w['text'] for w in ws), 'ws': list(zip([w['text'] for w in ws], caixa))})
    return W, H, out


def ordem_de_leitura(W, H, linhas):
    """faixas separadas pelas linhas que atravessam a medianiz (títulos); em cada faixa, a coluna da esquerda e
    depois a da direita; sem cabeçalho, número de página, ornamentos e blocos de notas"""
    g = medianiz(W, linhas)
    sep = sorted([l for l in linhas if l['left'] < g - 30 and l['right'] > g + 30], key=lambda l: l['top'])
    cortes = [-1] + [l['top'] for l in sep] + [H + 1]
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
            cols[col] = sem_rodape(ls, limite)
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
        if tipo == 'titulo' and l['top'] < H * 0.058:
            continue  # cabeçalho da página (título corrente e número)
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


RODAPE = re.compile(r'^\W{0,2}\(\s*[^\s()]{1,3}\s*[\)\];j]|^\(\w{0,2}\s+A[lLIJ1i4/]\b')


def sem_rodape(ls, limite):
    """as linhas da coluna sem as notas de rodapé dos editores: a nota começa, na metade de baixo da página, por
    «(1)» (ou o que o OCR fizer dele) no início de um bloco ou de uma linha em letra menor; vão com ela as linhas
    seguintes do bloco e os blocos seguintes que também começam assim (limite: a altura abaixo da qual a nota pode
    começar, 40% da faixa da página)"""
    out = []
    em_nota = False
    corpo = statistics.median([l['h'] for l in ls]) if ls else 40
    for bloco in blocos_por_espaco(ls):
        if em_nota and not RODAPE.match(bloco[0]['texto']):
            em_nota = False
        for k, l in enumerate(bloco):
            if not em_nota and l['top'] > limite and RODAPE.match(l['texto']) and \
                    (k == 0 or l['h'] <= corpo * 0.92 or l['top'] - bloco[k - 1]['top'] > 1.25 * linha_media(bloco)):
                em_nota = True
            if not em_nota:
                out.append(l)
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
        arq = os.path.join(CACHE, 'parma-tsv', f'l{n}.tsv')
        if not os.path.exists(arq):
            continue
        W, H, linhas = linhas_da_imagem(n)
        ordem = ordem_de_leitura(W, H, linhas)
        margem = {}
        for col in ('e', 'd'):
            lefts = [l['left'] for t, l in ordem if t == col]
            margem[col] = statistics.median(lefts) if lefts else 0
        for tipo, l in ordem:
            nlin += 1
            # a primeira palavra de verdade da linha (o OCR às vezes põe um ponto ou um traço solto na margem)
            k0 = next((k for k, (t, c) in enumerate(l['ws']) if re.search(r'[A-Za-z0-9]', t)), 0)
            for k, (t, c) in enumerate(l['ws']):
                if k < k0:
                    continue
                p = palavra(t, img=n, caixa=c, linha=nlin, titulo=(tipo == 'titulo'), inicio_de_linha=(k == k0),
                            altura=l['h'])
                if k == k0 and tipo != 'titulo':
                    p['recuo'] = c[0] - margem[tipo]  # o começo de parágrafo tem recuo de 60 a 90 pontos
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
