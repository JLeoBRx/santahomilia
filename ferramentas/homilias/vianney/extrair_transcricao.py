#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extrai, da transcrição digitada da edição de 1893 (4 PDFs de uso interno,
guardados fora deste repositório), cada sermão com: cabeçalho (ocasião,
ordem e título, como impressos), epígrafe (versículo latino, tradução e
referência, quando vem destacada), parágrafos e notas de rodapé.

Uso:
  python3 ferramentas/homilias/vianney/extrair_transcricao.py <pasta-dos-pdfs> <saida.json>

Requer PyMuPDF (pip install pymupdf). A leitura usa a geometria das linhas:
  - corpo: margem esquerda ~85 pt, fonte 11-12; a linha que não chega à
    margem direita fecha o parágrafo; um salto vertical grande também;
  - cabeçalho: linhas centralizadas (ou de fonte >= 13) antes do corpo;
  - epígrafe: linhas de fonte 11 no cabeçalho;
  - recuo de primeira linha (tomo 3) também abre parágrafo;
  - chamadas de nota: algarismos sobrescritos, viram [^p.n] (página.número);
  - notas de rodapé: fonte ~10 no pé da página, começando por "n ";
  - número da página: algarismos no rodapé (descartados).
Um sermão começa na página que abre com cabeçalho centralizado que não vai até
a margem direita (ou de fonte >= 13). Exceção:
no 2º sermão de Natal (tomo 1), a transcrição emendou cabeçalho, título e
epígrafe no primeiro parágrafo; o trecho é separado pelas marcas conhecidas.
Nenhuma linha é descartada além dos números de página: o que não se
classifica como cabeçalho ou nota entra no corpo.
"""
import json
import re
import sys
import pymupdf

ESQ = 85.2
MARGEM_DIREITA = 505.0
RODAPE_Y = 750.0


def linhas_da_pagina(page, pn):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            spans = [s for s in l['spans'] if s['text'] != '']
            if not spans or not ''.join(s['text'] for s in spans).strip():
                continue
            texto, tam = '', []
            for s in spans:
                if (s['flags'] & 1) and s['size'] < 9.5 and re.fullmatch(r'\s*\d+\s*', s['text']):
                    texto += '[^%d.%s]' % (pn, s['text'].strip())
                else:
                    texto += s['text']
                    if s['text'].strip():
                        tam.append(s['size'])
            x0, y0, x1, y1 = l['bbox']
            out.append({'t': texto, 'tam': round(max(tam), 1) if tam else 0.0, 'x0': x0, 'x1': x1, 'y': y0})
    out.sort(key=lambda r: (round(r['y'], 1), r['x0']))
    return out


def separar_pagina(page, pn):
    """-> (linhas do texto, notas [(num, texto)]) ; descarta o número da página."""
    corpo, notas = [], []
    for r in linhas_da_pagina(page, pn):
        s = r['t'].strip()
        if r['y'] > RODAPE_Y and re.fullmatch(r'\d+', s):
            continue
        if 9.5 <= r['tam'] <= 10.5 and r['y'] > 300:
            m = re.match(r'(\d+)\s+(.*)', s)
            if m:
                notas.append([m.group(1), m.group(2)])
                continue
            if notas:
                notas[-1][1] += ('' if notas[-1][1].endswith('-') else ' ') + s
                continue
        corpo.append(r)
    return corpo, notas


def centralizada(r):
    return r['x0'] > ESQ + 15


def juntar(linhas):
    txt = ''
    for s in (l.strip() for l in linhas):
        if not txt:
            txt = s
        elif txt.endswith('-') and not txt.endswith(' -'):
            txt += s
        else:
            txt += ' ' + s
    return re.sub(r'[  ]{2,}', ' ', glifos(txt)).strip()


def glifos(txt):
    """A transcrição usa um glifo da fonte Times-Roman sem correspondência Unicode (sai como U+0000; no
    PDF não aparece) depois de números: é o sinal de ordinal. Lido como ° depois de algarismo ("1°") e
    como "e" depois de numeral romano ("XXIIIe dimanche"); "!" seguido dele é o algarismo 1 trocado."""
    txt = re.sub(r'([0-9])\x00', r'\1°', txt)
    txt = re.sub(r'\b([IVXLC]+)\x00', r'\1e', txt)
    txt = txt.replace('!\x00', '1°')
    return re.sub(r'\x00\s*', '', txt)


NOEL_II = re.compile(r'^(POUR LE JOUR DE NOËL)(\(DEUXIÈME SERMON\))(\[\^[\d.]+\])?(Sur le Mystère)(.*)$')


def extrair_tomo(caminho, tomo):
    doc = pymupdf.open(caminho)
    paginas = []
    for pn in range(len(doc)):
        corpo, notas = separar_pagina(doc[pn], pn + 1)
        paginas.append((pn + 1, corpo, notas))
    # onde começa cada item
    inicios = []
    for pn, corpo, _ in paginas:
        if not corpo:
            continue
        r = corpo[0]
        cabecalho = centralizada(r) and r['tam'] >= 11.6 and (r['tam'] >= 13 or r['x1'] < MARGEM_DIREITA)
        if cabecalho or r['tam'] >= 17.5 or (tomo == 1 and NOEL_II.match(r['t'].strip())):
            inicios.append(pn)
    itens = []
    for k, ini in enumerate(inicios):
        fim = inicios[k + 1] - 1 if k + 1 < len(inicios) else len(paginas)
        item = {'tomo': tomo, 'paginas_transcricao': [ini, fim], 'cabecalho': [], 'epigrafe': [], 'paragrafos': [], 'notas': {}}
        estado, par, ant_y = 'cabecalho', [], None

        def fecha():
            nonlocal par
            if par:
                item['paragrafos'].append(juntar(par))
            par = []
        for pn, corpo, notas in paginas[ini - 1:fim]:
            ant_y = None
            for r in corpo:
                s = r['t'].strip()
                if estado == 'cabecalho':
                    m = NOEL_II.match(s) if tomo == 1 else None
                    if m:  # cabeçalho, título e começo da epígrafe emendados na transcrição
                        item['cabecalho'] += [m.group(1), m.group(2) + (m.group(3) or ''), m.group(4)]
                        item['epigrafe'].append(m.group(5).strip())
                        estado = 'epigrafe_emendada'
                        continue
                    if 10.5 <= r['tam'] < 11.6:
                        item['epigrafe'].append(s)
                        continue
                    if centralizada(r) or r['tam'] >= 13:
                        item['cabecalho'].append(s)
                        continue
                    estado = 'corpo'
                if estado == 'epigrafe_emendada':
                    # a epígrafe continua até a referência entre parênteses; o corpo vem logo depois, na mesma linha
                    m = re.match(r'^(.*?\(S\. Luc, II, 11\.\))(.*)$', s)
                    if m:
                        item['epigrafe'].append(m.group(1).strip())
                        resto = m.group(2).strip()
                        estado = 'corpo'
                        if resto:
                            par.append(resto)
                        ant_y = r['y']
                    else:
                        item['epigrafe'].append(s)
                    continue
                # corpo
                if centralizada(r) and r['tam'] >= 13:
                    fecha()
                    item['paragrafos'].append('@@SECAO ' + s)
                    ant_y = r['y']
                    continue
                if par and ant_y is not None and r['y'] - ant_y > 20:
                    fecha()
                if par and centralizada(r) and r['x1'] >= MARGEM_DIREITA:
                    fecha()  # recuo de primeira linha: parágrafo novo
                par.append(r['t'])
                ant_y = r['y']
                if r['x1'] < MARGEM_DIREITA:
                    fecha()
            for n, txt in notas:
                item['notas']['%d.%s' % (pn, n)] = txt.strip()
        fecha()
        itens.append(item)
    return itens


def main():
    pasta, saida = sys.argv[1], sys.argv[2]
    todos = []
    for t in (1, 2, 3, 4):
        todos += extrair_tomo('%s/transcricao-1893_tome_%d.pdf' % (pasta, t), t)
    json.dump(todos, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('itens:', len(todos))


if __name__ == '__main__':
    main()
