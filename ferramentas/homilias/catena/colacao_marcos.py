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

Depois da divisão, as correções de revisao/segmentacao.json (tarefa 1-05, depois do encerramento da Etapa 1) são
aplicadas ao texto de cada capítulo, antes de gravá-lo: trechos que a ferramenta não abriu (nome de autor sem fim de
frase antes), ligações que são continuação do trecho anterior, palavras perdidas na fronteira de dois blocos e uma
indicação que ficou no texto. Cada «antes» tem de estar uma vez só no capítulo.
Depois delas, as de revisao/palavras-repostas.json (tarefa 1-06): palavras que o OCR novo de Parma colou à
pontuação ou partiu no fim da linha e que a votação deixou cair; cada uma foi vista na imagem de Parma.

Uso:
  python3 colacao_marcos.py gerar          # gera latim/mcNN.txt, revisao/duvidas.json e revisao/colacao.json
  python3 colacao_marcos.py recortes CAP   # monta as imagens das dúvidas do capítulo CAP (no cache)

João (colacao_joao.py, com os dados de livros.py): três leituras, sem Turim. As regras são as mesmas, com duas
mudanças, porque as duas leituras de Parma são da mesma edição e a concordância delas não decide sozinha contra Vivès:
- as duas leituras de Parma contra Vivès, as três palavras latinas conhecidas e diferentes: vai para a imagem de
  Parma (motivo «Parma e Vivès diferem»);
- as duas leituras de Parma iguais numa forma desconhecida, e Vivès numa conhecida: vale Vivès, como o erro comum
  dos dois OCRs de Parma em Marcos, e a posição vai para a imagem.
O léxico, em João, sai dos volumes de Vivès (tomos 16 e 17) e de Turim (volume 1, de Mateus e Marcos), mais a
Vulgata de João.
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
from livros import LIVRO

M = L.M
REV = os.path.join(M, 'revisao')
LAT = os.path.join(M, 'latim')
DECISOES = os.path.join(REV, 'decisoes.tsv')
IMAGENS = LIVRO['imagens']
# as outras edições, fora Parma: Vivès e Turim em Marcos; só Vivès em João
OUTRAS = LIVRO['outras_edicoes']
TRES_LEITURAS = OUTRAS == ('vives',)
# as imagens que entram na colação: em João, do título (sem o verso em branco antes dele) ao fim do capítulo 21
IMAGENS_DA_COLACAO = range(LIVRO['primeira_imagem'] or IMAGENS.start,
                           LIVRO['ultima_imagem'] + 1 if TRES_LEITURAS else IMAGENS.stop)
LIXO = {'el', 'esl', 'ul', 'ct', 'cnim', 'aulem', 'uon', 'nou', 'iu', 'ia', 'hoe', 'eum_', 'csl', 'eap', 'vcl', 'mare_',
        # erros de OCR que se repetem nos volumes de Vivès e Turim e por isso pareciam palavras («hie» por «hic»,
        # «antem» por «autem», «qnod» por «quod»...): conferidos um a um na lista das formas a uma troca de letra
        # de uma forma muito mais frequente, deixadas de fora as que são palavras latinas (vivum, nolo, pius...)
        'ui', 'hie', 'ai', 'au', 'ca', 'sie', 'ili', 'antem', 'nt', 'cos', 'ci', 'ie', 'corum', 'cx', 'ete', 'cius',
        'cam', 'il', 'nis', 'ila', 'le', 'lu', 'tn', 'oi', 'iua', 'sc', 'suut', 'ant', 'qni', 'quce', 'qnod', 'iliud',
        'lus', 'ol', 'ium', 'ins', 'propler', 'ilii', 'niam', 'sicul', 'lot', 'sicnt', 'lesus', 'ir', 'sul', 'maith',
        'll', 'iia', 'iilud', 'cr', 'omuia', 'fucrunt', 'lem', 'esi', 'uilium', 'lam', 'iilius', 'iil', 'xxuil', 'sil',
        'ula', 'lestis', 'uili', 'fict', 'inteiligendum', 'niui', 'ail', 'iile', 'nm', 'flunt'}
# lidas iguais pelos dois OCRs de Parma, vistas na conferência dos capítulos 0 e 1 («Ef» por «Et», «enm» por «eum»,
# «tune» por «tunc», «Haee» por «Haec»)
LIXO |= {'ef', 'enm', 'tune', 'haee'}
LIXO_N = {L.normalizar(w) for w in LIXO} - {'eum', 'mare'}
# as trocas de letra mais comuns dos OCRs nesta letra (c/e, n/u, f/t, l/t, h/b, m/n...)
TROCAS = {('c', 'e'), ('n', 'u'), ('f', 't'), ('l', 't'), ('i', 'l'), ('h', 'b'), ('a', 'e'), ('o', 'e'), ('n', 'r'),
          ('m', 'n'), ('c', 'o'), ('f', 's'), ('i', 't')}


def a_uma_troca(a, b):
    """a e b têm o mesmo tamanho e diferem só em uma ou duas letras, por trocas comuns dos OCRs"""
    if len(a) != len(b) or a.replace('ae', 'e') == b.replace('ae', 'e'):
        return False
    d = [(x, y) for x, y in zip(a, b) if x != y]
    return 1 <= len(d) <= 2 and all((x, y) in TROCAS or (y, x) in TROCAS for x, y in d)
ARCHIVE_VOLUMES = {k: a['id'] for k, a in LIVRO['archive'].items()}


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
                elif tag == 'replace' and len([x for x in sa[i1:i2] if x]) == len([x for x in sb[j1:j2] if x]):
                    # tamanhos diferentes só por sinais soltos («|», «^»): casa as palavras, uma a uma
                    ia = [ii for ii in range(i1, i2) if sa[ii]]
                    ib = [j for j in range(j1, j2) if sb[j]]
                    for ii, j in zip(ia, ib):
                        mapa[a0 + 1 + ii] = b0 + 1 + j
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


LEX_FRACO = set()
# João: as formas que valem como palavra latina de Vivès contra Parma (da Vulgata, ou lidas também pelos dois OCRs de
# Parma) e os trigramas da Vulgata inteira (palavras normalizadas), para a palavra que só o OCR novo leu
SEGURAS = set()
TRIGRAMAS_DA_VULGATA = set()
GRAFIAS = {}  # forma normalizada -> Counter das grafias (minúsculas) em Vivès e Turim


def volumes_do_lexico():
    """os dois grupos de volumes do léxico (livros.py), com o texto inteiro de cada volume; em Marcos, Vivès (tomo 16)
    e Turim (volume 1); em João, Vivès (tomos 16 e 17) e Turim (volume 1)"""
    grupos = []
    for ids in LIVRO['lexico']:
        textos = []
        for ident in ids:
            arq = os.path.join(L.CACHE, ident + '_djvu.txt')
            if not os.path.exists(arq):
                import fontes_marcos
                fontes_marcos.baixar_ocr(ident)
            with open(arq, encoding='utf-8') as f:
                textos.append(f.read())
        grupos.append(textos)
    return grupos


def lexico(leituras):
    """formas que aparecem ao menos duas vezes nos volumes de Vivès e ao menos duas no de Turim (outras edições, outros
    OCRs: os erros de leitura de Parma, que os dois OCRs de Parma repetem, não entram), mais as da Vulgata do livro"""
    conts = {}
    grupos = volumes_do_lexico()
    for chave, textos in zip(('vives', 'turim'), grupos):
        conts[chave] = collections.Counter()
        for t in textos:
            t = re.sub(r'-\s*\n\s*', '', t)
            conts[chave].update(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', t))
    lex = {w for w, c in conts['vives'].items() if c >= 2 and conts['turim'][w] >= 2}
    freq = collections.Counter()
    for c in conts.values():
        freq.update(c)
    novo = None
    if TRES_LEITURAS:
        # João: o volume de Turim não tem João, e as palavras próprias de João (nomes, termos raros) não estariam no
        # léxico. Entram também as formas que aparecem ao menos duas vezes nos volumes de Vivès e ao menos duas no OCR
        # novo de Parma, feito com outro programa (Tesseract): os erros de leitura de um não se repetem no outro
        novo = collections.Counter()
        pasta = os.path.join(L.F, 'parma-tesseract')
        for arq in sorted(os.listdir(pasta)):
            with open(os.path.join(pasta, arq), encoding='utf-8') as f:
                t = re.sub(r'-\s*\n\s*', '', f.read())
            novo.update(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', t))
        # e as formas da Vulgata inteira (texto limpo, sem erros de OCR)
        vulg = [L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', L.vulgata_inteira()[1])]
        base = lex | set(vulg)
        # mas não as que ficam a uma troca de OCR de palavra do léxico de base muito mais frequente: são erros que os
        # dois programas repetem («scd», «autcm», «cst», «eral»)
        lex |= {w for w, c in conts['vives'].items() if c >= 2 and novo[w] >= 2 and
                (w in base or not any(v in base and conts['vives'][v] + novo[v] > 3 * (c + novo[w])
                                      for v in vizinhos_de_ocr(w)))}
        lex.update(vulg)
        # e, fora da Vulgata, as formas a uma troca de OCR de palavra vinte vezes mais frequente: erros que os OCRs de
        # Vivès e de Turim também repetem («autein», «boc», «dietum», «nibil»; «ah» por «ab»), que vão à imagem
        vs = set(vulg)
        lex -= {w for w in lex - vs if len(w) >= 2 and
                any(v in lex and freq[v] > 20 * max(freq[w], 1) for v in vizinhos_de_ocr(w))}
        arquivo = collections.Counter()
        with open(os.path.join(L.F, 'parma-archive.txt'), encoding='utf-8') as f:
            arquivo.update(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', re.sub(r'-\s*\n\s*', '', f.read())))
        SEGURAS.clear()
        SEGURAS.update(set(vulg) | {w for w in lex if arquivo[w] >= 1 and novo[w] >= 1})
        TRIGRAMAS_DA_VULGATA.clear()
        TRIGRAMAS_DA_VULGATA.update(zip(vulg, vulg[1:], vulg[2:]))
    lex -= nomes_deformados(lex, freq)
    lex.update(L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', L.vulgata()[1]))
    # as formas que aparecem ao menos uma vez em cada um dos dois volumes (impressões e OCRs diferentes): servem só
    # para escolher, dentro de um grupo já vencedor, a grafia quando nenhuma é palavra conhecida («accedimus» de
    # Vivès contra «aceedimus», o mesmo erro dos dois OCRs de Parma)
    fraco = {w for w, c in conts['vives'].items() if conts['turim'][w] >= 1 or (novo is not None and novo[w] >= 1)}
    GRAFIAS.clear()
    for textos in grupos:
        for t in textos:
            t = re.sub(r'-\s*\n\s*', '', t)
            for w in re.findall(r'[A-Za-zæœÆŒ]+', t):
                w = w.lower().replace('æ', 'ae').replace('œ', 'oe')
                GRAFIAS.setdefault(L.normalizar(w), collections.Counter())[w] += 1
    LEX_FRACO.clear()
    # «eum» fica no léxico (fora dele, o «cum» que um OCR lê no lugar ganhava a votação); «mare» fica fora, para
    # que «Marc.» das indicações vença o «Mare.» do OCR novo: o «mare» minúsculo volta depois da votação
    LEX_FRACO.update(fraco - nomes_deformados(fraco, freq) - LIXO_N - {'mare'})
    return lex - LIXO_N - {'mare'}, freq


def baixa(w):
    return w.lower().replace('æ', 'ae').replace('œ', 'oe')


def conhecida(p, lex):
    if p['n'].isdigit() or p['n'] in lex:
        return True
    # João: a palavra com a enclítica («praedicationemque», «estne»), quando a palavra sem ela é conhecida
    return TRES_LEITURAS and any(p['n'].endswith(e) and len(p['n']) - len(e) >= 3 and p['n'][:-len(e)] in lex
                                 for e in ('que', 'ne', 'ue'))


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


def chave_crua(p):
    """a mesma troca de letras feita antes de juntar os ditongos: «hoe» (o «hoc» mal lido) se normaliza «he» e não
    cai com «hoc» na chave solta; aqui cai"""
    s = re.sub(r'[^a-z0-9]', '', p['txt'].lower().replace('æ', 'ae').replace('œ', 'oe'))
    return s.replace('rn', 'm').replace('j', 'i').replace('v', 'u').translate(SOLTA)


def chave_turim(p):
    """o OCR de Turim lê o E maiúsculo como H («Ht», «Hvangeliste»): a chave crua com o H inicial trocado"""
    return chave_crua(dict(p, txt=re.sub(r'^(\W*)H', r'\1E', p['txt'])))


def agrupar(leit):
    """as leituras da posição em grupos: juntas as que têm a mesma chave solta ou a mesma chave crua"""
    ks = list(leit)
    solta = {k: chave_solta(leit[k]) for k in ks}
    crua = {k: chave_crua(leit[k]) for k in ks}
    turim = chave_turim(leit['turim']) if 'turim' in leit and re.match(r'\W*H', leit['turim']['txt']) else None
    pai = {k: k for k in ks}

    def raiz(k):
        while pai[k] != k:
            k = pai[k]
        return k
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            nomes = solta[a].startswith('@') or solta[b].startswith('@')
            if solta[a] == solta[b] or (not nomes and (crua[a] == crua[b] or
                                                       (turim and b == 'turim' and crua[a] == turim))):
                pai[raiz(b)] = raiz(a)
    grupos = collections.defaultdict(list)
    for k in ks:
        grupos[solta[raiz(k)]].append(k)
    return grupos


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
    """os sinais antes e depois do núcleo da palavra; numa palavra só de sinais («).», «(»), os de abrir vão antes
    e os de fechar depois"""
    m = re.match(r'^(\W*)(.*?)(\W*)$', txt)
    if not m.group(2):
        return ''.join(c for c in txt if c in ANTES), ''.join(c for c in txt if c in DEPOIS)
    a = ''.join(c for c in m.group(1) if c in ANTES)
    d = ''.join(c for c in m.group(3) if c in DEPOIS)
    return a, d


SINAIS_TROCADOS = set('.,;:!')  # o «?» fica: o OCR não o inventa


def com_pontuacao(forma, modelo, outros=None):
    """a forma escolhida com a pontuação do modelo (a palavra da base), só com sinais de verdade; se o modelo não traz
    sinal depois da palavra e duas das outras leituras trazem o mesmo, vale esse. O OCR novo de Parma põe pontos e
    vírgulas que não há (manchas do papel) e troca vírgula e ponto: quando o OCR do archive.org de Parma (a mesma
    impressão) e mais uma leitura trazem outro desses sinais depois da palavra, ou nenhum, vale o deles (outros: as
    leituras da posição, por testemunha)"""
    a, d = pontuacao(modelo['txt'])
    if outros:
        sinais = {k: pontuacao(q['txt'])[1] for k, q in outros.items() if q is not modelo}
        if not d:
            c = collections.Counter(sinais.values())
            if c:
                sinal, n = c.most_common(1)[0]
                if sinal and n >= 2:
                    d = sinal
        elif set(d) <= SINAIS_TROCADOS:
            q1 = outros.get('parma-archive')
            s1 = sinais.get('parma-archive')
            if s1 is not None and s1 != d and set(s1) <= SINAIS_TROCADOS and \
                    any(v == s1 for k, v in sinais.items() if k != 'parma-archive'):
                d = s1
    if outros and ('[' in a + d or ']' in a + d) and not any('[' in q['txt'] or ']' in q['txt']
                                                           for q in outros.values() if q is not modelo):
        a, d = a.replace('[', ''), d.replace(']', '')  # colchete que só o OCR novo vê: mancha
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
        if so_numeros:
            for k, q in leit.items():
                grupos['#' + nums[k]].append(k)
        else:
            grupos.update(agrupar(leit))
        orden = sorted(grupos.items(), key=lambda kv: -len(kv[1]))
        regra, escolha = None, None
        motivo_duvida = None
        dec = decisoes.get(chave_de(p))
        # o nome do autor: uma das leituras o traz exato, ou a base o traz deformado pelo versalete
        fortes = {a for q in leit.values() for a in [autor_de(q)] if a and q['n'] == L.normalizar(a)}
        if fortes:
            # não vale contra duas leituras que concordam numa palavra conhecida que não é nome («Solus» em Parma e
            # Turim, «Chrysostomus» só em Vivès, que acrescenta o nome)
            com_nome = sum(len(ks) for g, ks in grupos.items() if g.startswith('@'))
            fora = [g for g, ks in grupos.items() if not g.startswith('@') and len(ks) >= 2 and
                    (any(conhecida(leit[k], lex) for k in ks) or len(ks) > com_nome)]
            if fora:
                fortes = set()
        vizinhas = (base[i - 1] if i > 0 else None, base[i + 1] if i + 1 < len(base) else None)
        if not fortes and not any(conhecida(q, lex) for q in leit.values()):
            a = autor_versalete(p['nucleo'])
            if a and pode_ser_autor(p, a, *vizinhas):
                fortes = {a}
        if dec:
            # a decisão tomada na imagem: «∅» tira a palavra, «=» fica a leitura da base como está, «=texto» vale
            # exatamente como escrito, uma leitura com sinais ou espaços também, uma palavra só recebe a pontuação da
            # base
            regra = 'decisao'
            lei = dec['leitura']
            if lei == '∅':
                escolha = ''
            elif lei == '=':
                escolha = p['txt']
            elif lei.startswith('='):
                escolha = lei[1:]
            elif re.search(r'[^A-Za-zÀ-ÿæœÆŒ0-9]', lei):
                escolha = lei
            else:
                escolha = com_pontuacao(lei, p, leit)
                # a palavra decidida porque o OCR novo a leu mal: o sinal que ele vê no começo («(ilii», ««b») ou um
                # «)», «?», «!» no fim («ips)», «s?») costuma ser uma letra mal lida; só fica se outra leitura o traz
                a, d = pontuacao(escolha)
                outros_a = {pontuacao(q['txt'])[0] for q in leit.values() if q is not p}
                outros_d = ''.join(pontuacao(q['txt'])[1] for q in leit.values() if q is not p)
                if a and a not in outros_a:
                    a = ''
                d = ''.join(c for c in d if c in '.,;:' or c in outros_d)
                escolha = a + lei + d
        elif not p['nucleo']:
            a, d = pontuacao(p['txt'])
            # o sinal solto da base contra o das outras: o que outra leitura traz solta no mesmo lugar, ou colado à
            # palavra anterior (Turim lê «Pharisaei).» onde o OCR novo de Parma lê «».»); dois iguais vencem
            outros = collections.Counter()
            for k in nomes:
                q = leit.get(k)
                if q is not None and not q['nucleo']:
                    outros[pontuacao(q['txt'])[1]] += 1
                elif i > 0 and mapas[k][0].get(i - 1) is not None:
                    outros[pontuacao(outras[k][mapas[k][0][i - 1]]['txt'])[1]] += 1
            sinal, n = (outros.most_common(1)[0] if outros else ('', 0))
            if d and sinal and n >= 2 and sinal != d and ('»' in d) != ('»' in sinal):
                d = sinal
            regra, escolha = 'pontuacao', (a + d if p['txt'].strip() not in ('—', '-') else '')
        elif so_numeros and len(orden) > 1:
            pass  # números que divergem (o 3 de Parma sai 5 nos dois OCRs): sempre conferidos na imagem
        elif len(fortes) == 1 and not conhecida(p, lex) and (len(orden) > 1 or L.normalizar(p['nucleo']) !=
                                                               L.normalizar(next(iter(fortes)))):
            regra = 'autor'
            escolha = com_pontuacao(fortes.pop(), p)
        elif len(orden) == 1:
            regra = 'unanime' if len(leit) > 1 else 'so_a_base'
        elif TRES_LEITURAS and len(parma) == 2 and len(orden) == 2 and set(orden[0][1]) == set(parma) and \
                orden[1][1] == ['vives']:
            # João: as duas leituras de Parma (a mesma edição, dois programas de OCR) contra Vivès
            if any(conhecida(leit[k], lex) for k in parma):
                kp = next(k for k in ('parma-tesseract', 'parma-archive') if conhecida(leit[k], lex))
                if conhecida(leit['vives'], lex) and outra_palavra_de_vives(leit[kp], leit['vives']):
                    motivo_duvida = 'Parma e Vivès diferem'  # duas palavras latinas: decide a imagem de Parma
                elif conhecida(leit['vives'], lex) and leit['vives']['n'] in SEGURAS and \
                        freq[leit['vives']['n']] > 3 * freq[leit[kp]['n']] and \
                        not re.search(r'[^\w.,;:()]', leit['vives']['txt']) and \
                        leve(leit[kp]['nucleo']).replace('ae', 'a') != leve(leit['vives']['nucleo']) and \
                        explicada_por_ocr(leve(leit[kp]['nucleo']), leve(leit['vives']['nucleo'])):
                    # (não o «æ» de Vivès lido «a^», «a?», «a»»: «gratiae» contra «gratia^»)
                    # a troca de OCR pode ser dos dois OCRs de Parma (a mesma imagem, a mesma letra): quando a forma de
                    # Vivès é muito mais frequente («ab» contra o «ah» de Parma), a imagem decide
                    motivo_duvida = 'Parma lê palavra rara onde Vivès lê a comum'
                else:
                    regra = 'maioria'
            elif conhecida(leit['vives'], lex):
                orden = [orden[1], orden[0]]  # o mesmo erro nos dois OCRs de Parma: vale Vivès, e vai à imagem
                regra = 'erro_comum_de_parma'
            else:
                regra = 'maioria'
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
            if len(validos) == 1 and len(validos[0][1]) == 1:
                # uma leitura só, que não se parece com nenhuma das outras («num» de Vivès, desalinhado, contra
                # «intantum»): fica para a imagem
                q = leit[validos[0][1][0]]
                if max((difflib.SequenceMatcher(None, q['n'], leit[k]['n']).ratio() for k in leit
                        if k not in validos[0][1]), default=1) < (0.5 if TRES_LEITURAS else 0.7):
                    validos = []
            if len(validos) == 1:
                orden = [validos[0]] + [g for g in orden if g is not validos[0]]
                regra = 'lexico'
        forma = None
        if escolha is None and regra is not None:
            forma = grafia(orden[0][1], leit, lex, freq)
            if forma is not None and forma.get('consenso'):
                est['consenso_de_letras'] += 1
            if forma is None and regra == 'so_a_base':
                forma = p
            if forma is None:
                regra = None
        if regra is None and TRES_LEITURAS and not motivo_duvida and len(leit) == 3 and not so_numeros:
            ordem = ['parma-tesseract', 'parma-archive', 'vives']
            r = consenso_de_tres([leit[k]['nucleo'] for k in ordem]) if set(leit) == set(ordem) else None
            if r and (L.normalizar(r) in lex or not any(conhecida(q, lex) for q in leit.values())):
                regra = 'consenso_de_letras'
                forma = dict(p, nucleo=r, n=L.normalizar(r))
                est['consenso_das_tres'] += 1
        if regra is None and TRES_LEITURAS and not motivo_duvida and len(leit) >= 2 and not so_numeros:
            # João: uma das leituras é forma muito mais frequente (vinte vezes ou mais) nos volumes do léxico, e as
            # outras diferem dela só por trocas de OCR («Joannes» contra «Joanues» e «Joaniies»)
            fs = sorted(((freq[q['n']], k) for k, q in leit.items()), reverse=True)
            k0 = fs[0][1]
            if fs[0][0] >= 20 and conhecida(leit[k0], lex) and \
                    all(f * 20 <= fs[0][0] and explicada_por_ocr(leit[k0]['n'], leit[k]['n']) for f, k in fs[1:]):
                orden = [g for g in orden if k0 in g[1]] + [g for g in orden if k0 not in g[1]]
                regra = 'frequencia'
                forma = grafia(orden[0][1], leit, lex, freq) or leit[k0]
        if regra is None:
            regra = 'duvida'
            duvidas.append({'chave': chave_de(p), 'img': p['img'], 'caixa': p['caixa'], 'pos': len(texto),
                            'leituras': {k: q['txt'] for k, q in leit.items()}})
            if motivo_duvida:
                duvidas[-1].update(motivo=motivo_duvida, proposta=p['txt'])
            forma = p
        if escolha is None:
            if forma is not p and forma is not leit.get('parma-archive'):
                forma = grafia_usual(forma)
            escolha = com_pontuacao(forma, p, leit)
        if regra in ('maioria', 'parma_no_empate', 'lexico', 'erro_comum_de_parma') and len(orden) > 1:
            # o que as outras edições trazem de diferente, fora os erros de OCR, fica registrado
            for g in orden[1:]:
                ks = [k for k in g[1] if k in OUTRAS]
                if ks and all(conhecida(leit[k], lex) for k in ks) and len(ks) == len(g[1]) and \
                        (len(ks) == len(OUTRAS) or regra == 'parma_no_empate'):
                    variantes.append({'chave': chave_de(p), 'texto': L.nucleo(escolha),
                                      'outras': {k: leit[k]['txt'] for k in ks}, 'regra': regra})
        if regra not in ('autor', 'decisao', 'pontuacao') and L.nucleo(escolha)[:1].isupper() and \
                L.normalizar(L.nucleo(escolha)) not in lex:
            a = autor_versalete(L.nucleo(escolha)) or autor_versalete(p['nucleo'])
            if a and L.normalizar(a) != L.normalizar(L.nucleo(escolha)) and pode_ser_autor(p, a, *vizinhas) and \
                    pode_ser_autor({'nucleo': L.nucleo(escolha), 'txt': escolha}, a, *vizinhas):
                if regra == 'duvida':
                    duvidas.pop()
                regra, escolha = 'autor', com_pontuacao(a, p, leit)
        est[regra] += 1
        # alguma das outras leituras fecha parêntese aqui (na palavra, ou num sinal solto logo depois)? Serve para
        # achar o fim da indicação da obra quando o OCR novo de Parma lê o «)» como «j», «J», «3»...
        fecha = any(')' in q['txt'] for k, q in leit.items() if k != 'parma-tesseract') or any(
            ')' in outras[k][j]['txt'] and not outras[k][j]['nucleo'] for k in nomes for j in mapas[k][1].get(i + 1, [])[:2])
        texto.append({'txt': escolha, 'nucleo': L.nucleo(escolha), 'img': p['img'], 'caixa': p['caixa'], 'fecha': fecha,
                      'outras_leituras': [q['txt'] for k, q in leit.items() if k != 'parma-tesseract'],
                      'linha': p['linha'], 'regra': regra, 'inicio_de_linha': p.get('inicio_de_linha'),
                      'titulo': p.get('titulo'), 'chave': chave_de(p), 'recuo': p.get('recuo', 0), 'bruto': p['txt'],
                      'alinh': {k: mapas[k][0][i] for k in nomes if i in mapas[k][0]},
                      'altura': p.get('altura')})
    # o ponto seguido de minúscula é vírgula mal lida, quando outra leitura traz vírgula ali (e a palavra não é
    # abreviatura: «cap.», «lib.», «Matth.», «par.», «aliq.», «paul.» de «par. ante med.», «aliq. ante medium», «paul. ante medium»...)
    for k, t in enumerate(texto[:-1]):
        if t['regra'] not in ('decisao', 'pontuacao') and t['txt'].endswith('.') and not t['txt'].endswith('..') and \
                texto[k + 1]['nucleo'][:1].islower() and L.normalizar(t['nucleo']) in lex and \
                not ABREVIATURA.match(t['txt']) and \
                any(v.endswith(',') for v in t.get('outras_leituras', ())):
            t['txt'] = t['txt'][:-1] + ','
            est['virgula'] += 1
        elif t['regra'] != 'decisao' and re.fullmatch(r'[A-Za-z]+,', t['txt']) and \
                L.normalizar(t['nucleo']) in ABREV_COM_PONTO and \
                any(L.nucleo(v) and v.rstrip(')').endswith('.') for v in t.get('outras_leituras', ())):
            t['txt'] = t['txt'][:-1] + '.'  # «Marc, 1» é «Marc. 1»: a abreviatura leva ponto
            est['ponto_da_abreviatura'] += 1
        elif t['regra'] not in ('decisao', 'pontuacao') and t['txt'].endswith('.') and \
                not t['txt'].endswith('..') and texto[k + 1]['nucleo'][:1].islower() and \
                L.normalizar(t['nucleo']) in lex and not ABREVIATURA.match(t['txt']) and \
                len(t.get('outras_leituras', ())) >= 2 and not any(v.rstrip(')»').endswith(('.', ':', ';'))
                                                                   for v in t['outras_leituras']):
            t['txt'] = t['txt'][:-1]  # ponto que só o OCR novo vê, antes de minúscula: mancha
            est['ponto_tirado'] += 1
    # a maiúscula no meio de uma palavra minúscula («diXit», «sanCti») é erro de leitura, quando a palavra em
    # minúsculas é conhecida; as outras («viaEt») vão para a conferência
    for t in texto:
        if t['regra'] != 'decisao' and re.match(r'^\W*[a-zà-ÿ]', t['txt']) and re.search(r'[a-zà-ÿ][A-Z]', t['nucleo']) \
                and L.normalizar(t['nucleo'].lower()) in lex:
            t['txt'], t['nucleo'] = t['txt'].lower(), t['nucleo'].lower()
            est['caixa_no_meio'] += 1
    # o fecho repetido: a palavra recebeu o «).» das outras leituras e o OCR novo leu o mesmo «).» à parte
    # («Capharnaum). ).»)
    for k, t in enumerate(texto):
        if k and t['regra'] == 'pontuacao' and re.fullmatch(r'\)[.,;:]*', t['txt']) and \
                re.search(r'\)[.,;:]*$', texto[k - 1]['txt']) and texto[k - 1]['nucleo']:
            t['txt'] = ''
            est['fecho_repetido'] += 1
    # «mare» e «Marc.»: os OCRs trocam o «c» e o «e»; a minúscula é o mar («ad mare»), a maiúscula seguida de número
    # ou com ponto é o Evangelho de Marcos nas indicações
    for k, t in enumerate(texto):
        if t['regra'] == 'decisao' or L.normalizar(t['nucleo']) not in ('mare', 'marc'):
            continue
        seguinte = texto[k + 1]['txt'] if k + 1 < len(texto) else ''
        if t['nucleo'][:1].islower():
            forma = 'mare'
        elif re.search(r'[\.,]\W*$', t['txt']) or re.match(r'\W*\d', seguinte):
            forma = 'Marc'
        else:
            continue
        if forma != t['nucleo']:
            t['txt'] = t['txt'].replace(t['nucleo'], forma, 1)
            t['nucleo'] = forma
            est['mare_marc'] += 1
    texto, tirados = tirar_sobras(texto, lex)
    texto, metades = tirar_metades(texto, lex)
    tirados += metades
    est['metade_tirada'] += len(metades)
    TIRADAS[:] = tirados
    est['tirada'] = len(tirados)
    # também vão para a conferência na imagem: a grafia tomada de Vivès ou Turim que não é palavra do léxico, nem é a
    # do OCR do archive.org de Parma, nem é a de Vivès e Turim juntos; e a palavra que não aparece em Vivès nem em
    # Turim (nem no léxico)
    ja = {d['chave'] for d in duvidas}
    # o número que nem Vivès nem Turim confirmam: os dois OCRs de Parma leem o 3 como 5 (às vezes como 9), e no empate
    # de dois contra dois Parma ganharia; todos vão para as folhas de números
    for pos, t in enumerate(texto):
        if t.get('regra') == 'decisao' or not t.get('chave') or t['chave'] in ja or not re.search(r'\d', t['txt']):
            continue
        al = t.get('alinh', {})
        if valor(t['txt']) in [valor(outras[k][al[k]]['txt']) for k in OUTRAS if k in al]:
            continue
        leituras = {'parma-tesseract': t['bruto']}
        leituras.update({k: outras[k][j]['txt'] for k, j in al.items()})
        duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos, 'leituras': leituras,
                        'proposta': t['txt'], 'motivo': 'número sem confirmação'})
        ja.add(t['chave'])
    # «cum» ou «eum»: os quatro OCRs trocam o «c» e o «e», e a votação não decide; com as duas formas entre as
    # leituras, vai à imagem
    for pos, t in enumerate(texto):
        if t.get('regra') == 'decisao' or not t.get('chave') or t['chave'] in ja or \
                L.normalizar(t['nucleo']) not in ('cum', 'eum'):
            continue
        al = t.get('alinh', {})
        leit = {k: outras[k][j]['txt'] for k, j in al.items()}
        formas = {L.normalizar(L.nucleo(v)) for v in list(leit.values()) + [t['bruto']]}
        # o OCR novo lê muitas vezes «eum» onde está «cum»: as outras três (ao menos duas) concordes decidem
        outras_formas = [L.normalizar(L.nucleo(v)) for v in leit.values()]
        outras_formas = [f for f in outras_formas if f in ('cum', 'eum')]
        concordes = len(outras_formas) >= 2 and len(set(outras_formas)) == 1 and \
            outras_formas[0] == L.normalizar(t['nucleo'])
        if {'cum', 'eum'} <= formas and not concordes:
            duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos,
                            'leituras': dict({'parma-tesseract': t['bruto']}, **leit), 'proposta': t['txt'],
                            'motivo': 'cum ou eum'})
            ja.add(t['chave'])
    # a palavra que só o OCR novo leu, sem nenhuma outra leitura no lugar: sobra da margem («oom vm n»), metade de
    # palavra («Ve. Venisti») ou palavra que as outras perderam; todas vão à imagem
    vizinhas = {}
    if TRES_LEITURAS:
        # João: o bloco do Evangelho que os OCRs do archive.org não leram (a imagem 314): a palavra que só o OCR novo
        # leu vale quando, com as duas vizinhas, forma três palavras seguidas da Vulgata («quando neque in»); a que não
        # forma (um erro de leitura, «hoe» por «hoc», ou o texto de Parma diferente da Vulgata) vai à imagem
        pal = [k for k, t in enumerate(texto) if re.search(r'[A-Za-z]', t.get('nucleo') or '')]
        ns = [L.normalizar(texto[k]['nucleo']) for k in pal]
        for i, k in enumerate(pal):
            vizinhas[k] = any(tuple(ns[j:j + 3]) in TRIGRAMAS_DA_VULGATA for j in range(max(0, i - 2), i + 1)
                              if j + 3 <= len(ns))
    for pos, t in enumerate(texto):
        if t.get('regra') != 'so_a_base' or t.get('titulo') or not t.get('chave') or t['chave'] in ja:
            continue
        if vizinhas.get(pos):
            texto[pos] = dict(t, regra='vulgata')
            continue
        duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos,
                        'leituras': {'parma-tesseract': t['bruto']}, 'proposta': t['txt'],
                        'motivo': 'só no OCR novo'})
        ja.add(t['chave'])
    # o sinal estranho do OCR novo («&», «|», «///», «€») onde duas outras leituras trazem palavra ou número: o OCR
    # leu mal uma palavra curta («4», «Et»), e a regra do sinal solto a apagaria
    for pos, t in enumerate(texto):
        if t.get('regra') != 'pontuacao' or not t.get('chave') or t['chave'] in ja or \
                not re.search(r'[^\s.,;:?!()«»\'"—-]', t['bruto']):
            continue
        al = t.get('alinh', {})
        leit = {k: outras[k][j]['txt'] for k, j in al.items()}
        if sum(1 for v in leit.values() if re.search(r'[A-Za-z0-9]', v)) < 2:
            continue
        duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos,
                        'leituras': dict({'parma-tesseract': t['bruto']}, **leit), 'proposta': None,
                        'motivo': 'sinal do OCR no lugar de palavra'})
        ja.add(t['chave'])
    for pos, t in enumerate(texto):
        if t.get('regra') in ('pontuacao', 'decisao', 'autor', 'acrescentada') or not t['nucleo'] or \
                t.get('titulo') or t['chave'] in ja or re.fullmatch(r'\d+', t['nucleo']):
            continue
        n = L.normalizar(t['nucleo'])
        al = t.get('alinh', {})
        p1 = outras['parma-archive'][al['parma-archive']]['n'] if 'parma-archive' in al else None
        motivo = None
        vt = [outras[k][al[k]]['n'] for k in OUTRAS if k in al]
        if t.get('regra') == 'erro_comum_de_parma':
            # os dois OCRs de Parma trazem a mesma forma desconhecida, e Vivès e Turim outra: pode ser erro de leitura
            # comum aos dois, erro de impressão de Parma (que fica, D4) ou duas palavras que o OCR juntou («sua,et»),
            # das quais as outras edições só dão uma; vai sempre para a imagem
            motivo = 'mesma forma nos dois OCRs de Parma'
        elif n != L.normalizar(t['bruto']) and n != p1 and n not in lex and not (len(vt) == len(OUTRAS) and set(vt) == {n}):
            motivo = 'grafia de outra edição'
        elif n not in lex and n not in LEX_FRACO and n not in POUCO_CONHECIDAS and freq[n] == 0:
            motivo = 'palavra desconhecida'
        elif t.get('regra') in ('unanime', 'maioria', 'parma_no_empate') and n not in lex and \
                any(v in lex and a_uma_troca(n, v) for v in vt):
            motivo = 'erro dos dois OCRs de Parma?'
        elif TRES_LEITURAS and not conhecida({'n': n}, lex) and any(v in lex for v in vizinhos_de_ocr(n)):
            # João: fora do léxico e a uma troca de OCR de palavra conhecida («sieut», «dieitur», «graliae»): os OCRs
            # de Parma e o de Vivès erram muitas vezes do mesmo modo
            motivo = 'a uma troca de OCR de palavra conhecida'
        elif TRES_LEITURAS and not conhecida({'n': n}, lex) and \
                sum(1 for q in [L.normalizar(t['bruto'])] + [outras[k][j]['n'] for k, j in al.items()] if q == n) < 2:
            # João: fora do léxico, e menos de duas leituras trazem exatamente a forma escolhida («educalionem»,
            # consenso das letras de três leituras diferentes)
            motivo = 'palavra fora do léxico sem duas leituras iguais'
        elif re.match(r'^\W*J[bcdfghklmnpqrstvwxz]', t['txt']):
            motivo = 'J antes de consoante'
        elif re.match(r'^\W*[a-zà-ÿ]', t['txt']) and re.search(r'[a-zà-ÿ][A-Z]', t['nucleo']):
            motivo = 'maiúscula no meio da palavra'
        elif n in LIXO_N and not (t['txt'] == 'nov.' and pos > 0 and re.match(r'(?i)quaest', texto[pos - 1]['txt'])):
            motivo = 'forma de erro de OCR'  # «de Quaest. nov. et vet. testam.» é a obra de Agostinho
        if not motivo and re.search(r'[£¢§¥©®°±µ¶·¿×ßðøþ^]', t['bruto']) and n == L.normalizar(t['bruto']):
            motivo = 'sinal estranho no OCR'
        if not motivo and t['txt'].startswith('«') and not any('«' in v or '"' in v or '„' in v
                                                              for v in t.get('outras_leituras', ())):
            motivo = 'aspas só no OCR novo'
        if motivo:
            leituras = {'parma-tesseract': t['bruto']}
            leituras.update({k: outras[k][j]['txt'] for k, j in al.items()})
            duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos,
                            'leituras': leituras, 'proposta': t['txt'], 'motivo': motivo})
    prof = 0
    ja = {d['chave'] for d in duvidas}
    for pos, t in enumerate(texto):
        if t.get('titulo'):
            prof = 0
            continue
        prof += t['txt'].count('(') - t['txt'].count(')')
        if prof < 0:
            prof = 0
            if t.get('regra') not in ('decisao',) and t.get('chave') and t['chave'] not in ja:
                al = t.get('alinh', {})
                leituras = {'parma-tesseract': t['bruto']}
                leituras.update({k: outras[k][j]['txt'] for k, j in al.items()})
                duvidas.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'pos': pos,
                                'leituras': leituras, 'proposta': t['txt'], 'motivo': 'parêntese sem abertura'})
    duvidas = [d for d in duvidas if d['chave'] not in {t['chave'] for t in tirados}]
    duvidas.sort(key=lambda d: d['pos'])
    return texto, duvidas, variantes, est


ABREVIATURA = re.compile(r'^\W*(cap|lib|hom|homil|tract|serm|epist|Matth|Marc|Luc|Joan|Isa|Psal|Psalm|Gen|Exod|ult|circ|med|princ|prin|vers|ibid|art|quaest|qu|cons|Evang|Comm|Com|edit|tom|Ps|Rom|Cor|Corinth|Hebr|Ephes|Gal|Philip|Coloss|Thess|Tim|Tit|Apoc|Act|Reg|Paral|Prov|Eccle|Eccli|Cant|Sap|Jer|Ezech|Dan|Os|Joel|Mich|Zach|Malach|Mal|Hab|Num|Deut|Lev|Jud|Job|Bar|Tob|Mac|praef|Praefat|Prol|Glos|Comment|Commen|vet|veter|testam|ord|ordin|med|circ|cir|civ|civit|Trin|Mor|imperf|Hist|Quaest|nov|exempl|exemp|init|Eccl|Bedae|par|aliq|aliquant|paul|mul)\.', re.I)
# as abreviaturas das indicações de obra, que levam ponto e nunca vírgula (fora as que também são palavras: «par»,
# «prope»)
ABREV_COM_PONTO = {'comment', 'comm', 'commen', 'com', 'vet', 'veter', 'marc', 'mar', 'matth', 'luc', 'joan', 'cap',
                   'lib', 'hom', 'homil', 'quaest', 'evang', 'ord', 'ordin', 'princ', 'prin', 'med', 'circ', 'cir',
                   'testam', 'trin', 'civ', 'civit', 'tract', 'serm', 'epist', 'mor', 'ibid', 'ult', 'cons',
                   'imperf', 'init'}
TIRADAS = []  # as palavras que tirar_sobras tirou na última votação
POUCO_CONHECIDAS = {'eum', 'mare'}  # tiradas do léxico (LIXO) por serem leituras erradas de «cum» e «Marc.», mas palavras
RODAPE_SOBRA = re.compile(r'^(\(?\d{1,2}\)|A[lL]\.|\d{1,2})$')


def tirar_metades(texto, lex):
    """tira a segunda metade da palavra partida no fim da linha que ficou sozinha: o OCR de Parma leu mal o hífen
    («aufee» + «retur»), a votação pôs no lugar da primeira metade a palavra inteira de Vivès e Turim («auferetur»), e
    a segunda metade, no começo da linha seguinte, sobrou"""
    fora = []
    out = []
    for k, t in enumerate(texto):
        u = out[-1] if out else None
        if u is not None and t.get('regra') not in ('decisao',) and u.get('linha') != t.get('linha') and \
                u['img'] == t['img'] and len(t['nucleo']) >= 2 and t['nucleo'][0].islower():
            nu, nt = L.normalizar(u['nucleo']), L.normalizar(t['nucleo'])
            nb = L.normalizar(L.nucleo(u.get('bruto', '')))
            if nu.endswith(nt) and len(nu) > len(nt) + 1 and nb != nu and \
                    (nt not in lex or difflib.SequenceMatcher(None, nb + nt, nu).ratio() >= 0.85):
                fora.append(dict(t, tirada='metade de palavra partida'))
                # o sinal do fim da palavra é o que vem depois da segunda metade; o que a primeira trazia era o hífen
                # mal lido («discume»»)
                fim_t = re.search(r'[^\w]*$', t['txt']).group(0)
                corpo = re.sub(r'[^\w]+$', '', u['txt'])
                out[-1] = dict(u, txt=corpo + fim_t)
                continue
        out.append(t)
    return out, fora


def tirar_sobras(texto, lex):
    """tira, depois da votação, as linhas que só o OCR novo de Parma leu e que não são texto: os frisos e ornamentos
    lidos como letras («EHE CHO EC 60...») e as notas de rodapé dos editores que escaparam ao corte (no pé da página,
    começando por «(1)», «1)» ou «Al.»); devolve o texto e as palavras tiradas, para o registro"""
    linhas = collections.defaultdict(list)
    for k, t in enumerate(texto):
        linhas[(t['img'], t['linha'])].append(k)
    alturas = {}
    tirar = set()
    for (img, _), ks in linhas.items():
        ks = [k for k in ks if texto[k]['txt'].strip()]
        ts = [texto[k] for k in ks]
        if not ts:
            continue
        sos = [t for t in ts if t['regra'] == 'so_a_base']
        desconhecidas = [t for t in sos if L.normalizar(t['nucleo']) not in lex]
        palavras = [t for t in ts if L.nucleo(t['txt'])]
        longas = [t for t in palavras if len(t['nucleo']) >= 4 and L.normalizar(t['nucleo']) in lex]
        friso = (len(ts) >= 4 and len(desconhecidas) >= 0.7 * len(ts) and
                 sum(1 for t in desconhecidas if len(t['nucleo']) <= 4 or re.search(r'\d|[A-Z]{2}', t['nucleo']))
                 >= 0.6 * len(ts)) or \
            (len(palavras) >= 8 and sum(len(t['nucleo']) for t in palavras) <= 3 * len(palavras) and
             len(longas) <= 0.15 * len(palavras) and len(sos) >= 0.5 * len(palavras))
        if img not in alturas:
            da_pagina = [t['altura'] for t in texto if t['img'] == img and t.get('altura')]
            alturas[img] = (L.linhas_da_imagem(img)[1], sorted(da_pagina)[len(da_pagina) // 2] if da_pagina else 40)
        H, mediana = alturas[img]
        pe = ts[0]['caixa'][1] > 0.75 * H
        rodape = pe and ((bool(RODAPE_SOBRA.match(ts[0]['txt'].strip(','))) and len(sos) >= 0.5 * len(ts)) or
                         (len(ts) >= 5 and len(sos) >= 0.8 * len(ts) and (ts[0].get('altura') or 99) < 0.88 * mediana))
        if friso or rodape:
            tirar.update(ks)
            for k in ks:
                texto[k] = dict(texto[k], tirada='friso' if friso else 'rodapé')
    # o rodapé continua nas linhas seguintes da mesma coluna, até o fim da página
    for k in sorted(tirar):
        if texto[k].get('tirada') == 'rodapé':
            j = k + 1
            while j < len(texto) and texto[j]['img'] == texto[k]['img'] and texto[j]['regra'] == 'so_a_base' and \
                    j not in tirar:
                tirar.add(j); texto[j] = dict(texto[j], tirada='rodapé'); j += 1
    return [t for k, t in enumerate(texto) if k not in tirar], [texto[k] for k in sorted(tirar)]


def grafia(ks, leit, lex, freq):
    """a forma escrita, dentro do grupo vencedor: a das duas leituras de Parma, se coincidem e é palavra conhecida;
    senão a mais votada das conhecidas (no empate, a mais frequente em Vivès e Turim), escrita como Parma a escreve
    quando uma das leituras de Parma a traz; sem nenhuma conhecida, a mais votada das que aparecem nos dois volumes
    (LEX_FRACO); se a de Parma não aparece em Vivès nem em Turim, a que lá aparece; sem nenhuma destas, a que duas
    leituras trazem iguais"""
    formas = collections.defaultdict(list)
    for k in ks:
        formas[leit[k]['n']].append(k)
    if 'parma-tesseract' in ks and 'parma-archive' in ks:
        if leit['parma-tesseract']['n'] == leit['parma-archive']['n'] and conhecida(leit['parma-tesseract'], lex):
            return leit['parma-tesseract']
    boas = [(w, kk) for w, kk in formas.items() if w.isdigit() or w in lex]
    if not boas:
        boas = [(w, kk) for w, kk in formas.items() if w in LEX_FRACO]
    if not boas and all(freq[leit[k]['n']] == 0 for k in ks if k in ('parma-tesseract', 'parma-archive')):
        # a forma de Parma não aparece em Vivès nem em Turim: vale a que aparece lá também fora desta passagem
        # («accedimus» de Vivès contra «aceedimus», o mesmo «c» lido «e» nos dois OCRs de Parma)
        boas = [(w, kk) for w, kk in formas.items() if freq[w] > sum(1 for k in kk if k in OUTRAS)]
    if not boas:
        tops = sorted(formas.items(), key=lambda x: -len(x[1]))
        if len(tops) > 1 and len(tops[0][1]) == len(tops[1][1]):
            if TRES_LEITURAS:
                junta = consenso([leit[k] for k in ks])
                if junta:
                    return junta
            return None  # duas formas desconhecidas empatadas («seaturiebat» e «scaturiebat»): fica para a imagem
        w, kk = tops[0]
        return leit[ordem_de_grafia(kk)[0]] if len(kk) >= 2 else None
    boas.sort(key=lambda x: (-len(x[1]), -freq[x[0]]))
    return leit[ordem_de_grafia(boas[0][1])[0]]


ROMANO_VALIDO = re.compile(r'(?=[ivxlc])c{0,3}(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})')
# o sinal que não é letra nem pontuação, numa leitura («qua^», «|uod», «i?i»): erro de OCR
SINAL_DE_OCR = re.compile(r'[^A-Za-zÀ-ÿæœÆŒ0-9\s.,;:?!()\[\]«»—-]|[A-Za-z][?!][A-Za-z]')


def leve(s):
    """a forma para comparar duas leituras letra a letra: minúsculas, sem o que não é letra, j e v como i e u, os
    ditongos escritos por extenso"""
    s = s.lower().replace('æ', 'ae').replace('œ', 'oe')
    return re.sub(r'[^a-z]', '', s).replace('j', 'i').replace('v', 'u')


# as trocas que os OCRs fazem (formas normalizadas, minúsculas, sem ditongos): uma leitura de Vivès que difere da de
# Parma só por elas é erro de leitura, e não outra palavra («Fihus» por «Filius», «lioc» por «hoc», «iUe» por «ille»)
CONFUSOES = {frozenset(x) for x in [('h', 'li'), ('h', 'b'), ('h', 'l'), ('c', 'e'), ('e', 'o'), ('n', 'u'), ('u', 'ii'),
                                    ('n', 'ii'), ('i', 'l'), ('l', 't'), ('i', 't'), ('f', 't'), ('ll', 'u'), ('m', 'rn'),
                                    ('m', 'in'), ('in', 'iii'), ('in', 'hi'), ('in', 'm'), ('e', 's'), ('e', 'se'),
                                    ('e', 'ai'), ('u', 'ii'), ('ui', 'm'), ('c', 'o'), ('r', 'i'), ('b', 'li'),
                                    ('a', 's'), ('m', 'ni'), ('d', 'b'), ('li', 'u')]}


def vizinhos_de_ocr(w):
    """as formas que saem de w por uma troca de OCR (CONFUSOES), num lugar só"""
    for par in CONFUSOES:
        x, y = tuple(par)
        for de, para in ((x, y), (y, x)):
            i = w.find(de)
            while i >= 0:
                yield w[:i] + para + w[i + len(de):]
                i = w.find(de, i + 1)


def explicada_por_ocr(a, b):
    """True se as formas normalizadas a e b diferem só por trocas de CONFUSOES"""
    if a == b or frozenset((a, b)) in CONFUSOES:
        return True
    # o «æ» de Vivès que o OCR perde («qua» por «quae», «natura» por «naturae»)
    if b == a.replace('ae', 'a') or b == a.replace('oe', 'o') or a == b.replace('ae', 'a'):
        return True
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != 'equal' and frozenset((a[i1:i2], b[j1:j2])) not in CONFUSOES:
            return False
    return True


def outra_palavra_de_vives(pq, vq):
    """João: a leitura de Vivès vq é outra palavra latina, diferente da que os dois OCRs de Parma leem (pq)? Não, se
    traz sinal no meio («qua^»), se a forma não é segura (SEGURAS), se difere só por trocas de OCR, se é o mesmo número
    (o «14» de Parma e o «XIV» de Vivès) ou se é a abreviatura de Parma por extenso («tr.» e «tract.»)"""
    if numero(pq):
        return numero(vq) != numero(pq)  # o número de Parma, em algarismos, contra o de Vivès
    if re.search(r'\d', vq['txt']) or SINAL_DE_OCR.search(vq['txt']):
        return False
    a, b = leve(pq['nucleo']), leve(vq['nucleo'])
    if vq['n'] not in SEGURAS or explicada_por_ocr(a, b):
        return False
    if pq['txt'].rstrip().endswith('.') and b.startswith(a):
        return False
    return True


def consenso_de_tres(nucs):
    """João: as três leituras de uma palavra, quando nenhuma das três concorda com outra («conseribentem»,
    «conscribenlem», «conscriijentem»): parte da primeira (o OCR novo de Parma) e aplica cada mudança que as outras
    duas trazem iguais; vale se cada letra do resultado tem duas leituras a favor («conscribentem»). None se em algum
    trecho as três discordam"""
    if len(nucs) != 3 or any(not x or re.search(r'\d', x) for x in nucs):
        return None
    base, o1, o2 = nucs
    def mudancas(o):
        ms = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, base, o, autojunk=False).get_opcodes():
            if op == 'replace' and i2 - i1 == j2 - j1:
                # a troca de várias letras por outras tantas vale letra a letra («ee» por «cc»)
                ms += [(i1 + d, i1 + d + 1, o[j1 + d]) for d in range(i2 - i1) if base[i1 + d] != o[j1 + d]]
            elif op != 'equal':
                ms.append((i1, i2, o[j1:j2]))
        return ms
    m1, m2 = mudancas(o1), mudancas(o2)
    comuns = [m for m in m1 if m in m2]
    def toca(m, n):
        if m[0] == m[1] and n[0] == n[1]:
            return m[0] == n[0]
        if m[0] == m[1]:
            return n[0] < m[0] < n[1]
        if n[0] == n[1]:
            return m[0] < n[0] < m[1]
        return max(m[0], n[0]) < min(m[1], n[1])
    for m in m1:
        if m not in comuns and any(toca(m, n) for n in m2):
            return None
    for n in m2:
        if n not in comuns and any(toca(n, m) for m in m1):
            return None
    r = base
    for i1, i2, t in sorted(comuns, reverse=True):
        r = r[:i1] + t + r[i2:]
    return r


def consenso(qs):
    """João: as três leituras do mesmo grupo, do mesmo tamanho, cada uma com um erro diferente («Seriptura»,
    «Scriplura», «Scriptnra»): letra a letra, a que duas trazem iguais («Scriptura»); None se em alguma posição não há
    duas iguais"""
    nucs = [q['nucleo'] for q in qs]
    if len(nucs) < 3 or len({len(x) for x in nucs}) != 1:
        return None
    letras = []
    for cs in zip(*nucs):
        c, n = collections.Counter(cs).most_common(1)[0]
        if n < 2:
            return None
        letras.append(c)
    w = ''.join(letras)
    return dict(qs[0], nucleo=w, n=L.normalizar(w), consenso=True)


def grafia_usual(q):
    """a forma tomada de Vivès ou Turim escrita com a grafia dos dois volumes para a mesma forma normalizada, com o
    ditongo quando ele aparece (o OCR de um deles lê «predicabatur» onde a impressão traz «praedicabatur»); a
    inicial maiúscula fica"""
    c = GRAFIAS.get(q['n'])
    if not c:
        return q
    # o OCR de Turim lê o «æ» como «e» («que», «scripture»): entre as grafias que aparecem, vale a do ditongo
    topo = c.most_common(1)[0][1]
    boas = [(w, n) for w, n in c.items() if n >= max(1, 0.05 * topo)]
    w = max(boas, key=lambda x: (x[0].count('ae') + x[0].count('oe'), x[1]))[0]
    if q['nucleo'][:1].isupper():
        w = w[:1].upper() + w[1:]
    if w == q['nucleo']:
        return q
    return dict(q, nucleo=w)


def ordem_de_grafia(kk):
    return [k for k in ('parma-tesseract', 'parma-archive', 'vives', 'turim') if k in kk]


def romano(s):
    """o valor de um número romano («xiii», «lxiv»), ou None"""
    v = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100}
    s = s.lower()
    if not re.fullmatch(r'[ivxlc]+', s):
        return None
    total = 0
    for a, b in zip(s, s[1:] + ' '):
        total += -v[a] if b != ' ' and v[b] > v[a] else v[a]
    return total


def valor(txt):
    """o número de uma leitura: algarismos, ou romano como Vivès os escreve; None se não houver"""
    m = re.search(r'\d+', txt)
    if m:
        return int(m.group())
    m = re.fullmatch(r'\W*([ivxlcIVXLC]+)\W*', txt)
    return romano(m.group(1)) if m else None


def numero(q):
    """o número que a palavra representa (algarismos, ou romano em minúsculas como Vivès os escreve), ou None"""
    if re.fullmatch(r'\d+', q['nucleo']):
        return q['nucleo']
    if TRES_LEITURAS and ROMANO_VALIDO.fullmatch(q['nucleo'].lower()):
        # João: Vivès escreve as indicações em romanos, em minúsculas ou maiúsculas («xxiv», «XIV»)
        return str(romano(q['nucleo']))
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
           'Ignatius', 'Leontius', 'Apollinarius', 'Hieronymus'] + LIVRO['autores_a_mais']
AUTOR_N = {L.normalizar(a): a for a in AUTORES}


CASOS = ('orum', 'ibus', 'ium', 'eae', 'um', 'is', 'ae', 'em', 'os', 'am', 'o', 'i', 'e')


def pode_ser_autor(p, a, ant=None, prox=None):
    """a palavra pode ser o nome do autor a, lido torto pelo OCR? Não, se é o nome noutro caso («Theophylacto»,
    «ad Hesychium», «Origenis») ou palavra minúscula comum («legentibus»); sim, se tem o jeito do versalete deformado
    (maiúsculas no meio) ou está no lugar do nome: depois de fim de frase, antes de «(», ou com ponto depois"""
    w = p['nucleo']
    n, na = L.normalizar(w), L.normalizar(a)
    if not w:
        return False
    raiz = max(3, len(na) - 3)
    if n != na and n[:raiz] == na[:raiz] and any(n.endswith(c) for c in CASOS) and not na.endswith(n[raiz:]):
        return False
    meio = any(ch.isupper() for ch in w[1:])
    if not (w[0].isupper() or meio):
        return False
    if meio:
        return True
    antes = ant['txt'] if ant else '.'
    return bool(re.search(r'[\.\?\!\:\)»;]$', antes) or (ant and autor_de(ant)) or p['txt'].rstrip().endswith('.')
                or (prox and prox['txt'].startswith('(')))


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

def preparar(imagens=IMAGENS_DA_COLACAO):
    """as quatro leituras prontas para a votação, e o léxico"""
    base = L.parma_tesseract(imagens)
    outras = {k: L.ocr_archive(k) for k in ('parma-archive',) + OUTRAS}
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
          ('g', 'r'), ('s', 'n'), ('u', 'm'), ('n', 'm'), ('i', 'u'), ('c', 'u'), ('s', 'r'), ('m', 'u'),
          ('u', 'd')}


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


def autor_mais_proximo(nucleo):
    """(o nome de autor mais próximo da palavra, a distância), sem limite: para quando o lugar já mostra que é nome"""
    w = re.sub(r'[^A-Za-zàé0-9\[]', '', nucleo)
    return min(((a, distancia_versalete(w, a)) for a in NOMES_VERSALETE), key=lambda x: x[1])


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
        if len(w) < 3:
            continue
        for a in NOMES_VERSALETE:
            na = L.normalizar(a)
            if w != na and len(w) == len(na) and distancia_versalete(w, na) <= (0.5 if len(na) <= 5 else 1):
                fora.add(w)
    return fora


# ---------- comandos ----------

def imagem(n):
    """a imagem n de Parma (no cache; baixada do archive.org se falta)"""
    from PIL import Image
    pasta = os.path.join(L.CACHE_DO_LIVRO, 'img')
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, f'l{n}.jpg')
    if not os.path.exists(arq):
        url = f"https://iiif.archive.org/iiif/{ARCHIVE_VOLUMES['parma-archive']}${n}/full/full/0/default.jpg"
        urllib.request.urlretrieve(url, arq)
    return Image.open(arq)


SEGMENTACAO = os.path.join(REV, 'segmentacao.json')
PALAVRAS_REPOSTAS = os.path.join(REV, 'palavras-repostas.json')


def aplicar_correcoes(textos, arquivo, nome):
    """aplica ao texto de cada capítulo as correções de um arquivo da revisão (antes → depois); para se uma não se aplica"""
    if not os.path.exists(arquivo):
        return {'registradas': 0, 'aplicadas': []}
    with open(arquivo, encoding='utf-8') as f:
        correcoes = json.load(f)['correcoes']
    feitas = []
    cobertas = []
    for c in correcoes:
        txt, av, pr = textos[c['capitulo']]
        if c.get('coberta_pela_ferramenta'):
            # a correção que uma regra da ferramenta, posta depois do registro, já faz sozinha: fica registrada e não
            # se aplica de novo; o texto tem de trazer o «depois» dela
            if txt.count(c['depois']) != 1:
                raise SystemExit('%s %s: coberta pela ferramenta, mas o «depois» aparece %d vez(es) no capítulo %d'
                                 % (nome, c['id'], txt.count(c['depois']), c['capitulo']))
            cobertas.append(c['id'])
            continue
        if txt.count(c['antes']) != 1:
            raise SystemExit('%s %s: «antes» aparece %d vez(es) no capítulo %d'
                             % (nome, c['id'], txt.count(c['antes']), c['capitulo']))
        textos[c['capitulo']] = (txt.replace(c['antes'], c['depois']), av, pr)
        feitas.append(c['id'])
    r = {'registradas': len(correcoes), 'aplicadas': feitas}
    if cobertas:
        r['cobertas_pela_ferramenta'] = cobertas
    return r


def aplicar_segmentacao(textos):
    """aplica as correções da divisão (revisao/segmentacao.json, tarefa 1-05)"""
    return aplicar_correcoes(textos, SEGMENTACAO, 'segmentação')


def aplicar_palavras_repostas(textos):
    """repõe as palavras perdidas na votação (revisao/palavras-repostas.json, tarefa 1-06)"""
    return aplicar_correcoes(textos, PALAVRAS_REPOSTAS, 'palavra reposta')


def gerar(capitulos=None):
    """vota, divide e grava latim/mcNN.txt (todos, ou só os capítulos pedidos) e os dados da revisão"""
    import estrutura_marcos as E
    del L.NOTAS_TIRADAS[:]
    base, outras, lex, freq = preparar()
    decisoes = ler_decisoes()
    texto, duvidas, variantes, est = votar(base, outras, lex, freq, decisoes)
    E.LEX = lex
    textos, cap_de = E.gerar_textos(texto, outras)
    seg = aplicar_segmentacao(textos)
    rep = aplicar_palavras_repostas(textos)
    os.makedirs(LAT, exist_ok=True)
    os.makedirs(REV, exist_ok=True)
    for c, (txt, _, _) in textos.items():
        if capitulos is None or c in capitulos:
            with open(os.path.join(LAT, f"{LIVRO['prefixo']}{c:02}.txt"), 'w', encoding='utf-8') as f:
                f.write(txt)

    def onde(chave, img):
        return {'capitulo': cap_de.get(chave), 'pagina': img - E.DESLOCAMENTO}
    ja = {d['chave'] for d in duvidas}
    por_chave = {t.get('chave'): t for t in texto}
    for x in E.SUSPEITAS:
        if x['chave'] in ja:
            continue
        ja.add(x['chave'])
        t = por_chave.get(x['chave'], {})
        leituras = {'parma-tesseract': t.get('bruto', x['proposta'])}
        leituras.update({k: outras[k][j]['txt'] for k, j in t.get('alinh', {}).items()})
        duvidas.append(dict(x, leituras=leituras, pos=0))
    pend = [dict(d, **onde(d['chave'], d['img'])) for d in duvidas if d['img'] <= E.ULTIMA_IMAGEM]
    for d in pend:
        d.pop('pos', None)
    usadas = {t.get('chave') for t in texto if t.get('regra') == 'decisao'}
    colacao = {
        'segmentacao': seg,
        'palavras_repostas': rep,
        'estatisticas': dict(est),
        'decisoes': {'registradas': len(decisoes), 'aplicadas': len(usadas & set(decisoes)),
                     'sem_lugar': sorted(set(decisoes) - usadas)},
        'duvidas_pendentes': len(pend),
        'divisao': {str(c): {'avisos': av, 'conferencia': pr} for c, (_, av, pr) in textos.items()},
        'nomes_pela_posicao': [dict(x, **onde(x['chave'], int(x['chave'][1:].split(':')[0])))
                               for x in E.PROVAVEIS],
        'indicacoes_sem_fim': [k for k in E.avisos_indicacao if k],
        'variantes': [dict(v, **onde(v['chave'], int(v['chave'][1:].split(':')[0]))) for v in variantes],
        'linhas_tiradas': [{'chave': t.get('chave'), 'texto': t['txt'], **onde(t.get('chave'), t['img'])}
                           for t in TIRADAS],
    }
    with open(os.path.join(REV, 'duvidas.json'), 'w', encoding='utf-8') as f:
        json.dump(pend, f, ensure_ascii=False, indent=1)
    with open(os.path.join(REV, 'colacao.json'), 'w', encoding='utf-8') as f:
        json.dump(colacao, f, ensure_ascii=False, indent=1)
    with open(os.path.join(REV, 'notas-tiradas.tsv'), 'w', encoding='utf-8') as f:
        f.write('imagem\tpagina\ttopo\tesquerda\ttexto\n')
        for n, l in L.NOTAS_TIRADAS:
            if n > E.ULTIMA_IMAGEM:
                continue
            f.write(f"{n}\t{n - E.DESLOCAMENTO}\t{l['top']}\t{l['left']}\t{l['texto']}\n")
    print(dict(est))
    print(f'dúvidas pendentes: {len(pend)}; decisões: {len(decisoes)} (sem lugar: {len(colacao["decisoes"]["sem_lugar"])})')
    return textos


def recortes(capitulo, saida=None, por_folha=36):
    """as imagens das dúvidas pendentes do capítulo (e dos nomes lidos pela posição e das indicações sem fim), cada
    palavra num recorte da sua linha, numeradas; imprime a tabela das leituras"""
    from PIL import ImageDraw
    saida = saida or os.path.join(L.CACHE_DO_LIVRO, 'recortes')
    os.makedirs(saida, exist_ok=True)
    with open(os.path.join(REV, 'duvidas.json'), encoding='utf-8') as f:
        duv = [d for d in json.load(f) if d['capitulo'] == capitulo]
    with open(os.path.join(REV, 'colacao.json'), encoding='utf-8') as f:
        col = json.load(f)
    itens = [(d['chave'], d.get('motivo', 'dúvida'), d.get('proposta', ''), d['leituras'], d['caixa']) for d in duv]
    ja = {i[0] for i in itens}
    for x in col['nomes_pela_posicao']:
        if x['capitulo'] == capitulo and x['chave'] not in ja:
            itens.append((x['chave'], 'nome pela posição', x['autor'], {'parma-tesseract': x['lido']}, None))
    folhas, tiras, tiras_num = [], [], []
    for k, (chave, motivo, prop, leit, caixa) in enumerate(itens, 1):
        n, x, y = map(int, chave[1:].split(':'))
        im = imagem(n)
        w, h = (caixa[2], caixa[3]) if caixa else (200, 45)
        # os números vão para folhas próprias, em tamanho natural: o 3 e o 5 de Parma só se distinguem de perto
        # (o 3 tem o alto reto e nenhuma haste; o 5 tem a haste vertical à esquerda)
        e_num = motivo in ('número sem confirmação', 'cum ou eum') or \
            all(re.fullmatch(r'\W*(\d+|[ivxlc]+)\W*', v.strip()) for v in leit.values())
        lado, esc = (130, 1.0) if e_num else (330, 0.5)
        x0, x1 = max(0, x - lado), min(im.width, x + w + lado)
        y0, y1 = max(0, y - 22), min(im.height, y + h + 22)
        r = im.crop((x0, y0, x1, y1)).convert('RGB')
        ImageDraw.Draw(r).rectangle((x - x0 - 4, y - y0 - 4, x - x0 + w + 4, y - y0 + h + 4), outline=(220, 0, 0),
                                    width=2 if e_num else 3)
        r = r.resize((int(r.width * esc), int(r.height * esc)))
        from PIL import Image
        t = Image.new('RGB', (r.width + 46, r.height + 4), 'white')
        t.paste(r, (46, 2))
        ImageDraw.Draw(t).text((2, r.height // 2 - 6), str(k), fill=(0, 0, 200))
        (tiras_num if e_num else tiras).append(t)
        sigla = {'parma-tesseract': 'pt', 'parma-archive': 'pa', 'vives': 'vi', 'turim': 'tu'}
        print(f'{k}\t{chave}\tp.{n - LIVRO["deslocamento"]}\t{motivo}\t{prop}\t' +
              ' | '.join(f'{sigla.get(a, a[:2])}={b}' for a, b in leit.items()))
    pre = LIVRO['prefixo']
    folhas += montar(tiras_num, por_folha, 3, os.path.join(saida, f'{pre}{capitulo:02}-num'))
    folhas += montar(tiras, por_folha, 2, os.path.join(saida, f'{pre}{capitulo:02}'))
    for a in folhas:
        print(a)
    return folhas


def montar(tiras, por_folha, ncol, prefixo):
    """as tiras em folhas de ncol colunas; devolve os arquivos"""
    from PIL import Image
    folhas = []
    for i in range(0, len(tiras), por_folha):
        lote = tiras[i:i + por_folha]
        meio = -(-len(lote) // ncol)
        cols = [lote[j:j + meio] for j in range(0, len(lote), meio)]
        W = sum(max([t.width for t in c] or [0]) for c in cols) + 12
        H = max(sum(t.height + 4 for t in c) for c in cols)
        folha = Image.new('RGB', (W, H), (235, 235, 235))
        x = 0
        for c in cols:
            y = 0
            for t in c:
                folha.paste(t, (x, y))
                y += t.height + 4
            x += max([t.width for t in c] or [0]) + 12
        arq = f'{prefixo}-{i // por_folha + 1:02}.png'
        folha.save(arq)
        folhas.append(arq)
    return folhas


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'gerar':
        gerar({int(c) for c in sys.argv[2:]} or None)
    elif len(sys.argv) > 2 and sys.argv[1] == 'recortes':
        recortes(int(sys.argv[2]))
    else:
        print(__doc__)
