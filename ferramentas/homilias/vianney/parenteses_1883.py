#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Decisão V11 (11/12/2026): parênteses da edição de 1883 no texto francês.

O prefácio de 1883 diz que, quando a frase do manuscrito estava incompleta, os editores
indicaram entre parênteses a palavra que faltava (ou puseram reticências quando não acharam
o sentido). O texto de trabalho (transcrição da edição de 1893) não tem a maior parte desses
parênteses. Esta passada repõe os parênteses tal como a edição de 1883 os imprime, cada um
conferido na imagem da página. Ela é separada da revisão das palavras (revisao_1883.py): não
troca palavras; o que não for só parêntese fica registrado e segue para a revisão do tomo.

O registro diz o que a edição de 1883 imprime (afirmação documental); não afirma que cada
palavra entre parênteses foi acrescentada pelos editores.

  segundo_ocr <tomo> <pasta>
      Lê as páginas do tomo com um segundo OCR (tesseract, francês), só para achar parênteses
      que o OCR da digitalização não leu. Grava <pasta>/ocr2-tomoN.json.

  levantar <tomo> <pasta>
      Acha os parênteses do corpo de 1883 (epígrafe e parágrafos, sem rodapés) lidos pelo OCR da
      digitalização e pelo segundo OCR, alinha cada um com o texto de trabalho e propõe o texto
      com os parênteses. Grava <pasta>/itens-tomoN.json e as folhas de conferência (PNG).

  aplicar <tomo> <pasta> <decisoes.tsv>
      Aplica as decisões (conferidas na imagem) e grava revisao-1883/parenteses-tomoN.json.
      Ações: A = parênteses como propostos; T = texto conferido na imagem (arg 1: o trecho
      «antes» inteiro como fica; arg 2: motivo); P = já presentes no texto de trabalho; N = não
      há parêntese de 1883 neste ponto (leitura do OCR); F = fora desta passada (arg: motivo);
      X = resolvido junto com outro item (arg: id); D = em dúvida (não aplicado; arg: motivo);
      U = sinal sem par em 1883, um parêntese que abre e não fecha ou fecha sem ter aberto (arg 1:
      o trecho «antes» com o sinal como está impresso; arg 2: motivo). O sinal é reproduzido como
      está impresso, com uma nota do projeto cuja chamada fica logo depois dele; a nota entra em
      notas_projeto de notas-tomoN.json (decisão V11) e as notas do sermão são renumeradas por
      notas_origem.py. Nas ações P, N, F, X e D, um 2º argumento opcional dá o trecho do texto de
      trabalho, quando o trecho do item não é o ponto certo.

  pontuacao
      Política de pontuação (opção 1, decisão do responsável de 12/12/2026): aplica as correções
      de pontuação de revisao-1883/pontuacao-1883.tsv, cada uma conferida na imagem de 1883, e grava
      revisao-1883/pontuacao-1883.json e o campo pontuacao_1883 do catálogo. Roda depois de
      «aplicar» (que grava os parênteses) e não mexe nos registros dos parênteses. Só aplica se o
      trecho aparece uma vez no sermão e se a troca muda apenas pontuação e espaços (letras,
      maiúsculas, hífens, apóstrofos, algarismos e chamadas de nota ficam iguais). Uma correção
      já aplicada (o trecho novo está no texto e o antigo não) não é aplicada de novo.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, OrderedDict

import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import colacionar_1883 as C  # noqa: E402
import notas_origem as NO  # noqa: E402
import revisao_1883 as R  # noqa: E402

V = R.V
LETRAS = R.LETRAS
CHAMADA = re.compile(r'\[\^[^\]]+\]')
# o que, entre parênteses, é chamada de nota de 1883 («(1)», que o OCR lê também «(I)», «(l)», «(t)»…)
E_CHAMADA = re.compile(r"^[\s\dIiltjJ*^°'’.,:]{1,4}$")


def documento(tomo):
    pdf = [n for n in os.listdir(R.PDF) if n.startswith('Sermons_du_venerable') and '(tome_%d)' % tomo in n][0]
    return pymupdf.open(os.path.join(R.PDF, pdf))


def sermoes(tomo):
    cat = json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']
    return [s for s in cat if s['tomo'] == tomo and not s['inedito']]


def vocabulario():
    for f in os.listdir(os.path.join(V, 'frances')):
        if f.startswith('v') and not f.startswith('v00'):
            for m in LETRAS.finditer(open(os.path.join(V, 'frances', f), encoding='utf-8').read()):
                C.VOCABULARIO.add(C.norm_palavra(m.group(0)))


# ------------------------------------------------------------------ segundo OCR

def segundo_ocr(tomo, pasta):
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, 'ocr2-tomo%d.json' % tomo)
    feito = json.load(open(arq)) if os.path.exists(arq) else {}
    doc = documento(tomo)
    pags = sorted({p for s in sermoes(tomo) for p in range(s['paginas_1883_pdf'][0], s['paginas_1883_pdf'][1] + 1)})
    ZOOM = 300 / 72
    tmp = tempfile.mkdtemp()
    for n, p in enumerate(pags):
        if str(p) in feito:
            continue
        img = os.path.join(tmp, 'p.png')
        doc[p - 1].get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM)).save(img)
        tsv = subprocess.run(['tesseract', img, 'stdout', '-l', 'fra', 'tsv'], capture_output=True, text=True).stdout
        palavras = []
        for linha in tsv.split('\n')[1:]:
            c = linha.split('\t')
            if len(c) == 12 and c[11].strip():
                x, y, w, h = (int(v) / ZOOM for v in c[6:10])
                palavras.append([round(x, 1), round(y, 1), round(x + w, 1), round(y + h, 1), c[11]])
        feito[str(p)] = palavras
        if n % 20 == 0:
            json.dump(feito, open(arq, 'w'))
            print('tomo %d: %d/%d páginas' % (tomo, n + 1, len(pags)), flush=True)
    json.dump(feito, open(arq, 'w'))
    print('tomo %d: segundo OCR de %d páginas' % (tomo, len(pags)))


# ------------------------------------------------------------------ levantamento

def tokens_texto(partes):
    """tokens do texto de trabalho (epígrafe e parágrafos) com a posição das letras no texto inteiro"""
    base = [0]
    for p in partes[:-1]:
        base.append(base[-1] + len(p) + 2)
    toks = []
    for k, rot, txt in R.blocos_conferidos(partes):
        b0 = base[k] + len(rot) + 1
        limpo = CHAMADA.sub(lambda m: ' ' * len(m.group(0)), txt)
        for m in LETRAS.finditer(limpo):
            toks.append({'n': C.norm_palavra(m.group(0)), 'ini': b0 + m.start(), 'fim': b0 + m.end(), 'parte': k})
    return toks


def pares(J):
    """pares de parênteses no texto do OCR; e os sinais soltos (sem par)"""
    out, soltos, pilha = [], [], []
    for i, ch in enumerate(J):
        if ch == '(':
            if pilha and i - pilha[-1] > 300:
                soltos.append(pilha.pop())
            pilha.append(i)
        elif ch == ')':
            if pilha:
                out.append((pilha.pop(), i))
            else:
                soltos.append(i)
    return out, soltos + pilha


def janela(texto, toks, i1, i2, abre, fecha):
    """trecho de contexto: duas palavras antes e duas depois, no mesmo bloco"""
    a = max(0, i1 - 2)
    while toks[a]['parte'] != toks[i1]['parte']:
        a += 1
    b = min(len(toks) - 1, i2 + 2)
    while toks[b]['parte'] != toks[i2]['parte']:
        b -= 1
    c0 = min(toks[a]['ini'], abre)
    while c0 > 0 and texto[c0 - 1] not in ' \n':
        c0 -= 1
    c1 = max(toks[b]['fim'], fecha)
    while c1 < len(texto) and texto[c1] not in ' \n':
        c1 += 1
    return c0, c1


def juntar_hifen(pal):
    """palavra cortada no fim da linha que palavras_1883 não juntou por começar com parêntese («(appro- chons)»)"""
    out, k = [], 0
    while k < len(pal):
        w = pal[k]
        prox = pal[k + 1] if k + 1 < len(pal) else None
        if (prox and w['t'].startswith('(') and w['t'].endswith('-') and prox['linha'] != w['linha'] and prox['t'][:1].islower()):
            base = re.match(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ’']+", w['t'][1:-1] + prox['t'])
            if base and C.norm_palavra(base.group(0).split('’')[-1].split("'")[-1]) in C.VOCABULARIO:
                out.append({'p': w['p'], 'bbox': w['bbox'] + prox['bbox'], 'linha': prox['linha'], 't': w['t'][:-1] + prox['t']})
                k += 2
                continue
        out.append(w)
        k += 1
    return out


def levantar(tomo, pasta):
    vocabulario()
    doc = documento(tomo)
    arq2 = os.path.join(pasta, 'ocr2-tomo%d.json' % tomo)
    ocr2 = json.load(open(arq2)) if os.path.exists(arq2) else {}
    itens = []
    for s in sermoes(tomo):
        cod = s['codigo']
        partes = R.ler_sermao(cod)
        texto = '\n\n'.join(partes)
        tt = tokens_texto(partes)
        pal = juntar_hifen(R.palavras_1883(doc, *s['paginas_1883_pdf']))
        J, offs = '', []
        for w in pal:
            offs.append(len(J))
            J += w['t'] + ' '
        to = [{'n': C.norm_palavra(m.group(0)), 'w': i, 'ini': offs[i] + m.start(), 'fim': offs[i] + m.end()}
              for i, w in enumerate(pal) for m in LETRAS.finditer(w['t'])]
        a = [x['n'] for x in tt]
        b = [x['n'] for x in to]
        j0, j9 = R.recortar(a, b)
        sm = C.difflib.SequenceMatcher(None, a, b[j0:j9], autojunk=False)
        mapa = {}
        for bl in sm.get_matching_blocks():
            for d in range(bl.size):
                mapa[j0 + bl.b + d] = bl.a + d

        def prop(o, c, origem, extra=None):
            """item para o par de parênteses que vai do caractere o ao c de J"""
            dentro = [j for j, x in enumerate(to) if x['ini'] > o and x['fim'] <= c]
            inner = J[o + 1:c]
            if not dentro:
                return None
            if not (j0 <= dentro[0] < j9):
                return None  # de outro sermão, na mesma página
            if E_CHAMADA.match(inner):
                return None  # chamada de nota
            cat = 'referencia' if re.search(r'\d', inner) else 'palavras'
            mapeados = [mapa[j] for j in dentro if j in mapa]
            # vizinhos alinhados de fora dos parênteses: delimitam as palavras de dentro que o OCR leu mal
            antes_j = [mapa[j] for j in range(dentro[0] - 1, max(-1, dentro[0] - 6), -1) if j in mapa][:1]
            depois_j = [mapa[j] for j in range(dentro[-1] + 1, min(len(to), dentro[-1] + 6)) if j in mapa][:1]
            if mapeados and mapeados[-1] - mapeados[0] + 1 >= len(mapeados):
                i1, i2 = mapeados[0], mapeados[-1]
                if len(mapeados) < len(dentro):
                    cat += '-ocr-parcial'
                    if dentro[0] not in mapa and antes_j and antes_j[0] + 1 <= i1:
                        i1 = antes_j[0] + 1
                    if dentro[-1] not in mapa and depois_j and depois_j[0] - 1 >= i2:
                        i2 = depois_j[0] - 1
            elif antes_j and depois_j and depois_j[0] - antes_j[0] - 1 >= 1:
                i1, i2 = antes_j[0] + 1, depois_j[0] - 1
                cat += '-sem-correspondencia'
            else:
                i1 = i2 = None
            if len(inner) > 100:
                cat += '-longo'
            it = {'codigo': cod, 'origem': origem, 'categoria': cat, 'ocr': J[o:c + 1].strip(),
                  'contexto_ocr': (J[max(0, o - 45):o] + '⟦' + J[o:c + 1] + '⟧' + J[c + 1:c + 46]).replace('\n', ' '),
                  'palavras_ocr': sorted({to[j]['w'] for j in dentro}),
                  'paginas': sorted({pal[to[j]['w']]['p'] for j in dentro})}
            if extra:
                it.update(extra)
            if i1 is None:
                it.update(categoria=cat + '-sem-alinhamento', proposta=None)
                return it
            while i2 > i1 and tt[i2]['parte'] != tt[i1]['parte'] and not (mapeados and i2 == mapeados[-1]):
                i2 -= 1  # a extensão pelos vizinhos não passa do bloco
            if tt[i1]['parte'] != tt[i2]['parte']:
                it['categoria'] += '-atravessa-paragrafo'
            abre, fecha = tt[i1]['ini'], tt[i2]['fim']
            # pontuação que, em 1883, fica dentro dos parênteses, depois da última palavra
            fim_letras = max(m.end() for m in re.finditer(r'[^\W_]', inner))
            pont = set(inner[fim_letras:]) - {' '}
            k = fecha
            while k < len(texto) and (texto[k] in pont or (texto[k] == ' ' and texto[k + 1:k + 2] in pont)) and texto[k] != '\n':
                k += 1
            fecha = k if pont else fecha
            antes_gap = texto[(tt[i1 - 1]['fim'] if i1 > 0 else 0):abre]
            depois_gap = texto[fecha:(tt[i2 + 1]['ini'] if i2 + 1 < len(tt) else len(texto))]
            c0, c1 = janela(texto, tt, i1, i2, abre, fecha)
            it.update(parte=tt[i1]['parte'], bloco=partes[tt[i1]['parte']].split('\n')[0], abre=abre, fecha=fecha,
                      antes=texto[c0:c1], c0=c0, c1=c1)
            tem_a, tem_f = '(' in antes_gap.split('\n')[-1], ')' in depois_gap.split('\n')[0]
            if tem_a and tem_f:
                it.update(estado='presente', proposta=texto[c0:c1])
            else:
                if tem_a or tem_f:
                    it['categoria'] += '-meio-presente'
                it.update(estado='falta', proposta=texto[c0:abre] + '(' + texto[abre:fecha] + ')' + texto[fecha:c1])
            if CHAMADA.search(texto[abre:fecha]) or CHAMADA.match(texto[fecha:fecha + 6]):
                it['categoria'] += '-chamada-perto'
            return it

        achados = []
        prs, soltos = pares(J.replace('{', '(').replace('}', ')'))
        for o, c in prs:
            it = prop(o, c, 'ocr')
            if it:
                achados.append(it)
        for o in soltos:  # sinal sem par: o outro o OCR não leu
            dentro = [j for j, x in enumerate(to) if abs(x['ini'] - o) < 40]
            if not dentro or not (j0 <= dentro[0] < j9):
                continue
            w = min(dentro, key=lambda j: abs(to[j]['ini'] - o))
            vizinho = J[o + 1:o + 6].split(' ')[0] if J[o] in '({' else J[max(0, o - 5):o].split(' ')[-1]
            if E_CHAMADA.match(vizinho.strip('^')) or re.fullmatch(r'\W*\d+\W*', vizinho):
                continue  # chamada de nota com um só parêntese lido
            if J[o] in '({':
                ini, fim = o, to[w]['fim']
            else:
                ini, fim = to[max(0, w - 1)]['ini'] - 1, o
            it = prop(ini, fim if J[o] == ')' else fim, 'ocr-sinal-solto')
            if it:
                it['categoria'] = 'sinal-solto-' + it['categoria']
                achados.append(it)
        # segundo OCR: parênteses que ele leu onde o OCR da digitalização não tem nenhum
        vistos = {w for it in achados for w in it['palavras_ocr']}
        for p in range(s['paginas_1883_pdf'][0], s['paginas_1883_pdf'][1] + 1):
            for x0, y0, x1, y1, t2 in ocr2.get(str(p), []):
                if '(' not in t2 and ')' not in t2:
                    continue
                if E_CHAMADA.match(t2.strip('()')) or re.fullmatch(r'\(?\d+\)?[.,;:]?', t2):
                    continue
                sob = [i for i, w in enumerate(pal) if w['p'] == p and any(
                    min(x1, bb[2]) - max(x0, bb[0]) > 0.5 * min(x1 - x0, bb[2] - bb[0]) and min(y1, bb[3]) - max(y0, bb[1]) > 0.5 * (y1 - y0)
                    for bb in w['bbox'])]
                if not sob or any(i in vistos for i in sob) or any(c in pal[i]['t'] for i in sob for c in '()'):
                    continue
                i = sob[0]
                it = prop(offs[i] - 1, offs[i] + len(pal[i]['t']), 'segundo-ocr', {'segundo_ocr': t2})
                if it:
                    it['categoria'] = 'segundo-ocr-' + it['categoria']
                    achados.append(it)
                    vistos.add(i)
        achados.sort(key=lambda it: (it.get('abre') if it.get('abre') is not None else -1, it['ocr']))
        num = Counter()
        for it in achados:
            serie = 'q' if it['origem'] == 'segundo-ocr' else 'p'  # p: OCR da digitalização; q: segundo OCR
            num[serie] += 1
            it['id'] = '%s-%s%03d' % (cod, serie, num[serie])
            it['hash'] = hashlib.sha1(texto.encode()).hexdigest()[:12]
            # recorte: as palavras do OCR do item, com uma palavra de cada lado
            ws = it['palavras_ocr']
            it['recorte'] = [[pal[i]['p'], list(bb)] for i in range(max(0, ws[0] - 1), min(len(pal), ws[-1] + 2)) for bb in pal[i]['bbox']]
            it['marcar'] = [[pal[i]['p'], list(bb)] for i in ws for bb in pal[i]['bbox']]
        itens += achados
    os.makedirs(pasta, exist_ok=True)
    json.dump(itens, open(os.path.join(pasta, 'itens-tomo%d.json' % tomo), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cont = Counter((it.get('estado', '?'), it['categoria']) for it in itens)
    for k, v in sorted(cont.items()):
        print('%-12s %-60s %d' % (k[0], k[1], v))
    return itens


def folhas(tomo, pasta, filtro=None, prefixo=None):
    """folhas de conferência dos itens (os que não estão «presente»)"""
    from PIL import Image, ImageDraw, ImageFont
    itens = json.load(open(os.path.join(pasta, 'itens-tomo%d.json' % tomo), encoding='utf-8'))
    itens = [it for it in itens if (filtro(it) if filtro else it.get('estado') != 'presente')]
    doc = documento(tomo)
    fonte = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    fonte_b = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    LARG, ZOOM, ALT = 1100, 1.7, 2000
    blocos = []
    for it in itens:
        por_pag = {}
        for p, bb in it['recorte']:
            por_pag.setdefault(p, []).append(bb)
        imgs = []
        for p, bbs in sorted(por_pag.items()):
            pg = doc[p - 1]
            y0, y1 = max(0, min(b[1] for b in bbs) - 2), min(pg.rect.height, max(b[3] for b in bbs) + 2)
            x0, x1 = max(0, min(b[0] for b in bbs) - 120), min(pg.rect.width, max(b[2] for b in bbs) + 120)
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), clip=pymupdf.Rect(x0, y0, x1, y1))
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            d = ImageDraw.Draw(im)
            for q, b in it['marcar']:
                if q == p:
                    d.rectangle([(b[0] - x0 - 2) * ZOOM, (b[1] - y0 - 1) * ZOOM, (b[2] - x0 + 2) * ZOOM, (b[3] - y0 + 1) * ZOOM], outline=(220, 0, 0), width=2)
            if im.width > LARG:
                im = im.resize((LARG, int(im.height * LARG / im.width)))
            imgs.append(im)

        def corta(t, n):
            return t if len(t) <= n else t[:n - 1] + '…'
        l1 = '%s p.%s [%s]  1883: %s' % (it['id'], ','.join(map(str, it['paginas'])), it['categoria'].replace('palavras', 'pal').replace('referencia', 'ref'), it['ocr'])
        l2 = '→ ' + (it['proposta'] if it.get('proposta') else '∅ (sem proposta)').replace('\n', ' ¶ ')
        h = 20 * 2 + 4 + sum(im.height for im in imgs) + 4
        bloco = Image.new('RGB', (LARG, h), 'white')
        d = ImageDraw.Draw(bloco)
        d.text((4, 1), corta(l1, 120), fill=(0, 0, 160), font=fonte_b)
        d.text((4, 21), corta(l2, 125), fill=(0, 110, 0), font=fonte)
        y = 42
        for im in imgs:
            bloco.paste(im, (0, y))
            y += im.height
        d.line([(0, h - 2), (LARG, h - 2)], fill=(90, 90, 90), width=2)
        blocos.append((it['id'], bloco))
    grupos, atual = [], []
    for b in blocos:
        if atual and sum(x[1].height for x in atual) + b[1].height > ALT:
            grupos.append(atual)
            atual = []
        atual.append(b)
    if atual:
        grupos.append(atual)
    prefixo = prefixo or 'folha-t%d' % tomo
    indice = []
    for n, g in enumerate(grupos, 1):
        f = Image.new('RGB', (LARG, sum(x[1].height for x in g)), 'white')
        y = 0
        for _, b in g:
            f.paste(b, (0, y))
            y += b.height
        f.save(os.path.join(pasta, '%s-%03d.png' % (prefixo, n)))
        indice.append({'folha': n, 'itens': [x[0] for x in g]})
    json.dump(indice, open(os.path.join(pasta, prefixo + '.json'), 'w'), indent=0)
    print('folhas:', len(grupos), '| itens:', len(blocos))


# ------------------------------------------------------------------ aplicação

MOTIVOS = OrderedDict([
    ('A', 'parênteses como a edição de 1883 os imprime, conferidos na imagem da página'),
    ('T', 'parênteses como a edição de 1883 os imprime, conferidos na imagem (trecho tirado da imagem)'),
    ('P', 'parênteses já presentes no texto de trabalho, como em 1883'),
    ('N', 'não há parêntese de 1883 neste ponto (leitura do OCR), conferido na imagem'),
    ('F', 'fora desta passada'),
    ('X', 'resolvido junto com outro item'),
    ('U', 'sinal sem par na edição de 1883, reproduzido como está impresso, com nota do projeto (decisão do responsável, 11/12/2026)'),
    ('D', 'em dúvida: não aplicado; segue para decisão do responsável'),
])
# U: nota do projeto, conforme o sinal sem par
NOTA_SEM_PAR = {
    '(': 'Nota do projeto: assim na edição de 1883, que abre aqui um parêntese e não o fecha. O sinal é reproduzido como está impresso; não se indica onde se fecharia.',
    ')': 'Nota do projeto: assim na edição de 1883, que fecha aqui um parêntese sem o ter aberto. O sinal é reproduzido como está impresso; não se indica onde se abriria.',
}


def sem_par(antigo, novo, chave):
    """U: o trecho só ganha um parêntese (e, se for o caso, espaço); devolve (novo com a chamada logo
    depois do sinal, sinal), ou None se a troca não for só essa"""
    difs = [op for op in C.difflib.SequenceMatcher(None, antigo, novo, autojunk=False).get_opcodes() if op[0] != 'equal']
    if not difs or any(tag != 'insert' for tag, *_ in difs):
        return None
    ins = [(j1, j2) for tag, i1, i2, j1, j2 in difs]
    sinais = [(j1 + k, c) for j1, j2 in ins for k, c in enumerate(novo[j1:j2]) if c in '()']
    if len(sinais) != 1 or ''.join(novo[j1:j2] for j1, j2 in ins).strip() not in '()':
        return None
    pos, sinal = sinais[0]
    return novo[:pos + 1] + '[^%s]' % chave + novo[pos + 1:], sinal


def aplicar(tomo, pasta, arq_dec):
    itens = {it['id']: it for it in json.load(open(os.path.join(pasta, 'itens-tomo%d.json' % tomo), encoding='utf-8'))}
    dec = R.ler_decisoes(arq_dec)
    falta = [k for k in itens if k not in dec]
    sobra = [k for k in dec if k not in itens]
    assert not sobra, 'decisões de itens que não existem: %s' % sobra
    if falta:
        print('itens sem decisão:', len(falta), falta[:8])
        return
    for k, d in dec.items():
        assert d['acao'] in MOTIVOS, '%s: ação desconhecida %s' % (k, d['acao'])
    por_sermao = OrderedDict()
    for k, it in itens.items():
        por_sermao.setdefault(it['codigo'], []).append(it)
    registro, erros, prontos, com_notas = [], [], {}, OrderedDict()
    for cod, lista in por_sermao.items():
        arq = os.path.join(V, 'frances', cod + '.txt')
        texto = open(arq, encoding='utf-8').read()
        texto_j = '\n\n'.join(R.ler_sermao(cod))
        if hashlib.sha1(texto_j.encode()).hexdigest()[:12] != lista[0]['hash']:
            erros.append('%s: o texto mudou depois do levantamento' % cod)
            continue
        ops, janelas = [], []
        notas_u = []
        for it in lista:
            d = dec[it['id']]
            a, args = d['acao'], d['args']
            reg = OrderedDict([('id', it['id']), ('sermao', cod), ('bloco', it.get('bloco')), ('pagina_1883_pdf', it['paginas']),
                               ('ocr_1883', it['ocr']), ('acao', a)])
            if a in ('A', 'T', 'U'):
                if 'c0' not in it:
                    erros.append('%s: item sem trecho no texto de trabalho' % it['id'])
                    continue
                novo = it['proposta'] if a == 'A' else args[0]
                chave = None
                if a == 'U':
                    r = sem_par(texto_j[it['c0']:it['c1']], novo, 'U-' + it['id'])
                    if not r:
                        erros.append('%s: U deve só acrescentar um parêntese' % it['id'])
                        continue
                    novo, sinal = r
                    chave = '[^U-%s]' % it['id']
                    notas_u.append(('U-' + it['id'], NOTA_SEM_PAR[sinal], it['id']))
                if a == 'A' and it.get('estado') != 'falta':
                    erros.append('%s: A num item que não falta' % it['id'])
                    continue
                antigo = texto_j[it['c0']:it['c1']]
                if re.sub(r'[()]', '', novo) != re.sub(r'[()]', '', antigo) and a == 'A':
                    erros.append('%s: a proposta muda mais que parênteses' % it['id'])
                    continue
                if CHAMADA.findall(antigo) != CHAMADA.findall(novo.replace(chave, '') if chave else novo):
                    erros.append('%s: a troca mexe numa chamada de nota' % it['id'])
                    continue
                # só as mudanças mínimas (cada parêntese inserido é uma), para itens vizinhos não se sobreporem
                for tag, i1, i2, j1, j2 in C.difflib.SequenceMatcher(None, antigo, novo, autojunk=False).get_opcodes():
                    if tag != 'equal':
                        ops.append((it['c0'] + i1, it['c0'] + i2, novo[j1:j2], it['id']))
                reg['antes'], reg['depois'] = antigo, novo
                janelas.append((reg, it['c0'], it['c1']))
                reg['motivo'] = MOTIVOS[a] + ((': ' + args[1]) if a in ('T', 'U') and len(args) > 1 and args[1] else '')
            else:
                # 2º argumento opcional: o trecho do texto de trabalho, quando o do item não é o ponto certo
                reg['antes'] = reg['depois'] = args[1] if len(args) > 1 and args[1] else it.get('antes', '')
                reg['motivo'] = MOTIVOS[a] + ((': ' + args[0]) if args and args[0] else '')
            registro.append(reg)
        ops.sort(reverse=True)
        # «depois» = o trecho como ficou, com os parênteses dos itens vizinhos que caem dentro dele
        original = texto_j
        for reg_, w0, w1 in janelas:
            sub = original[w0:w1]
            for c0, c1, novo, iid in ops:
                if w0 <= c0 and c1 <= w1 and (iid == reg_['id'] or (w0 < c0 and c1 < w1)):
                    sub = sub[:c0 - w0] + novo + sub[c1 - w0:]
            reg_['depois'] = sub
        limite, anterior = len(texto_j) + 1, None
        for c0, c1, novo, iid in ops:
            if c1 > limite or (anterior and anterior[0] == c0 and anterior[1] == c1 == c0 and anterior[3] != iid):
                # sobreposição, ou dois itens a inserir no mesmo ponto
                erros.append('%s: trecho sobreposto a outro item (junte os dois com T e X)' % iid)
                continue
            anterior = (c0, c1, novo, iid)
            texto_j = texto_j[:c0] + novo + texto_j[c1:]
            limite = c0
        # U: a nota do projeto entra no fim; notas_origem.py a põe na ordem das chamadas
        if notas_u:
            texto_j = texto_j.rstrip('\n') + ''.join('\n\n@nota %s projeto\n%s' % (k, t) for k, t, _ in notas_u)
            com_notas[cod] = notas_u
        prontos[cod] = texto_j if texto_j.endswith('\n') else texto_j + '\n'
    if erros:
        print('\n'.join(erros))
        return
    for cod, t in prontos.items():
        open(os.path.join(V, 'frances', cod + '.txt'), 'w', encoding='utf-8').write(t)
    if com_notas:
        notas_do_projeto(tomo, com_notas, registro)
    cont = Counter(r['acao'] for r in registro)
    saida = OrderedDict([
        ('_leia', [
            'Decisão V11 (11/12/2026): parênteses da edição de 1883 no texto francês do tomo %d, repostos tal como a edição de 1883 os imprime. Passada própria, separada da revisão das palavras.' % tomo,
            'Segundo o prefácio de 1883, os editores indicaram entre parênteses a palavra que faltava nas frases incompletas dos manuscritos. Este registro só afirma o que a edição de 1883 imprime (afirmação documental); não afirma que cada palavra entre parênteses foi acrescentada pelos editores, nem retira parênteses que possam ser apartes do autor.',
            'Itens: os parênteses do corpo de 1883 (epígrafe e parágrafos; sem rodapés nem chamadas de nota) achados pelo OCR da digitalização e por um segundo OCR, cada um conferido na imagem da página. A contagem depende do que os dois OCR leram: um parêntese que nenhum dos dois leu pode ter escapado.',
            'acao: A = parênteses repostos como em 1883; T = idem, com o trecho tirado da imagem; P = já estavam no texto de trabalho; N = não há parêntese de 1883 no ponto (leitura do OCR); F = fora desta passada (motivo); X = resolvido junto com outro item; U = sinal sem par em 1883 (parêntese que abre e não fecha, ou fecha sem ter aberto), reproduzido como está impresso, com nota do projeto logo depois do sinal (decisão do responsável, 11/12/2026); D = em dúvida, não aplicado (segue para decisão do responsável).',
            '«antes» é o trecho do texto de trabalho (transcrição da edição de 1893) antes da passada; «depois», o trecho como ficou. As chamadas de nota dos trechos seguem a numeração atual do sermão. A camada de 1893 (notas e variantes) não foi alterada.']),
        ('resumo', OrderedDict([('itens', len(registro)), ('repostos', cont['A'] + cont['T']), ('ja_presentes', cont['P']),
                                ('nao_sao_parenteses_de_1883', cont['N']), ('fora_desta_passada', cont['F']), ('agrupados', cont['X']), ('sinais_sem_par', cont['U']), ('em_duvida', cont['D'])])),
        ('itens', registro)])
    json.dump(saida, open(os.path.join(V, 'revisao-1883', 'parenteses-tomo%d.json' % tomo), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # catálogo: contagem por sermão
    arq_cat = os.path.join(V, 'catalogo.json')
    cat = json.load(open(arq_cat, encoding='utf-8'), object_pairs_hook=OrderedDict)
    for s in cat['sermoes']:
        if s['tomo'] != tomo or s['inedito']:
            continue
        c = Counter(r['acao'] for r in registro if r['sermao'] == s['codigo'])
        s['parenteses_1883'] = OrderedDict([('registro', 'revisao-1883/parenteses-tomo%d.json' % tomo),
                                            ('repostos', c['A'] + c['T']), ('ja_presentes', c['P'])])
        if c['U']:
            s['parenteses_1883']['sinais_sem_par'] = c['U']
        if s['codigo'] in com_notas:  # notas do projeto acrescentadas (U): contagem como em revisao_1883.py
            t = open(os.path.join(V, 'frances', s['codigo'] + '.txt'), encoding='utf-8').read()
            s['notas'] = len(re.findall(r'(?m)^@nota \d+(?: (?:1883|1893|projeto))?$', t))
            origens = Counter(re.findall(r'(?m)^@nota(?: \d+|-sem-chamada) (1883|1893|projeto)$', t))
            s['notas_por_origem'] = OrderedDict((o, origens[o]) for o in ('1883', '1893', 'projeto') if origens[o])
    json.dump(cat, open(arq_cat, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(arq_cat, 'a', encoding='utf-8').write('\n')
    print('aplicado:', dict(cont))


def notas_do_projeto(tomo, com_notas, registro):
    """U: põe as notas do projeto em notas_projeto (decisão V11), renumera as notas dos sermões
    (notas_origem.py) e passa a numeração nova para os trechos do registro"""
    arq = os.path.join(V, 'revisao-1883', 'notas-tomo%d.json' % tomo)
    reg = json.load(open(arq, encoding='utf-8'), object_pairs_hook=OrderedDict)
    proj = [n for n in reg.get('notas_projeto', []) if n.get('decisao') != 'V11']
    for cod, lst in com_notas.items():
        for k, t, iid in lst:
            proj.append(OrderedDict([('sermao', cod), ('nota_no_texto', None), ('decisao', 'V11'), ('item', iid), ('texto', t)]))
    reg['notas_projeto'] = sorted(proj, key=lambda n: n['sermao'])
    with open(arq, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    mapas = {}
    for cod in com_notas:
        corpo = NO.separar(open(NO.arquivo(cod), encoding='utf-8').read())[0]
        ordem = []
        for m in CHAMADA.finditer(corpo):
            k = m.group(0)[2:-1]
            if k not in ordem:
                ordem.append(k)
        mapas[cod] = {k: str(i) for i, k in enumerate(ordem, 1)}
    NO.marcar(tomo)
    for r in registro:
        if r['sermao'] in mapas:
            for campo in ('antes', 'depois'):
                r[campo] = CHAMADA.sub(lambda m: '[^%s]' % mapas[r['sermao']].get(m.group(0)[2:-1], m.group(0)[2:-1]), r[campo])


# ------------------------------------------------------------------ pontuação de 1883 (opção 1)

PONTUACAO = re.compile(r'[\s,;:.!?]')


def pontuacao():
    arq_dec = os.path.join(V, 'revisao-1883', 'pontuacao-1883.tsv')
    cat_arq = os.path.join(V, 'catalogo.json')
    cat = json.load(open(cat_arq, encoding='utf-8'), object_pairs_hook=OrderedDict)
    tomo_de = {s['codigo']: s['tomo'] for s in cat['sermoes']}
    registro, erros, textos = [], [], {}
    for linha in open(arq_dec, encoding='utf-8'):
        linha = linha.rstrip('\n')
        if not linha or linha.startswith('#'):
            continue
        iid, item_v11, pagina, de, leitura, para, motivo = linha.split('\t')
        cod = iid.split('-')[0]
        t = textos.get(cod) or open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()
        if PONTUACAO.sub('', de) != PONTUACAO.sub('', para) or de == para:
            erros.append('%s: a troca muda mais que pontuação e espaços' % iid)
            continue
        if CHAMADA.findall(de) != CHAMADA.findall(para):
            erros.append('%s: a troca mexe numa chamada de nota' % iid)
            continue
        if t.count(de) == 1:
            t = t.replace(de, para)
        elif not (t.count(de) == 0 and t.count(para) == 1):
            erros.append('%s: o trecho aparece %d vezes no sermão' % (iid, t.count(de)))
            continue
        textos[cod] = t
        bloco = [b.split('\n')[0] for b in t.split('\n\n') if para in b][0]
        registro.append(OrderedDict([('id', iid), ('tomo', tomo_de[cod]), ('sermao', cod), ('bloco', bloco),
                                     ('pagina_1883_pdf', [int(pagina)]), ('item_v11', item_v11),
                                     ('antes', de), ('leitura_1883', leitura), ('depois', para), ('motivo', motivo)]))
    if erros:
        print('\n'.join(erros))
        sys.exit(1)
    for cod, t in textos.items():
        open(os.path.join(V, 'frances', cod + '.txt'), 'w', encoding='utf-8').write(t)
    saida = OrderedDict([
        ('_leia', [
            'Política de pontuação (opção 1), aprovada pelo responsável em 12/12/2026, no fechamento da decisão V11: seguir a edição de 1883 na pontuação textual e na pontuação interna aos parênteses, inclusive na posição dos sinais; não restaurar automaticamente hífens, maiúsculas ou particularidades ortográficas; manter separada a revisão lexical e ortográfica; não fazer harmonizações conjecturais nem correções silenciosas.',
            'Itens: só as correções de pontuação autorizadas (tomos 1–3), cada uma conferida na imagem da página de 1883 antes de ser aplicada. Todas tinham sido vistas na passada dos parênteses (item_v11) e listadas lá como não aplicadas.',
            '«antes» é o trecho como estava no texto (texto de trabalho, transcrição da edição de 1893, já com os parênteses de 1883); «leitura_1883», o que a edição de 1883 imprime; «depois», o trecho como ficou. Os espaços seguem o costume do texto de trabalho (espaço antes de «;», «:», «?» e «!»); a grafia e as maiúsculas seguem o texto de trabalho, como manda a regra.',
            'Nenhuma palavra, hífen ou chamada de nota foi alterada; a camada de 1893 (notas e variantes) não foi tocada. O registro dos parênteses (parenteses-tomoN.json) ficou como estava: o «depois» dos itens v27-p008, v43-p011 e v43-p021 é o trecho como ficou depois dos parênteses, antes desta correção.']),
        ('itens', registro)])
    with open(os.path.join(V, 'revisao-1883', 'pontuacao-1883.json'), 'w', encoding='utf-8') as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cont = Counter(r['sermao'] for r in registro)
    for s in cat['sermoes']:
        if s['codigo'] in cont:
            s['pontuacao_1883'] = OrderedDict([('registro', 'revisao-1883/pontuacao-1883.json'), ('correcoes', cont[s['codigo']])])
    with open(cat_arq, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('pontuação de 1883:', len(registro), 'correções;', dict(cont))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'segundo_ocr':
        segundo_ocr(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'levantar':
        levantar(int(sys.argv[2]), sys.argv[3])
        folhas(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'aplicar':
        aplicar(int(sys.argv[2]), sys.argv[3], sys.argv[4])
    elif cmd == 'pontuacao':
        pontuacao()
