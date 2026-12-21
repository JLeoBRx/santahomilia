#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Confere o texto de trabalho de cada sermão (transcrição da edição de 1893)
com a edição de 1883 (digitalização da Bibliothèque Saint Libère, com OCR),
palavra por palavra.

Uso:
  python3 ferramentas/homilias/vianney/colacionar_1883.py <sermoes.json> <pasta-dos-pdfs-1883> <saida.json>

<sermoes.json>: lista de sermões {codigo, tomo, inedito, texto} (texto = epígrafe + parágrafos).
Para cada sermão da edição de 1883 (os inéditos de 1893 não estão nela):
  1. acha as páginas do sermão na digitalização (pela abertura do texto);
  2. alinha as palavras (sem acento e sem caixa) com difflib;
  3. classifica cada diferença:
     - ruido-ocr: palavras parecidas (OCR errou letras), lixo do OCR, cabeçalhos
       e números de página da digitalização;
     - variante: palavras diferentes nos dois lados (a conferir);
     - falta-na-transcricao: trecho de 6+ palavras que está em 1883 e não na transcrição;
     - falta-em-1883: trecho de 6+ palavras que está na transcrição e não em 1883.
Nada é corrigido aqui: o resultado é a lista do que conferir.
"""
import difflib
import json
import re
import sys
import unicodedata
import pymupdf


def norm_palavra(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return w.replace('œ', 'oe').replace('æ', 'ae')


TOKEN = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+|\d+")


def tokens(texto):
    texto = re.sub(r'\[\^[\d.]+\]', ' ', texto)
    texto = re.sub(r'-\s*\n\s*', '', texto)
    out = []
    for m in TOKEN.finditer(texto):
        out.append((norm_palavra(m.group(0)), m.group(0)))
    return out


def distancia(a, b):
    """distância de edição (Levenshtein)"""
    if abs(len(a) - len(b)) > 3:
        return 99
    ant = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(ant[j] + 1, cur[j - 1] + 1, ant[j - 1] + (ca != cb)))
        ant = cur
    return ant[-1]


def parecida(a, b):
    """mesma palavra com erro de OCR: uma letra trocada nas curtas; 60% de semelhança nas longas"""
    if a == b:
        return True
    if max(len(a), len(b)) <= 4:
        return distancia(a, b) <= 1
    return distancia(a, b) <= 2 or difflib.SequenceMatcher(None, a, b).ratio() >= 0.6


PALAVRAS_DE_PAGINA = {'sermons', 'cure', 'd', 'ars', 'tome', 'sur', 'le', 'la'}
VOCABULARIO = set()  # palavras da transcrição (preenchido em main): o que não está nele é lixo do OCR


def classe_ocr(texto):
    """reduz as letras que o OCR costuma confundir a uma mesma classe"""
    t = texto.replace('rn', 'm').replace('ii', 'u')
    return t.translate(str.maketrans({'c': 'e', 'o': 'e', 'i': 'l', '1': 'l', 't': 'l', 'I': 'l', 'u': 'n', 'v': 'l', 'h': 'b', 'f': 'l'}))


def mesmo_texto(ta, tb):
    """os dois lados, colados, são a mesma sequência com erros de OCR"""
    a, b = ''.join(ta), ''.join(tb)
    if not a or not b:
        return False
    if classe_ocr(a) == classe_ocr(b):
        return True
    return distancia(a, b) <= max(1, len(a) // 5)


def lixo(w):
    return bool(re.search(r'\d', w)) or len(w) == 1 and w not in 'aoy'


def classificar(trans, ocr, pag_de_ocr):
    a = [t[0] for t in trans]
    b = [t[0] for t in ocr]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    res = {'iguais': 0, 'ruido': 0, 'itens': []}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            res['iguais'] += i2 - i1
            continue
        ta = [w for w in a[i1:i2]]
        tb = [w for w in b[j1:j2]]
        limpo_b = [w for w in tb if not lixo(w)]
        ctx = ' '.join(t[1] for t in trans[max(0, i1 - 6):i1]) + ' ⟨' + ' '.join(t[1] for t in trans[i1:i2]) + '⟩ ' + ' '.join(t[1] for t in trans[i2:i2 + 6])
        item = {'transcricao': ' '.join(t[1] for t in trans[i1:i2]), 'ed1883': ' '.join(t[1] for t in ocr[j1:j2]),
                'contexto': ctx.strip(), 'pagina_1883_pdf': pag_de_ocr[j1] if j1 < len(pag_de_ocr) else pag_de_ocr[-1]}
        if op == 'replace' and len(ta) == len(tb) and all(parecida(x, y) for x, y in zip(ta, tb)):
            res['ruido'] += len(ta)
            continue
        if op == 'replace' and (mesmo_texto(ta, tb) or (abs(len(ta) - len(tb)) <= 2 and difflib.SequenceMatcher(None, ''.join(ta), ''.join(tb)).ratio() >= 0.75)):
            res['ruido'] += max(len(ta), len(tb))  # palavras coladas/separadas ou letras trocadas pelo OCR
            continue
        if op == 'replace' and any(w not in VOCABULARIO for w in tb) and len(tb) <= 3 and len(ta) <= 3:
            res['ruido'] += max(len(ta), len(tb))  # o lado de 1883 tem palavra que não existe: lixo do OCR
            continue
        if op == 'insert':  # só em 1883
            conhecidas = [w for w in limpo_b if w in VOCABULARIO]
            if len(conhecidas) < 6 or len(conhecidas) < 0.7 * len(limpo_b) or all(w in PALAVRAS_DE_PAGINA for w in limpo_b):
                res['ruido'] += len(tb)
                continue
            item['tipo'] = 'falta-na-transcricao'
        elif op == 'delete':  # só na transcrição
            if len(ta) < 6:
                item['tipo'] = 'variante' if len(ta) >= 1 else None
                if len(ta) <= 1:
                    item['tipo'] = 'variante-pequena'
            else:
                item['tipo'] = 'falta-em-1883'
        else:
            if not limpo_b:
                res['ruido'] += len(tb)
                continue
            item['tipo'] = 'variante' if max(len(ta), len(tb)) < 6 else 'trecho-divergente'
        res['itens'].append(item)
    return res


def paginas_ocr(pdf):
    """-> [(corpo, notas)] por página: sem o cabeçalho de página (topo) e com as notas
    (fonte menor que a do corpo) à parte."""
    import statistics
    doc = pymupdf.open(pdf)
    out = []
    for i in range(len(doc)):
        linhas = []
        for b in doc[i].get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [x for x in l['spans'] if x['text'].strip()]
                if sp:
                    linhas.append((l['bbox'][1], statistics.median([x['size'] for x in sp]), ''.join(x['text'] for x in l['spans'])))
        if not linhas:
            out.append(('', ''))
            continue
        corpo_tam = statistics.median([t for y, t, _ in linhas]) or 1
        corpo, notas = [], []
        for y, t, txt in sorted(linhas):
            if y < 35:
                continue  # cabeçalho de página
            (notas if t < 0.82 * corpo_tam and y > 250 else corpo).append(txt)
        out.append(('\n'.join(corpo), '\n'.join(notas)))
    return out


def main():
    sermoes = json.load(open(sys.argv[1], encoding='utf-8'))
    for s in sermoes:
        VOCABULARIO.update(w for w, _ in tokens(s['texto']))
    pasta = sys.argv[2]
    import glob
    ocr = {}
    for t in (1, 2, 3, 4):
        f = glob.glob('%s/Sermons_du_venerable*tome_%d)*.pdf' % (pasta, t))[0]
        ocr[t] = paginas_ocr(f)
    # tokens por página, para localizar
    tok_pag = {t: [[w for w, _ in tokens(p[0])] for p in ocr[t]] for t in ocr}
    saida = []
    por_tomo = {}
    for s in sermoes:
        if s['inedito']:
            continue
        por_tomo.setdefault(s['tomo'], []).append(s)
    for t, lista in por_tomo.items():
        # página de início de cada sermão: onde aparecem mais 6-gramas da abertura
        inicios = []
        ini_busca = 0
        for s in lista:
            tw = [w for w, _ in tokens(s.get('corpo') or s['texto'])][:60]
            alvo = {' '.join(tw[i:i + 6]) for i in range(len(tw) - 5)}
            melhor, pg = -1, None
            for p in range(ini_busca, len(tok_pag[t])):
                pw = tok_pag[t][p]
                g = {' '.join(pw[i:i + 6]) for i in range(len(pw) - 5)}
                sc = len(alvo & g)
                if sc > melhor:
                    melhor, pg = sc, p
            inicios.append(pg)
            ini_busca = pg
        # fim: início do próximo; o último vai até as notas finais do tomo
        notas_ini = next((p for p in range(inicios[-1] + 1, len(ocr[t])) if re.search(r'^\s*(NOTES?|Notes justificatives)\b', ocr[t][p][0], re.M)), len(ocr[t]))
        for k, s in enumerate(lista):
            p0 = inicios[k]
            p1 = inicios[k + 1] if k + 1 < len(lista) else notas_ini
            p1 = max(p1, p0 + 1)
            trans = tokens(s['texto'])
            o, pags = [], []
            texto_paginas = ''
            marcas = []
            for p in range(p0, p1 + (1 if k + 1 < len(lista) else 0)):
                marcas.append((len(texto_paginas), p + 1))
                texto_paginas += ocr[t][p][0] + '\n'
            # tokens do trecho inteiro (une palavras hifenizadas entre páginas), com a página de cada um
            for m in TOKEN.finditer(re.sub(r'-\s*\n\s*', '', texto_paginas)):
                pass
            corrido = re.sub(r'\[\^[\d.]+\]', ' ', texto_paginas)
            pos = 0
            for linha in corrido.split('\n'):
                pos += len(linha) + 1
            tk = tokens(texto_paginas)
            o = tk
            # página aproximada de cada token: proporcional à posição no texto
            tot = max(1, len(tk))
            npag = max(1, len(marcas))
            pags = [marcas[min(npag - 1, int(i * npag / tot))][1] for i in range(len(tk))]
            r = classificar(trans, o, pags)
            # cabeçalho do sermão em 1883 (antes da primeira palavra em comum): não é falta
            if r['itens'] and r['itens'][0].get('tipo') in ('falta-na-transcricao', 'trecho-divergente') and r['itens'][0]['transcricao'] == '':
                r['ruido'] += len(r['itens'][0]['ed1883'].split())
                r['itens'] = r['itens'][1:]
            total = len(trans)
            saida.append({'codigo': s['codigo'], 'tomo': t, 'paginas_1883_pdf': [p0 + 1, p1 + (0 if k + 1 < len(lista) else 0)],
                          'palavras': total, 'iguais': r['iguais'], 'ruido_ocr': r['ruido'],
                          'cobertura': round(100 * (r['iguais'] + r['ruido']) / max(1, total), 1), 'itens': r['itens']})
    json.dump(saida, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    from collections import Counter
    c = Counter(i['tipo'] for s in saida for i in s['itens'])
    print('sermões conferidos:', len(saida), '| itens por tipo:', dict(c))


if __name__ == '__main__':
    main()
