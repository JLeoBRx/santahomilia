#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Revisão do texto francês de Vianney pela edição de 1883 (edição de referência), tomo a tomo.

  preparar <tomo> <saida-dir>
      Alinha cada sermão do tomo (frances/vNN.txt: epígrafe e parágrafos) com as palavras da
      digitalização de 1883 (com a posição de cada palavra na página), separa o ruído do OCR
      e, para cada diferença que sobra, grava em <saida-dir>/itens.json: o trecho do texto de
      trabalho, o trecho do OCR, a leitura proposta de 1883 e o recorte da página. Monta
      folhas de conferência (PNG) com os recortes, para conferir cada diferença na imagem.

  aplicar <tomo> <saida-dir> <decisoes.json>
      Aplica as decisões: por padrão, a leitura proposta de 1883 quando 1883 tem texto naquele
      ponto; quando 1883 não tem nada ali, mantém o texto de trabalho, a menos que a decisão
      diga "1883" (apagar). Cada troca é registrada em dados/homilias/vianney/revisao-1883/tomoN.json
      (antes, depois, página, motivo); as leituras substituídas ficam como variantes.

  montar <tomo> <pasta-da-passada> <decisoes.tsv> <saida-dir>
      Monta os itens da aplicação quando as decisões cobrem só parte de uma passada (a ou b) e incluem
      itens do levantamento: hífens no meio da palavra (tomo 4, 1C2-04), acentos e palavras juntas ou
      separadas (tomo 4, 1C2-05), cada um com o seu tipo e a sua leitura de 1883; depois,
      aplicar <tomo> <saida-dir>.

Decisões (TSV): id, ação e até três argumentos. A = leitura de 1883; T = texto tirado da imagem;
S = trocar arg1 por arg2 (motivo em arg3); H = tirar o hífen interno de uma palavra (trocar arg1 por arg2),
quando a imagem de 1883 mostra que ele é resto de quebra de linha; M = manter; X = junto com outro item;
R = remetido a outra tarefa da etapa (arg1), mantido o texto até lá; D = em dúvida (mantido).
"""
import json
import os
import re
import statistics
import sys
import unicodedata

import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import colacionar_1883 as C  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
PDF = os.path.join(RAIZ, 'Homilia dos Santos', 'Homilia de Santos', 'São João Maria Vianney (1786–1859)')
LETRAS = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+|\d+")


def ler_sermao(cod):
    """-> (cabeçalho do arquivo, blocos [(rótulo, texto)])"""
    t = open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()
    partes = t.split('\n\n')
    return partes


def blocos_conferidos(partes):
    """índices das partes que entram na conferência (epígrafe e parágrafos) e o texto de cada uma"""
    out = []
    for k, p in enumerate(partes):
        linhas = p.split('\n')
        if linhas[0] in ('@epigrafe',) or linhas[0].startswith('@paragrafo '):
            out.append((k, linhas[0], '\n'.join(linhas[1:])))
    return out


def tokens_trans(partes):
    """tokens normalizados do texto de trabalho, com (parte, início e fim da palavra inteira)"""
    toks = []
    for k, rot, txt in blocos_conferidos(partes):
        base = len(rot) + 1  # o texto começa depois do rótulo e da quebra de linha
        limpo = re.sub(r'\[\^[\d?]+\]', lambda m: ' ' * len(m.group(0)), txt)
        for w in re.finditer(r'\S+', limpo):
            for m in LETRAS.finditer(w.group(0)):
                toks.append({'n': C.norm_palavra(m.group(0)), 'parte': k, 'ini': base + w.start(), 'fim': base + w.end(), 'rot': rot})
    return toks


def palavras_1883(doc, p0, p1):
    """palavras do corpo do texto (sem cabeçalho de página e sem notas), com página e caixa.
    Junta as palavras cortadas por hífen no fim da linha quando a junção é palavra conhecida
    e lê como "!" o "1"/"l"/"I" solto que o OCR põe no lugar do ponto de exclamação."""
    out = []
    for pg in range(p0 - 1, p1):
        ws = doc[pg].get_text('words')
        if not ws:
            continue
        alt = statistics.median([w[3] - w[1] for w in ws]) or 1
        pag = []
        H = doc[pg].rect.height
        # notas de rodapé: o bloco final de linhas de letra menor (a epígrafe, também menor, vem antes do corpo e fica)
        linhas = {}
        for w in ws:
            if 35 <= w[1] <= H - 40:
                linhas.setdefault((w[5], w[6]), []).append(w)
        ordem = sorted(linhas.values(), key=lambda ls: min(x[1] for x in ls))
        notas = set()
        for ls in reversed(ordem):
            if max(x[3] - x[1] for x in ls) < 0.8 * alt:
                notas.add((ls[0][5], ls[0][6]))
            else:
                break
        for x0, y0, x1, y1, txt, b, l, n in ws:
            if y0 < 35 or y0 > H - 40:  # cabeçalho corrente e assinatura do caderno
                continue
            if (b, l) in notas:
                continue
            pag.append({'p': pg + 1, 'bbox': [(x0, y0, x1, y1)], 'linha': (b, l), 't': txt})
        k = 0
        while k < len(pag):
            w = pag[k]
            prox = pag[k + 1] if k + 1 < len(pag) else None
            if (prox and w['t'].endswith('-') and len(w['t']) > 1 and prox['linha'] != w['linha']
                    and prox['t'][:1].islower()):
                junto = w['t'][:-1] + prox['t']
                base = re.match(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ’']+", junto)
                if base and C.norm_palavra(base.group(0).split("'")[-1].split('’')[-1]) in C.VOCABULARIO:
                    w = {'p': w['p'], 'bbox': w['bbox'] + prox['bbox'], 'linha': prox['linha'], 't': junto}
                    k += 1
            if w['t'] in ('1', 'l', 'I') and out and out[-1]['t'][-1:].isalpha():
                w = dict(w, t='!')
            out.append(w)
            k += 1
    return out


def tokens_ocr(palavras):
    toks = []
    for i, w in enumerate(palavras):
        for m in LETRAS.finditer(w['t']):
            toks.append({'n': C.norm_palavra(m.group(0)), 'w': i})
    return toks


def vocabulario_superficie():
    """forma normalizada -> forma mais frequente no texto de trabalho (para restaurar acentos)"""
    from collections import Counter
    cont = {}
    for f in os.listdir(os.path.join(V, 'frances')):
        if not f.startswith('v') or f.startswith('v00'):
            continue
        for m in LETRAS.finditer(open(os.path.join(V, 'frances', f), encoding='utf-8').read()):
            w = m.group(0)
            cont.setdefault(C.norm_palavra(w), Counter())[w.lower()] += 1
    return {k: c.most_common(1)[0][0] for k, c in cont.items()}


def convencoes(t):
    """grafia do texto de trabalho: apóstrofo tipográfico e espaço antes de ; : ! ?"""
    t = t.replace("'", '’')
    t = re.sub(r'\bM\. ?F\.', 'M.F.', t)  # o texto de trabalho escreve "M.F."
    t = re.sub(r'\s*([;:!?])', r' \1', t)
    return re.sub(r'\s+', ' ', t).strip()


SUPERFICIES = set()


def proposta(palavras_ocr, superficie):
    """leitura de 1883 proposta: palavras do OCR, com a grafia (acentos) do vocabulário quando reconhecida
    (só quando a forma lida pelo OCR não existe no vocabulário: "a" fica "a", não vira "à")"""
    if not SUPERFICIES:
        for f in os.listdir(os.path.join(V, 'frances')):
            if f.startswith('v') and not f.startswith('v00'):
                SUPERFICIES.update(m.group(0).lower() for m in LETRAS.finditer(open(os.path.join(V, 'frances', f), encoding='utf-8').read()))
    out = []
    for w in palavras_ocr:
        def troca(m):
            s = m.group(0)
            n = C.norm_palavra(s)
            if n in superficie and not s.isdigit() and s.lower() not in SUPERFICIES:
                f = superficie[n]
                if s.isupper() and len(s) > 1:
                    return f.upper()
                return f[0].upper() + f[1:] if s[0].isupper() else f
            return s
        out.append(LETRAS.sub(troca, w['t']))
    return convencoes(' '.join(out))


def so_pontuacao(t):
    return not LETRAS.search(t) and not t.startswith('[^')


def classificar_op(op, ta, tb):
    """mesma triagem de colacionar_1883: devolve None (ruído) ou o tipo"""
    limpo_b = [w for w in tb if not C.lixo(w)]
    if op == 'replace' and len(ta) == len(tb) and all(C.parecida(x, y) for x, y in zip(ta, tb)):
        return None
    if op == 'replace' and (C.mesmo_texto(ta, tb) or (abs(len(ta) - len(tb)) <= 2 and C.difflib.SequenceMatcher(None, ''.join(ta), ''.join(tb)).ratio() >= 0.75)):
        return None
    if op == 'replace' and any(w not in C.VOCABULARIO for w in tb) and len(tb) <= 3 and len(ta) <= 3:
        return None
    if op == 'insert':
        if tb and len(tb) < 6 and all(w in C.VOCABULARIO and not C.lixo(w) for w in tb):
            return 'variante-pequena' if len(tb) == 1 else 'variante'  # palavras que só 1883 tem
        conhecidas = [w for w in limpo_b if w in C.VOCABULARIO]
        if len(conhecidas) < 6 or len(conhecidas) < 0.7 * len(limpo_b):
            return None
        return 'falta-na-transcricao'
    if op == 'delete':
        return 'variante-pequena' if len(ta) <= 1 else ('variante' if len(ta) < 6 else 'falta-em-1883')
    if not limpo_b:
        return None
    return 'variante' if max(len(ta), len(tb)) < 6 else 'trecho-divergente'


def palavra_trocada(op, ta, tb):
    """segunda passada: troca curta entre palavras reais, que a triagem da primeira passada tomou por ruído do OCR
    (nous × vous, le × les, notre × votre...). Fica de fora o que o OCR explica: as mesmas letras com junção ou
    separação de palavras, e as trocas de letras que ele costuma confundir (classe_ocr)."""
    if op != 'replace' or classificar_op(op, ta, tb) is not None:
        return None
    if not (len(ta) <= 3 and len(tb) <= 3):
        return None
    if not all(w in C.VOCABULARIO and not C.lixo(w) for w in ta + tb):
        return None
    def classe(x):  # outras confusões do OCR desta digitalização: cl × d, j × l, ii × il
        return C.classe_ocr(x.replace('cl', 'd').replace('j', 'l').replace('ii', 'il'))
    if ''.join(ta) == ''.join(tb) or classe(''.join(ta)) == classe(''.join(tb)):
        return None
    return 'palavra-trocada'


def recortar(a, b, n=3):
    """posição, no OCR, do começo e do fim do sermão: a primeira sequência de n palavras iguais
    entre as 12 primeiras do texto de trabalho, e a última entre as 12 últimas"""
    ini, fim = 0, len(b)
    margem = max(300, len(b) // 6)  # o começo e o fim só podem estar perto das pontas do OCR
    achou = False
    for k in range(0, 12):
        alvo = a[k:k + n]
        for j in range(min(len(b) - n + 1, margem)):
            if b[j:j + n] == alvo:
                ini, achou = max(0, j - k), True
                break
        if achou:
            break
    achou = False
    for k in range(0, 12):
        alvo = a[len(a) - n - k:len(a) - k]
        for j in range(len(b) - n, max(ini, len(b) - margem), -1):
            if b[j:j + n] == alvo:
                fim, achou = min(len(b), j + n + k), True
                break
        if achou:
            break
    # se o fim achado deixa muitas palavras de 1883 de fora, o trecho achado não era o fim do sermão
    # (o final difere entre as edições): compara até o fim das páginas do sermão
    if len(b) - fim > 40:
        fim = len(b)
    return ini, fim


def montar_itens(cod, partes, doc, pags, superficie, n_ini, passada='a'):
    tt = tokens_trans(partes)
    texto = '\n\n'.join(partes)
    base = [0]
    for p in partes[:-1]:
        base.append(base[-1] + len(p) + 2)
    pal = palavras_1883(doc, pags[0], pags[1])
    to = tokens_ocr(pal)
    a = [x['n'] for x in tt]
    b_todo = [x['n'] for x in to]
    j0, j9 = recortar(a, b_todo)
    to = to[j0:j9]
    b = b_todo[j0:j9]
    sm = C.difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            ops.append(['equal', i1, i2, j1, j2, None])
            continue
        tipo = classificar_op(op, a[i1:i2], b[j1:j2]) if passada == 'a' else palavra_trocada(op, a[i1:i2], b[j1:j2])
        ops.append([op, i1, i2, j1, j2, tipo])
    # junta diferenças vizinhas (separadas por até 2 palavras iguais, no mesmo bloco)
    grupos = []
    for k, o in enumerate(ops):
        if o[0] == 'equal' or o[5] is None:
            continue
        if grupos:
            g = grupos[-1]
            entre = ops[g['ult'] + 1:k]
            if (all(e[0] == 'equal' for e in entre) and sum(e[2] - e[1] for e in entre) <= 2
                    and tt[min(o[1], len(tt) - 1)]['parte'] == tt[min(g['i1'], len(tt) - 1)]['parte']):
                g.update(i2=o[2], j2=o[4], ult=k, tipos=g['tipos'] + [o[5]])
                continue
        grupos.append({'i1': o[1], 'i2': o[2], 'j1': o[3], 'j2': o[4], 'ult': k, 'tipos': [o[5]]})
    itens = []
    for g in grupos:
        i1, i2, j1, j2 = g['i1'], g['i2'], g['j1'], g['j2']
        tipos = g['tipos']
        tipo = tipos[0] if len(tipos) == 1 else ('trecho-divergente' if max(i2 - i1, j2 - j1) >= 6 else 'variante')
        # palavras inteiras: se o trecho começa ou termina no meio de uma palavra (de um lado ou do outro),
        # estende-o pelas partes iguais da palavra ("tombez sur nous" × "tombez-nous dessus")
        def mesma_palavra_t(x, y):
            return 0 <= x < len(tt) and 0 <= y < len(tt) and tt[x]['parte'] == tt[y]['parte'] and tt[x]['ini'] == tt[y]['ini']
        def mesma_palavra_o(x, y):
            return 0 <= x < len(to) and 0 <= y < len(to) and to[x]['w'] == to[y]['w']
        while i1 > 0 and j1 > 0 and a[i1 - 1] == b[j1 - 1] and (mesma_palavra_t(i1 - 1, i1) or mesma_palavra_o(j1 - 1, j1)):
            i1, j1 = i1 - 1, j1 - 1
        while i2 < len(tt) and j2 < len(to) and a[i2] == b[j2] and (mesma_palavra_t(i2 - 1, i2) or mesma_palavra_o(j2 - 1, j2)):
            i2, j2 = i2 + 1, j2 + 1
        if i2 > i1:
            parte = tt[i1]['parte']
            ini = tt[i1]['ini']
            # o trecho pode atravessar parágrafos: "fim" é contado a partir do início do primeiro
            fim = base[tt[i2 - 1]['parte']] - base[parte] + tt[i2 - 1]['fim']
        else:  # só em 1883: entra antes da palavra i1 (ou depois da última)
            if i1 < len(tt):
                ref = tt[i1]
                parte, ini, fim = ref['parte'], ref['ini'], ref['ini']
            else:
                ref = tt[-1]
                parte, ini, fim = ref['parte'], ref['fim'], ref['fim']
        txt = texto[base[parte]:]
        # pontuação solta logo depois do trecho entra no trecho
        if fim > ini:
            m = re.match(r'([ \u00a0]+[^\sA-Za-zÀ-ÖØ-öø-ÿŒœÆæ0-9\[@]+)+', txt[fim:])
            if m:
                fim += m.end()
        if j2 > j1:
            wc, wd = to[j1]['w'], to[j2 - 1]['w']
            while wd + 1 < len(pal) and so_pontuacao(pal[wd + 1]['t']):
                wd += 1
            pal_ocr = pal[wc:wd + 1]
            ponto = None
        else:
            wc = to[j1]['w'] if j1 < len(to) else to[-1]['w'] + 1
            wd = wc - 1
            pal_ocr = []
            ponto = wc - 1  # a diferença fica entre a palavra wc-1 e a wc
        ctx0, ctx1 = max(0, min(wc, wd + 1) - 1), min(len(pal) - 1, max(wd, wc) + 1)
        rot = txt.split('\n')[0]
        com = len(rot) + 1
        itens.append({'id': '%s-%s%03d' % (cod, '' if passada == 'a' else passada, n_ini + len(itens) + 1), 'codigo': cod, 'tipo': tipo, 'parte': parte, 'bloco': rot,
                      'atravessa': '\n\n' in txt[ini:fim],
                      'ini': ini, 'fim': fim, 'antes': txt[ini:fim],
                      'ocr': ' '.join(w['t'] for w in pal_ocr),
                      'proposta': proposta(pal_ocr, superficie) if pal_ocr else '',
                      'ctx_trabalho': [txt[max(com, ini - 70):ini].replace('\n', ' '), txt[fim:fim + 70].replace('\n', ' ')],
                      'ctx_ocr': [' '.join(w['t'] for w in pal[ctx0:min(wc, wd + 1)]), ' '.join(w['t'] for w in pal[max(wd, wc - 1) + 1:ctx1 + 1])],
                      'marcar': [[p, list(bb)] for w in pal_ocr for p, bb in [(w['p'], x) for x in w['bbox']]],
                      'ponto': ([pal[ponto]['p'], list(pal[ponto]['bbox'][-1])] if ponto is not None and 0 <= ponto < len(pal) else None),
                      'recorte': [[w['p'], list(x)] for w in pal[ctx0:ctx1 + 1] for x in w['bbox']],
                      'padrao': '1883' if pal_ocr else 'manter'})
    return itens


def preparar(tomo, saida, passada='a'):
    from collections import Counter
    os.makedirs(saida, exist_ok=True)
    cat = json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']
    for f in os.listdir(os.path.join(V, 'frances')):
        if f.startswith('v') and not f.startswith('v00'):
            for m in LETRAS.finditer(open(os.path.join(V, 'frances', f), encoding='utf-8').read()):
                C.VOCABULARIO.add(C.norm_palavra(m.group(0)))
    superficie = vocabulario_superficie()
    pdf = [n for n in os.listdir(PDF) if n.startswith('Sermons_du_venerable') and '(tome_%d)' % tomo in n][0]
    doc = pymupdf.open(os.path.join(PDF, pdf))
    itens = []
    for s in cat:
        if s['tomo'] != tomo or s['inedito']:
            continue
        itens += montar_itens(s['codigo'], ler_sermao(s['codigo']), doc, s['paginas_1883_pdf'], superficie, 0, passada)
    json.dump(itens, open(os.path.join(saida, 'itens.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    folhas = desenhar(doc, itens, saida)
    print('itens:', len(itens), dict(Counter(i['tipo'] for i in itens)), '| folhas:', folhas)


def desenhar(doc, itens, saida, altura=2000, prefixo='folha'):
    from PIL import Image, ImageDraw, ImageFont
    fonte = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
    fonte_b = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    LARG, ZOOM = 1100, 1.6
    blocos = []
    for it in itens:
        por_pag = {}
        for p, bb in it['recorte'] + it['marcar'] + ([it['ponto']] if it['ponto'] else []):
            por_pag.setdefault(p, []).append(bb)
        imgs = []
        for p, bbs in sorted(por_pag.items()):
            pg = doc[p - 1]
            y0, y1 = max(0, min(b[1] for b in bbs) - 3), min(pg.rect.height, max(b[3] for b in bbs) + 3)
            clip = pymupdf.Rect(0, y0, pg.rect.width, y1)
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), clip=clip)
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            d = ImageDraw.Draw(im)
            for q, b in it['marcar']:
                if q == p:
                    d.rectangle([(b[0] - 2) * ZOOM, (b[1] - y0 - 1) * ZOOM, (b[2] + 2) * ZOOM, (b[3] - y0 + 1) * ZOOM], outline=(220, 0, 0), width=2)
            if it['ponto'] and it['ponto'][0] == p:
                b = it['ponto'][1]
                d.rectangle([(b[2] + 1) * ZOOM, (b[1] - y0) * ZOOM, (b[2] + 4) * ZOOM, (b[3] - y0) * ZOOM], fill=(0, 90, 255))
            if im.width > LARG:
                im = im.resize((LARG, int(im.height * LARG / im.width)))
            imgs.append(im)
        def corta(s, n):
            return s if len(s) <= n else s[:n - 1] + '…'
        l1 = '%s  [%s] %s · pág. %s' % (it['id'], it['tipo'], it['bloco'], ','.join(str(p) for p in sorted(por_pag)))
        l2 = 'T: …%s⟦%s⟧%s…' % (corta(it['ctx_trabalho'][0], 40)[-40:], it['antes'] or '∅', corta(it['ctx_trabalho'][1], 40))
        l3 = '1883 → «%s»' % (it['proposta'] or '∅ (nada)')
        h = 22 * 3 + 6 + sum(im.height for im in imgs) + 6
        bloco = Image.new('RGB', (LARG, h), 'white')
        d = ImageDraw.Draw(bloco)
        d.text((6, 2), l1, fill=(0, 0, 160), font=fonte_b)
        d.text((6, 24), corta(l2, 125), fill=(150, 0, 0), font=fonte)
        d.text((6, 46), corta(l3, 125), fill=(0, 110, 0), font=fonte_b)
        y = 70
        for im in imgs:
            bloco.paste(im, (0, y))
            y += im.height
        d.line([(0, h - 2), (LARG, h - 2)], fill=(90, 90, 90), width=3)
        blocos.append(bloco)
    grupos, atual = [], []
    for b in blocos:
        if atual and sum(x.height for x in atual) + b.height > altura:
            grupos.append(atual)
            atual = []
        atual.append(b)
    if atual:
        grupos.append(atual)
    n = 0
    indice = []
    for grupo in grupos:
        folha = Image.new('RGB', (LARG, sum(b.height for b in grupo)), 'white')
        y = 0
        for b in grupo:
            folha.paste(b, (0, y))
            y += b.height
        n += 1
        folha.save(os.path.join(saida, '%s-%03d.png' % (prefixo, n)))
    k = 0
    for i, grupo in enumerate(grupos, 1):
        indice.append({'folha': i, 'itens': [it['id'] for it in itens[k:k + len(grupo)]]})
        k += len(grupo)
    json.dump(indice, open(os.path.join(saida, prefixo + 's.json'), 'w'), indent=0)
    return n


def ler_decisoes(arq):
    """decisões em TSV: id, ação (A, T, S, H, M, X, R, D) e os argumentos (\n nos argumentos = quebra de linha)"""
    dec = {}
    for linha in open(arq, encoding='utf-8'):
        linha = linha.rstrip('\n')
        if not linha or linha.startswith('#'):
            continue
        campos = linha.split('\t')
        args = [c.replace('\\n', '\n') for c in campos[2:]]
        assert campos[0] not in dec, 'decisão repetida: ' + campos[0]
        dec[campos[0]] = {'acao': campos[1], 'args': args}
    return dec


MOTIVOS = {
    'A': 'leitura de 1883, conferida na imagem da página',
    'T': 'leitura de 1883 conferida na imagem (o OCR errou; o texto foi tirado da imagem)',
    'S': 'leitura de 1883 conferida na imagem, com a pontuação de 1883 no trecho',
    'M': 'o texto de trabalho já está de acordo com 1883 (a diferença é erro do OCR)',
    'X': 'resolvido junto com outro item',
    'D': 'em dúvida: mantido o texto de trabalho até decisão do responsável',
    'H': 'hífen interno tirado: na imagem de 1883 a palavra está inteira na linha ou partida só no fim da linha (o hífen do texto de trabalho é resto de quebra de linha)',
    'R': 'remetido a outra tarefa da etapa; mantido o texto de trabalho até lá',
}
CHAMADA = re.compile(r'\[\^[\d?]+\]')


def aplicar(tomo, saida, arq_decisoes, destino=None):
    itens = json.load(open(os.path.join(saida, 'itens.json'), encoding='utf-8'))
    dec = ler_decisoes(arq_decisoes)
    sem = [it['id'] for it in itens if it['id'] not in dec]
    sobra = [k for k in dec if k not in {it['id'] for it in itens}]
    assert not sobra, 'decisões de itens que não existem: %s' % sobra
    if sem:
        print('itens sem decisão:', len(sem), sem[:5])
        return
    por_sermao = {}
    for it in itens:
        por_sermao.setdefault(it['codigo'], []).append(it)
    registro = []
    erros = []
    prontos = {}
    for cod, lista in por_sermao.items():
        partes = ler_sermao(cod)
        base = [0]
        for p in partes[:-1]:
            base.append(base[-1] + len(p) + 2)
        texto = '\n\n'.join(partes)
        ops = []
        for it in lista:
            d = dec[it['id']]
            a, args = d['acao'], d['args']
            ini, fim = base[it['parte']] + it['ini'], base[it['parte']] + it['fim']
            reg = {'id': it['id'], 'codigo': cod, 'bloco': it['bloco'], 'tipo': it['tipo'], 'acao': a,
                   'paginas_1883_pdf': sorted({p for p, _ in it['recorte'] + it['marcar']})}
            if a in ('M', 'X', 'D', 'R'):
                reg.update(antes=it['antes'], depois=it['antes'], ocr=it['ocr'])
                reg['motivo'] = MOTIVOS[a] + ((': ' + args[0]) if args and args[0] else '') + ((' – ' + args[1]) if a == 'R' and len(args) > 1 else '')
                registro.append(reg)
                continue
            if a in ('S', 'H'):
                de, para = args[0], args[1]
                if a == 'H':
                    assert de.replace('-', '') == para.replace('-', '') and de.count('-') == para.count('-') + 1, it['id'] + ': H só tira um hífen'
                achados = [m.start() for m in re.finditer(re.escape(de), texto)]
                if not achados:
                    erros.append('%s: trecho não encontrado: %r' % (it['id'], de))
                    continue
                pos = min(achados, key=lambda x: abs(x - ini))
                if abs(pos - ini) > 600:
                    erros.append('%s: trecho longe do item (%d)' % (it['id'], pos - ini))
                    continue
                ini, fim, novo = pos, pos + len(de), para
                reg['antes'], reg['depois'] = de, para
            else:
                novo = args[0] if a == 'T' else it['proposta']
                if ini == fim and novo:
                    novo = novo + ' '
                reg['antes'], reg['depois'] = it['antes'], (args[0] if a == 'T' else it['proposta'])
            faltam = [c for c in CHAMADA.findall(texto[ini:fim]) if c not in novo]
            if faltam:
                erros.append('%s: a troca apagaria a chamada de nota %s' % (it['id'], faltam))
                continue
            reg['ocr'] = it['ocr']
            reg['motivo'] = MOTIVOS[a] + ((': ' + args[2]) if a in ('S', 'H') and len(args) > 2 else (': ' + args[1]) if a == 'T' and len(args) > 1 else '')
            ops.append((ini, fim, novo, it['id']))
            registro.append(reg)
        ops.sort(reverse=True)
        limite = len(texto) + 1
        for ini, fim, novo, iid in ops:
            if fim > limite:
                erros.append('%s: troca sobreposta a outra' % iid)
                continue
            esq, dir_ = texto[:ini], texto[fim:]
            if not novo.strip():  # trecho apagado: tira um dos dois espaços que ficariam juntos
                novo = ''
                if esq.endswith(' ') and (dir_.startswith(' ') or dir_[:1] in (',', '.', '\n')):
                    esq = esq[:-1]
                elif esq.endswith('\n') and dir_.startswith(' '):
                    dir_ = dir_[1:]
            texto = esq + novo + dir_
            limite = ini
        # parágrafos novos (abertos por uma troca, como em 1883) e renumeração em sequência
        contador = iter(range(1, 10000))
        texto = re.sub(r'(?m)^@paragrafo \d+$', lambda m: '@paragrafo %d' % next(contador), texto)
        if not texto.endswith('\n'):
            texto += '\n'
        prontos[cod] = texto
    if erros:  # nada é gravado se alguma decisão não se aplica
        print('\n'.join(erros))
        return
    alvo = destino or os.path.join(V, 'frances')
    os.makedirs(alvo, exist_ok=True)
    for cod, texto in prontos.items():
        open(os.path.join(alvo, cod + '.txt'), 'w', encoding='utf-8').write(texto)
    registro.sort(key=lambda r: r['id'])
    nome = os.path.basename(arq_decisoes).replace('decisoes-', 'registro-').rsplit('.', 1)[0] + '.json'
    if destino is None:
        os.makedirs(os.path.join(V, 'revisao-1883'), exist_ok=True)
        arq = os.path.join(V, 'revisao-1883', nome)
    else:
        arq = os.path.join(destino, nome)
    json.dump({'_leia': ['Revisão do texto francês pela edição de 1883 (edição de referência), tomo %d.' % tomo,
                         'Cada item é uma diferença achada na conferência do texto de trabalho (transcrição da edição de 1893) com a digitalização de 1883, conferida na imagem da página.',
                         'acao: A = leitura de 1883 aplicada; T = leitura de 1883 tirada da imagem (o OCR errou); S = trecho trocado pela leitura de 1883 com a pontuação de 1883; M = mantido (o texto de trabalho já está de acordo com 1883; a diferença é erro do OCR); X = resolvido junto com outro item; D = em dúvida (mantido até decisão); H = hífen interno tirado (resto de quebra de linha, conferido na imagem de 1883); R = remetido a outra tarefa da etapa (mantido até lá).',
                         '"antes" é a leitura do texto de trabalho (1893): quando foi trocada, fica aqui como variante. "ocr" é o que o OCR leu em 1883. "paginas_1883_pdf" são as páginas do PDF de 1883.'],
               'itens': registro}, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    from collections import Counter
    print('aplicado:', dict(Counter(r['acao'] for r in registro)))


def catalogo(tomo):
    """depois de aplicar: atualiza no catálogo as contagens (parágrafos, notas, palavras) dos sermões revistos,
    registra o estado da revisão e troca a linha @conferencia do cabeçalho de cada arquivo"""
    from collections import Counter, OrderedDict
    if os.path.exists(os.path.join(V, 'revisao-1883', 'camadas-posteriores.json')):
        raise SystemExit('há camadas posteriores à V13 (revisao-1883/camadas-posteriores.json): este comando reescreveria a linha '
                         '@conferencia e o catálogo sem elas; nada mudou')
    arq_cat = os.path.join(V, 'catalogo.json')
    cat = json.load(open(arq_cat, encoding='utf-8'), object_pairs_hook=OrderedDict)
    regs = []
    for nome in sorted(os.listdir(os.path.join(V, 'revisao-1883'))):
        if nome.startswith('registro-tomo%d' % tomo) and nome.endswith('.json'):
            regs.append(('revisao-1883/' + nome, json.load(open(os.path.join(V, 'revisao-1883', nome), encoding='utf-8'))['itens']))
    for s in cat['sermoes']:
        if s['tomo'] != tomo or s['inedito']:
            continue
        cod = s['codigo']
        arq = os.path.join(V, 'frances', cod + '.txt')
        t = open(arq, encoding='utf-8').read()
        linha = '@conferencia revisto pela edição de 1883, cada diferença conferida na imagem da página (%s)' % ', '.join(n for n, _ in regs)
        t = re.sub(r'(?m)^@conferencia .*$', linha, t, count=1)
        open(arq, 'w', encoding='utf-8').write(t)
        pars = re.findall(r'(?m)^@paragrafo \d+\n(.*)$', t)
        s['paragrafos'] = len(pars)
        s['notas'] = len(re.findall(r'(?m)^@nota \d+(?: (?:1883|1893|projeto))?$', t))
        origens = Counter(re.findall(r'(?m)^@nota(?: \d+|-sem-chamada) (1883|1893|projeto)$', t))
        if origens:  # origem das notas (decisão V10; notas_origem.py)
            s['notas_por_origem'] = OrderedDict((o, origens[o]) for o in ('1883', '1893', 'projeto') if origens[o])
        s['palavras'] = len(re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+", ' '.join(pars)))
        cont = Counter(r['acao'] for _, rr in regs for r in rr if r['codigo'] == cod)
        s['revisao_1883'] = OrderedDict([('estado', 'aplicada'), ('registros', [n for n, _ in regs]),
                                         ('diferencas_conferidas', sum(cont.values())),
                                         ('trocadas', cont['A'] + cont['T'] + cont['S']),
                                         ('mantidas_ruido_do_ocr', cont['M']), ('agrupadas', cont['X']), ('em_duvida', cont['D'])])
    json.dump(cat, open(arq_cat, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(arq_cat, 'a', encoding='utf-8').write('\n')
    print('catálogo atualizado (tomo %d)' % tomo)


def manual(tomo, arq_decisoes, destino=None):
    """correções feitas à mão depois das passadas (números de seção, parágrafos partidos pela extração,
    notas): o arquivo de decisões só tem ações S (trocar arg1 por arg2), conferidas na imagem; os itens
    são montados a partir delas e aplicados como os das passadas. Com <destino>, os sermões e o registro
    vão para essa pasta e o repositório não muda (simulação, como na tarefa 1C2-06 do tomo 4)"""
    import tempfile
    dec = ler_decisoes(arq_decisoes)
    itens = []
    for iid, d in dec.items():
        assert d['acao'] == 'S', iid + ': só ações S nas correções manuais'
        cod = iid.split('-')[0]
        partes = ler_sermao(cod)
        achadas = [k for k, p in enumerate(partes) if d['args'][0] in p]
        texto = '\n\n'.join(partes)
        assert texto.count(d['args'][0]) == 1, '%s: o trecho deve aparecer uma vez (%d)' % (iid, texto.count(d['args'][0]))
        k = achadas[0] if achadas else [k for k in range(len(partes)) if d['args'][0].split('\n')[0] in partes[k]][0]
        pag = d['args'][3] if len(d['args']) > 3 else ''
        pos = partes[k].find(d['args'][0].split('\n')[0])
        itens.append({'id': iid, 'codigo': cod, 'tipo': 'correção', 'parte': k, 'bloco': partes[k].split('\n')[0],
                      'ini': pos, 'fim': pos, 'antes': d['args'][0], 'ocr': '', 'proposta': d['args'][1],
                      'recorte': [[int(x), [0, 0, 0, 0]] for x in pag.split(',') if x.strip()] or [[0, [0, 0, 0, 0]]],
                      'marcar': [], 'ponto': None, 'padrao': '1883'})
    pasta = tempfile.mkdtemp()
    json.dump(itens, open(os.path.join(pasta, 'itens.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    aplicar(tomo, pasta, arq_decisoes, destino)


# tipos dos itens do levantamento que montar sabe montar: subcategoria → (tipo do item, leitura de 1883 como proposta?)
TIPOS_LEVANTAMENTO = {
    'hífen no meio da palavra só no texto': ('hífen', False),  # decidido com H (de/para na decisão)
    'acento que distingue palavras ou formas (a/à, fit/fît…)': ('acento', True),
    'duas palavras no texto, uma em 1883': ('palavras juntas ou separadas', True),
    'uma palavra no texto, duas em 1883': ('palavras juntas ou separadas', True),
}


def montar(tomo, pasta_passada, arq_decisoes, saida):
    """itens da aplicação quando as decisões cobrem só uma parte de uma passada e incluem itens do levantamento
    (tomo 4: tarefa 1C2-04, passada a e hífens no meio da palavra; tarefa 1C2-05, passada b, acentos e palavras
    juntas ou separadas). Os itens da passada que têm decisão vêm de <pasta_passada>/itens.json
    (preparar <tomo> <pasta_passada> a|b); os outros vêm de revisao-1883/levantamento-tomoN.json, com a posição
    achada pelo contexto do levantamento no texto de trabalho ainda não corrigido, o tipo dado pela subcategoria
    (TIPOS_LEVANTAMENTO) e, para acentos e palavras juntas ou separadas, a leitura de 1883 alinhada pelo
    levantamento (sinal.ocr1) como proposta. Um hífen no meio da palavra não tem proposta: só se decide com H
    (ou mantém), para que uma decisão A não apague a palavra.
    Grava <saida>/itens.json, que aplicar <tomo> <saida> <decisoes> usa."""
    lev = json.load(open(os.path.join(V, 'revisao-1883', 'levantamento-tomo%d.json' % tomo), encoding='utf-8'))
    da_passada = {x['id']: x for x in json.load(open(os.path.join(pasta_passada, 'itens.json'), encoding='utf-8'))}
    dec = ler_decisoes(arq_decisoes)
    itens = []
    for x in lev['itens']:
        if x['id'] not in dec:
            continue
        if x['id'] in da_passada:
            itens.append(da_passada[x['id']])
            continue
        assert x['subcategoria'] in TIPOS_LEVANTAMENTO, x['id'] + ': montar não monta itens de «%s»' % x['subcategoria']
        tipo, com_proposta = TIPOS_LEVANTAMENTO[x['subcategoria']]
        if not com_proposta:
            assert dec[x['id']]['acao'] not in ('A', 'T'), x['id'] + ': hífen no meio da palavra se decide com H (ou mantém), não com A/T'
        proposta_1883 = x['sinal']['ocr1'] if com_proposta else ''
        assert not com_proposta or proposta_1883.strip(), x['id'] + ': sem leitura de 1883 alinhada'
        partes = ler_sermao(x['sermao'])
        k = [i for i, p in enumerate(partes) if p.split('\n')[0] == x['bloco']][0]
        busca = partes[k].replace('\n', ' ')  # o contexto do levantamento tem as quebras de linha como espaços
        c1 = x['contexto'][1]
        alvo = x['contexto'][0] + x['texto_de_trabalho'] + c1
        while busca.count(alvo) != 1 and c1:  # o contexto pode passar do fim do bloco
            c1 = c1[:-1]
            alvo = x['contexto'][0] + x['texto_de_trabalho'] + c1
        assert busca.count(alvo) == 1, x['id'] + ': trecho não achado uma só vez (o texto já foi corrigido?)'
        ini = busca.find(alvo) + len(x['contexto'][0])
        itens.append({'id': x['id'], 'codigo': x['sermao'], 'tipo': tipo, 'parte': k, 'bloco': x['bloco'], 'ini': ini,
                      'fim': ini + len(x['texto_de_trabalho']), 'antes': x['texto_de_trabalho'], 'ocr': x['sinal']['ocr1'],
                      'proposta': proposta_1883, 'recorte': x['marcar'], 'marcar': [], 'ponto': None, 'padrao': '1883'})
    assert len(itens) == len(dec), 'decisões sem item: %d de %d' % (len(dec) - len(itens), len(dec))
    os.makedirs(saida, exist_ok=True)
    json.dump(itens, open(os.path.join(saida, 'itens.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('itens:', len(itens))


if __name__ == '__main__':
    if sys.argv[1] == 'preparar':
        preparar(int(sys.argv[2]), sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else 'a')
    elif sys.argv[1] == 'aplicar':
        aplicar(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
    elif sys.argv[1] == 'manual':
        manual(int(sys.argv[2]), sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif sys.argv[1] == 'montar':
        montar(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5])
    elif sys.argv[1] == 'catalogo':
        catalogo(int(sys.argv[2]))
