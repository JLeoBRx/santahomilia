"""Catena Aurea, Marcos: colação das quatro leituras e texto latino de trabalho (Etapa 1, tarefas 1-02 e 1-03).

Base: o OCR novo de Parma (parma-tesseract), na ordem de leitura das páginas, porque ele dá a imagem e a posição de
cada palavra. Votam com ele o OCR do archive.org de Parma, o de Vivès e o de Turim, alinhados palavra a palavra.

Em cada posição:
1. uma forma (normalizada: maiúsculas, ae/e, j/i, u/v) com dois votos ou mais, sem empate, é aceita;
2. num empate de dois contra dois, vence a forma das duas leituras de Parma (D4), e a outra fica registrada como
   variante das outras edições;
3. sem maioria, vence a única forma que for palavra latina conhecida (léxico abaixo);
4. o resto vai para a lista de dúvidas, conferidas na imagem de Parma; a decisão fica em revisao/decisoes.tsv.
A forma escrita é a de Parma quando Parma está no grupo vencedor e é palavra conhecida; senão, a de Vivès; senão, a de
Turim. Palavras que faltam na base são acrescentadas quando o OCR do archive.org de Parma as traz e Vivès ou Turim
as trazem iguais, no mesmo lugar, sem repetir o que a base já tem ali perto.

Léxico: as formas que aparecem ao menos três vezes em cada uma de duas leituras diferentes (nos volumes inteiros dos
OCRs do archive.org e no OCR novo de Marcos), mais as da Vulgata de Marcos que estiverem no cache, menos uma lista
de erros de OCR frequentes.

Uso:
  python3 colacao_marcos.py gerar          # gera latim/mcNN.txt, revisao/duvidas.json e revisao/colacao.json
  python3 colacao_marcos.py recortes CAP   # monta as imagens das dúvidas do capítulo CAP (no cache)
"""
import bisect
import collections
import difflib
import json
import os
import re
import sys
import urllib.request

import leitura as L

M = L.M
REV = os.path.join(M, 'revisao')
LAT = os.path.join(M, 'latim')
DECISOES = os.path.join(REV, 'decisoes.tsv')
IMAGENS = range(351, 461)
LIXO = {'el', 'esl', 'ul', 'ct', 'cnim', 'aulem', 'uon', 'nou', 'iu', 'ia', 'hoe', 'eum_', 'csl', 'eap', 'vcl', 'mare_'}
ARCHIVE_VOLUMES = {'parma-archive': 'sanctithomaeaqui11thom', 'vives': 'doctorisangelici16thom',
                   'turim': 'catenaaureainqua0000stho'}


# ---------- alinhamento ----------

def alinhar(base, outra, k=4):
    """mapa posição na base -> posição na outra, e inserções {posição na base: [posições na outra]}"""
    nb, no = [p['n'] for p in base], [p['n'] for p in outra]

    def grams(ns):
        c, pos = collections.Counter(), {}
        for i in range(len(ns) - k + 1):
            g = tuple(ns[i:i + k])
            c[g] += 1
            pos[g] = i
        return {g: pos[g] for g, v in c.items() if v == 1}
    gb, go = grams(nb), grams(no)
    pares = sorted((gb[g], go[g]) for g in gb.keys() & go.keys())
    # maior subsequência crescente em 'outra'
    tails, idx, prev = [], [], [None] * len(pares)
    for i, (_, j) in enumerate(pares):
        t = bisect.bisect_left(tails, j)
        if t == len(tails):
            tails.append(j); idx.append(i)
        else:
            tails[t] = j; idx[t] = i
        prev[i] = idx[t - 1] if t > 0 else None
    cadeia = []
    i = idx[-1] if idx else None
    while i is not None:
        cadeia.append(pares[i]); i = prev[i]
    cadeia.reverse()
    mapa, ins = {}, {}
    pontos = [(-1, -1)]
    for a, b in cadeia:
        if a > pontos[-1][0] and b > pontos[-1][1]:
            pontos.append((a, b))
    pontos.append((len(nb), len(no)))
    for (a0, b0), (a1, b1) in zip(pontos, pontos[1:]):
        # trecho entre âncoras
        sa, sb = nb[a0 + 1:a1], no[b0 + 1:b1]
        if sa or sb:
            if len(sa) * len(sb) > 4_000_000:
                continue
            sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
                    for d in range(i2 - i1):
                        mapa[a0 + 1 + i1 + d] = b0 + 1 + j1 + d
                elif tag == 'insert':
                    ins[a0 + 1 + i1] = list(range(b0 + 1 + j1, b0 + 1 + j2))
                elif tag == 'replace':
                    # tamanhos diferentes: casa as palavras parecidas, uma a uma, em ordem
                    jj = j1
                    for ii in range(i1, i2):
                        for j in range(jj, j2):
                            if difflib.SequenceMatcher(None, sa[ii], sb[j]).ratio() >= 0.6:
                                mapa[a0 + 1 + ii] = b0 + 1 + j; jj = j + 1
                                break
        if 0 <= a1 < len(nb):
            for d in range(k):
                if a1 + d < len(nb) and b1 + d < len(no):
                    mapa[a1 + d] = b1 + d
    return mapa, ins


# ---------- léxico ----------

def contar(palavras):
    return collections.Counter(p['nucleo'].lower().replace('æ', 'ae').replace('œ', 'oe') for p in palavras)


def lexico(leituras):
    """formas que aparecem ao menos duas vezes no volume de Vivès e ao menos duas no de Turim (outras edições, outros
    OCRs: os erros de leitura de Parma, que os dois OCRs de Parma repetem, não entram), mais as da Vulgata de Marcos"""
    conts = {}
    for chave in ('vives', 'turim'):
        arq = os.path.join(L.CACHE, ARCHIVE_VOLUMES[chave] + '_djvu.txt')
        if os.path.exists(arq):
            with open(arq, encoding='utf-8') as f:
                t = re.sub(r'-\s*\n\s*', '', f.read())
        else:
            t = ' '.join(p['nucleo'] for p in leituras[chave])
        conts[chave] = collections.Counter(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', t))
    lex = {w for w, c in conts['vives'].items() if c >= 2 and conts['turim'][w] >= 2}
    freq = collections.Counter()
    for c in conts.values():
        freq.update(c)
    lex -= nomes_deformados(lex, freq)
    vulg = os.path.join(L.CACHE, 'vulgata-Mc.lat')
    if os.path.exists(vulg):
        with open(vulg, encoding='utf-8') as f:
            lex.update(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', f.read()))
    return lex - {L.normalizar(w) for w in LIXO}, freq


def baixa(w):
    return w.lower().replace('æ', 'ae').replace('œ', 'oe')


def conhecida(p, lex):
    return p['n'].isdigit() or p['n'] in lex


SOLTA = str.maketrans({'e': 'c', 'l': 'i', 't': 'i', 'f': 'i', 'n': 'u', 'y': 'u'})
ROMANOS = {'ii': '2', 'iii': '3', 'iv': '4', 'vii': '7', 'viii': '8', 'ix': '9', 'xi': '11', 'xii': '12',
           'xiii': '13', 'xiv': '14', 'xv': '15', 'xvi': '16', 'xvii': '17', 'xviii': '18', 'xix': '19', 'xx': '20'}


def chave_solta(p):
    """forma normalizada em que as trocas mais comuns dos OCRs (c/e, i/l/t, n/u, rn/m...) se confundem; os nomes dos
    autores, que vêm em versalete e saem muito deformados, valem pelo nome"""
    a = autor_de(p, frouxo=True)
    if a:
        return '@' + a
    return p['n'].replace('rn', 'm').translate(SOLTA)


# ---------- votação ----------

def chave_de(p):
    c = p['caixa']
    return f"l{p['img']}:{c[0]}:{c[1]}"


def ler_decisoes():
    d = {}
    if os.path.exists(DECISOES):
        with open(DECISOES, encoding='utf-8') as f:
            for l in f:
                if l.startswith('#') or not l.strip() or l.startswith('chave\t'):
                    continue
                c = l.rstrip('\n').split('\t')
                d[c[0]] = {'leitura': c[1], 'base': c[2] if len(c) > 2 else '', 'nota': c[3] if len(c) > 3 else ''}
    return d


ANTES, DEPOIS = set('(«['), set('.,;:?!)»]')


def pontuacao(txt):
    m = re.match(r'^(\W*)(.*?)(\W*)$', txt)
    a = ''.join(c for c in m.group(1) if c in ANTES)
    d = ''.join(c for c in m.group(3) if c in DEPOIS)
    return a, d


def com_pontuacao(forma, modelo, outros=()):
    """a forma escolhida com a pontuação do modelo (a palavra da base), só com sinais de verdade; se o modelo não traz
    sinal depois da palavra e duas das outras leituras trazem o mesmo, vale esse"""
    a, d = pontuacao(modelo['txt'])
    if not d and outros:
        c = collections.Counter(pontuacao(q['txt'])[1] for q in outros if q is not modelo)
        if c:
            sinal, n = c.most_common(1)[0]
            if sinal and n >= 2:
                d = sinal
    nuc = forma['nucleo'] if isinstance(forma, dict) else forma
    return a + nuc + d


def votar(base, outras, lex, freq, decisoes):
    nomes = list(outras)
    mapas = {k: alinhar(base, outras[k]) for k in nomes}
    texto, duvidas, variantes = [], [], []
    est = collections.Counter()
    parma = ('parma-tesseract', 'parma-archive')
    for i, p in enumerate(base):
        # palavras que faltam na base e que duas das outras leituras trazem iguais, no mesmo lugar
        cands = {}
        for k in nomes:
            js = mapas[k][1].get(i)
            if js and len(js) <= 12:
                cands.setdefault(tuple(chave_solta(outras[k][j]) for j in js), []).append(k)
        for kk, ks in cands.items():
            perto = {tuple(chave_solta(q) for q in base[x:x + len(kk)]) for x in range(max(0, i - 30), i + 30)}
            if len(ks) >= 2 and 'parma-archive' in ks and kk not in perto:
                k0 = 'parma-archive'
                for j in mapas[k0][1][i]:
                    q = outras[k0][j]
                    texto.append({'txt': q['txt'], 'nucleo': q['nucleo'], 'img': p['img'], 'caixa': p['caixa'],
                                  'linha': p['linha'], 'regra': 'acrescentada', 'de': ks,
                                  'inicio_de_linha': False, 'titulo': p.get('titulo')})
                    est['acrescentada'] += 1
                break
        leit = {'parma-tesseract': p}
        for k in nomes:
            j = mapas[k][0].get(i)
            if j is not None:
                leit[k] = outras[k][j]
        grupos = collections.defaultdict(list)
        nums = {k: numero(q) for k, q in leit.items()}
        so_numeros = all(nums.values()) and len(leit) > 1
        for k, q in leit.items():
            grupos[('#' + nums[k]) if so_numeros else chave_solta(q)].append(k)
        orden = sorted(grupos.items(), key=lambda kv: -len(kv[1]))
        regra, escolha = None, None
        dec = decisoes.get(chave_de(p))
        # o nome do autor: uma das leituras o traz exato, ou a base o traz deformado pelo versalete
        fortes = {a for q in leit.values() for a in [autor_de(q)] if a and q['n'] == L.normalizar(a)}
        if not fortes and not any(conhecida(q, lex) for q in leit.values()):
            a = autor_versalete(p['nucleo'])
            if a:
                fortes = {a}
        if not p['nucleo']:
            a, d = pontuacao(p['txt'])
            regra, escolha = 'pontuacao', (a + d if p['txt'].strip() not in ('—', '-') else '')
        elif dec:
            regra = 'decisao'
            escolha = com_pontuacao(dec['leitura'], p)
        elif so_numeros and len(orden) > 1:
            pass  # números que divergem (o 3 de Parma sai 5 nos dois OCRs): sempre conferidos na imagem
        elif len(fortes) == 1 and not conhecida(p, lex) and (len(orden) > 1 or L.normalizar(p['nucleo']) !=
                                                               L.normalizar(next(iter(fortes)))):
            regra = 'autor'
            escolha = com_pontuacao(fortes.pop(), p)
        elif len(orden) == 1:
            regra = 'unanime' if len(leit) > 1 else 'so_a_base'
        elif len(orden[0][1]) >= 2 and len(orden[0][1]) > len(orden[1][1]):
            regra = 'maioria'
        elif len(orden[0][1]) == 2 and len(orden[1][1]) == 2 and \
                any(set(g[1]) == set(parma) for g in orden[:2]):
            g = next(g for g in orden[:2] if set(g[1]) == set(parma))
            outra = next(x for x in orden[:2] if x is not g)
            if any(conhecida(leit[k], lex) for k in parma):
                orden = [g, outra]      # duas leituras de Parma, palavra conhecida: vale Parma (D4)
                regra = 'parma_no_empate'
            elif any(conhecida(leit[k], lex) for k in outra[1]):
                orden = [outra, g]      # o mesmo erro nos dois OCRs de Parma: valem Vivès e Turim
                regra = 'erro_comum_de_parma'
        else:
            validos = [g for g in orden if any(conhecida(leit[k], lex) for k in g[1])]
            if len(validos) == 1:
                orden = [validos[0]] + [g for g in orden if g is not validos[0]]
                regra = 'lexico'
        forma = None
        if escolha is None and regra is not None:
            forma = grafia(orden[0][1], leit, lex, freq)
            if forma is None and regra == 'so_a_base':
                forma = p
            if forma is None:
                regra = None
        if regra is None:
            regra = 'duvida'
            duvidas.append({'chave': chave_de(p), 'img': p['img'], 'caixa': p['caixa'], 'pos': len(texto),
                            'leituras': {k: q['txt'] for k, q in leit.items()}})
            forma = p
        if escolha is None:
            escolha = com_pontuacao(forma, p, list(leit.values()))
        if regra in ('maioria', 'parma_no_empate', 'lexico', 'erro_comum_de_parma') and len(orden) > 1:
            # o que as outras edições trazem de diferente, fora os erros de OCR, fica registrado
            for g in orden[1:]:
                ks = [k for k in g[1] if k in ('vives', 'turim')]
                if ks and all(conhecida(leit[k], lex) for k in ks) and len(ks) == len(g[1]) and \
                        (len(ks) == 2 or regra == 'parma_no_empate'):
                    variantes.append({'chave': chave_de(p), 'texto': L.nucleo(escolha),
                                      'outras': {k: leit[k]['txt'] for k in ks}, 'regra': regra})
        if regra not in ('autor', 'decisao', 'pontuacao') and L.nucleo(escolha)[:1].isupper() and \
                L.normalizar(L.nucleo(escolha)) not in lex:
            a = autor_versalete(L.nucleo(escolha)) or autor_versalete(p['nucleo'])
            if a and L.normalizar(a) != L.normalizar(L.nucleo(escolha)):
                if regra == 'duvida':
                    duvidas.pop()
                regra, escolha = 'autor', com_pontuacao(a, p, list(leit.values()))
        est[regra] += 1
        texto.append({'txt': escolha, 'nucleo': L.nucleo(escolha), 'img': p['img'], 'caixa': p['caixa'],
                      'linha': p['linha'], 'regra': regra, 'inicio_de_linha': p.get('inicio_de_linha'),
                      'titulo': p.get('titulo'), 'chave': chave_de(p), 'recuo': p.get('recuo', 0), 'bruto': p['txt'],
                      'altura': p.get('altura')})
    return texto, duvidas, variantes, est


def grafia(ks, leit, lex, freq):
    """a forma escrita, dentro do grupo vencedor: a das duas leituras de Parma, se coincidem e é palavra conhecida;
    senão a mais votada das conhecidas (no empate, a mais frequente em Vivès e Turim), escrita como Parma a escreve
    quando uma das leituras de Parma a traz; sem nenhuma conhecida, a que duas leituras trazem iguais"""
    formas = collections.defaultdict(list)
    for k in ks:
        formas[leit[k]['n']].append(k)
    if 'parma-tesseract' in ks and 'parma-archive' in ks:
        if leit['parma-tesseract']['n'] == leit['parma-archive']['n'] and conhecida(leit['parma-tesseract'], lex):
            return leit['parma-tesseract']
    boas = [(w, kk) for w, kk in formas.items() if w.isdigit() or w in lex]
    if not boas:
        w, kk = max(formas.items(), key=lambda x: len(x[1]))
        return leit[ordem_de_grafia(kk)[0]] if len(kk) >= 2 else None
    boas.sort(key=lambda x: (-len(x[1]), -freq[x[0]]))
    return leit[ordem_de_grafia(boas[0][1])[0]]


def ordem_de_grafia(kk):
    return [k for k in ('parma-tesseract', 'parma-archive', 'vives', 'turim') if k in kk]


def numero(q):
    """o número que a palavra representa (algarismos, ou romano em minúsculas como Vivès os escreve), ou None"""
    if re.fullmatch(r'\d+', q['nucleo']):
        return q['nucleo']
    return ROMANOS.get(q['nucleo'])


# ---------- estrutura: capítulos, seções, trechos ----------

ORDINAIS = ['PRIMUM', 'SECUNDUM', 'TERTIUM', 'QUARTUM', 'QUINTUM', 'SEXTUM', 'SEPTIMUM', 'OCTAVUM', 'NONUM',
            'DECIMUM', 'UNDECIMUM', 'DUODECIMUM', 'DECIMUMTERTIUM', 'DECIMUMQUARTUM', 'DECIMUMQUINTUM',
            'DECIMUMSEXTUM']
AUTORES = ['Hieronymus', 'Beda', 'Chrysostomus', 'Theophylactus', 'Augustinus', 'Glossa', 'Gregorius', 'Origenes',
           'Remigius', 'Severianus', 'Hilarius', 'Ambrosius', 'Cyrillus', 'Leo', 'Victor', 'Chrysologus',
           'Isidorus', 'Basilius', 'Nyssenus', 'Eusebius', 'Damascenus', 'Rabanus', 'Titus', 'Gelasius',
           'Athanasius', 'Dionysius', 'Cassianus', 'Anselmus', 'Haymo', 'Alcuinus', 'Graecus', 'Josephus',
           'Prosper', 'Fulgentius', 'Cyprianus', 'Petrus', 'Maximus', 'Hesychius', 'Didymus', 'Gregorius Nyssenus',
           'Ignatius', 'Leontius', 'Apollinarius', 'Hieronymus']
AUTOR_N = {L.normalizar(a): a for a in AUTORES}


def autor_de(p, frouxo=False):
    """o nome canônico se a palavra (sem pontuação) é um autor; nos nomes longos tolera os erros do OCR, que lê mal o
    versalete (no modo frouxo, mais erros, mas só em palavra com maiúscula inicial)"""
    n = L.normalizar(p['nucleo'])
    if n in AUTOR_N:
        return AUTOR_N[n]
    if len(n) >= 6 and p['nucleo'][:1].isupper():
        melhor = max(AUTOR_N, key=lambda a: difflib.SequenceMatcher(None, a, n).ratio())
        r = difflib.SequenceMatcher(None, melhor, n).ratio()
        if len(melhor) >= 7 and (r >= 0.75 or (frouxo and r >= 0.6)):
            return AUTOR_N[melhor]
    return None


# ---------- execução ----------

def preparar(imagens=IMAGENS):
    """as quatro leituras prontas para a votação, e o léxico"""
    base = L.parma_tesseract(imagens)
    outras = {k: L.ocr_archive(k) for k in ('parma-archive', 'vives', 'turim')}
    lex, freq = lexico({'parma-tesseract': base, **outras})
    base = L.tirar_aspas_de_linha(L.reunir_fragmentos(base, lex))
    outras = {k: L.tirar_aspas_de_linha(L.reunir_fragmentos(v, lex)) for k, v in outras.items()}
    return base, outras, lex, freq


# ---------- nomes em versalete ----------
# O OCR novo lê mal os nomes dos autores, que Parma imprime em versalete: HIERONYMUS sai «HignoNvwus»,
# CHRYSOSTOMUS «Cunvsosrowus», THEOPHYLACTUS «Tugopuvracrus», BEDA «Brpa», AUGUSTINUS «Avcusriwes». As trocas
# são sempre as mesmas; uma distância de edição em que elas custam pouco reconhece o nome.
TROCAS = {('u', 'h'), ('n', 'r'), ('v', 'y'), ('w', 'm'), ('r', 't'), ('r', 'l'), ('g', 'e'), ('z', 'e'),
          ('r', 'e'), ('p', 'd'), ('4', 'a'), ('à', 'a'), ('é', 'd'), ('c', 'g'), ('v', 'u'), ('w', 'n'), ('e', 'u'),
          ('c', 'o'), ('i', 'l'), ('l', 'i'), ('y', 'u'), ('m', 'h'), ('a', 'r'), ('o', 'd'), ('s', 'a'),
          ('c', 'e'), ('e', 'c'), ('t', 'l'), ('l', 't'), ('n', 'u'), ('u', 'n'), ('o', 'e'), ('l', 'h'),
          ('w', 'h'), ('[', 'h'), ('1', 'i'), ('i', 't'), ('k', 'r'), ('x', 'y'), ('o', 'a'), ('g', 'o'),
          ('g', 'r'), ('s', 'n'), ('u', 'm'), ('n', 'm'), ('i', 'u'), ('c', 'u'), ('s', 'r'), ('m', 'u')}


def distancia_versalete(lido, nome):
    a, b = lido.lower(), nome.lower()
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        ant, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            x = a[i - 1]
            custo = 0 if x == b[j - 1] else (0.25 if (x, b[j - 1]) in TROCAS else 1)
            ant, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, ant + custo)
    return d[len(b)]


NOMES_VERSALETE = sorted({a for a in AUTORES if ' ' not in a})


def autor_versalete(nucleo):
    """o autor cujo nome o OCR deformou desta maneira, ou None"""
    w = re.sub(r'[^A-Za-zàé0-9\[]', '', nucleo)
    if len(w) < 3 or not (w[0].isupper() or w[0] in 'l1[') or w.lower() in ('leonem', 'initium'):
        return None
    melhor, dist = None, 99
    for a in NOMES_VERSALETE:
        if abs(len(a) - len(w)) > 3:
            continue
        x = distancia_versalete(w, a)
        if x < dist:
            melhor, dist = a, x
    if melhor and dist <= max(0.75, 0.3 * len(melhor)) and w[0].lower() in (melhor[0].lower(), 'l', '1', '[', 'w'):
        return melhor
    if len(w) > 4 and w[-1].isupper():
        return autor_versalete(w[:-1])  # «BrpaA»: uma letra a mais no fim
    return None


def nomes_deformados(lex, freq):
    """formas do léxico que são só o nome de um autor deformado pelo OCR em Vivès e Turim (como «Beua»): raras, fora
    da Vulgata, a uma troca do nome"""
    fora = set()
    for w in lex:
        if freq[w] >= 30 or len(w) < 3:
            continue
        for a in NOMES_VERSALETE:
            na = L.normalizar(a)
            if w != na and abs(len(w) - len(na)) <= 1 and distancia_versalete(w, na) <= (0.5 if len(na) <= 5 else 1):
                fora.add(w)
    return fora
