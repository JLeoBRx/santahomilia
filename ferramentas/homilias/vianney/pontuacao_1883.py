#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Passada V13 (pontuação) nos quatro tomos: levantamento, conferência na imagem de 1883 e registro das
decisões. Não altera o texto de trabalho: a aplicação depende de autorização separada.

    python3 ferramentas/homilias/vianney/pontuacao_1883.py levantar PASTA
    python3 ferramentas/homilias/vianney/pontuacao_1883.py folhas TOMO SAIDA
    python3 ferramentas/homilias/vianney/pontuacao_1883.py decidir TOMO DECISOES.tsv
    python3 ferramentas/homilias/vianney/pontuacao_1883.py conferir
    python3 ferramentas/homilias/vianney/pontuacao_1883.py caixa

levantar  lê PASTA/lev-tN.json (levantamento_1883.py levantar N PASTA_OCR2 SAIDA PASTA/lev-tN.json, feito
          sobre o texto atual; o segundo OCR fica fora do repositório) e grava, para cada tomo,
          revisao-1883/pontuacao-tomoN.json com os itens da categoria pontuacao, sem decisão. No tomo 4,
          cada item leva a base que a medida final da 1C2-13 lhe deu (V13: as 421 diferenças de pontuação;
          V18: as de pontuação que o segundo OCR lê como o texto, não vistas na imagem).
folhas    folhas de conferência (fora do repositório): o recorte da linha de 1883 em volta do sinal, com as
          palavras de apoio sublinhadas, e o sinal no texto (T), no OCR 1 (1) e no OCR 2 (2). Grava o nome
          da folha de cada item em revisao-1883/pontuacao-tomoN.json.
decidir   grava as decisões da conferência na imagem. Linhas do TSV (separadas por tabulação):
              folha  NNN                     a folha NNN foi vista: cada item dela, salvo os listados à
                                             parte, recebe «1883» (a imagem mostra o sinal que o OCR 1 leu)
              ID  1883|texto|outra|erro1883|ilegivel|fora  [LEITURA]  [NOTA]
          1883      a imagem mostra o sinal lido pelo OCR 1: a pontuação de 1883 difere da do texto;
          texto     a imagem mostra o sinal do texto de trabalho: não há diferença (erro de leitura do OCR);
          outra     a imagem mostra uma terceira leitura (LEITURA, obrigatória);
          erro1883  erro evidente da edição de 1883 (LEITURA: o que 1883 imprime; NOTA: por que é erro),
                    registrado à parte e não corrigido em silêncio;
          ilegivel  a imagem não permite confirmar: pendência, nada muda;
          fora      não é pontuação (hífen, chamada, numeração, estrutura, palavra): fora da V13 (NOTA).
conferir  confere os registros: os arquivos dos sermões são os do levantamento (nada aplicado), cada
          decisão é válida, e as contagens do resumo batem.
caixa     grava revisao-1883/pontuacao-caixa.json: os itens a aplicar em que a palavra seguinte tem, no OCR 1,
          caixa diferente da do texto (decisão do responsável antes da aplicação; V11 não restaura maiúsculas).
"""
import hashlib
import json
import os
import re
import sys
from collections import Counter, OrderedDict as O

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
RV = os.path.join(V, 'revisao-1883')
TOMOS = (1, 2, 3, 4)
DECISOES = ('1883', 'texto', 'outra', 'erro1883', 'ilegivel', 'fora')
CAMPOS = ('id', 'sermao', 'bloco', 'subcategoria', 'triagem', 'texto_de_trabalho', 'contexto', 'ocr1', 'sinal',
          'pagina_1883_pdf', 'marcar')

LEIA = [
    'Passada V13 (pontuação), fase de levantamento e conferência na imagem de 1883, autorizada na aprovação do tomo 4 '
    '(1C2-16, 2026-12-15). Nenhuma alteração foi aplicada ao texto oficial: a aplicação depende de autorização separada.',
    'Itens: as diferenças de pontuação (sinais , ; : . ! ? … e travessão entre duas palavras que o texto e o OCR 1 têm '
    'seguidas) entre o texto de trabalho e a camada de texto do PDF de 1883 (OCR 1), achadas por '
    'ferramentas/homilias/vianney/levantamento_1883.py sobre o texto atual. O sinal no OCR 2 (tesseract) é só '
    'informação: a concordância dos OCR não prova a leitura de 1883.',
    'Decisões (conferência de cada item na imagem da página): «1883» a imagem mostra o sinal lido pelo OCR 1; «texto» a '
    'imagem mostra o sinal do texto de trabalho (não há diferença); «outra» a imagem mostra uma terceira leitura; '
    '«erro1883» erro evidente de 1883, registrado à parte e não corrigido em silêncio; «ilegivel» a imagem não permite '
    'confirmar (pendência, nada muda); «fora» não é pontuação (hífen, chamada, numeração, estrutura), fora da V13.',
    'Limites da V13: não mudar palavras para resolver pontuação; não mexer em chamadas de nota, numeração ou estrutura; '
    'não confundir pontuação com hífens de composição ou de quebra de linha; a camada de 1893 fica guardada como '
    'variante (camada-1893/); fora da contagem do levantamento ficam os parênteses (V11), as aspas, o espaçamento e o '
    'travessão depois do número de seção.',
]


def sha(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()


def texto(cod):
    return open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()


def caminho(tomo):
    return os.path.join(RV, 'pontuacao-tomo%d.json' % tomo)


def ler(tomo):
    return json.load(open(caminho(tomo), encoding='utf-8'), object_pairs_hook=O)


def gravar(tomo, reg):
    reg['resumo'] = resumo(reg['itens'])
    with open(caminho(tomo), 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')


def resumo(itens):
    dec = Counter(i['decisao'] or 'sem decisão' for i in itens)
    return O([('itens', len(itens)),
              ('por_base', dict(sorted(Counter(i.get('base') or 'V13' for i in itens).items()))),
              ('por_subcategoria', dict(Counter(i['subcategoria'] for i in itens).most_common())),
              ('por_triagem', dict(sorted(Counter(i['triagem'] for i in itens).items()))),
              ('por_decisao', dict(sorted(dec.items()))),
              ('vistos_na_imagem', sum(1 for i in itens if i['decisao'])),
              ('sermoes', len(set(i['sermao'] for i in itens)))])


def levantar(pasta):
    medida = json.load(open(os.path.join(RV, 'medida-tomo4.json'), encoding='utf-8'))
    base4 = {x['id']: x['base'] for x in medida['itens'] if x['categoria'] == 'pontuacao'}
    for tomo in TOMOS:
        L = json.load(open(os.path.join(pasta, 'lev-t%d.json' % tomo), encoding='utf-8'), object_pairs_hook=O)
        itens = []
        for it in L['itens']:
            if it['categoria'] != 'pontuacao':
                continue
            x = O((k, it[k]) for k in CAMPOS)
            x['contexto'] = [it['contexto'][0][-70:], it['contexto'][1][:70]]
            if tomo == 4:
                if it['id'] not in base4:
                    raise SystemExit('%s: item de pontuação fora da medida final da 1C2-13' % it['id'])
                x['base'] = base4[it['id']]
            x['folha'] = None
            x['decisao'] = None
            x['leitura_1883'] = None
            x['nota'] = None
            x['vista_em'] = None
            itens.append(x)
        if tomo == 4 and sorted(base4) != sorted(i['id'] for i in itens):
            raise SystemExit('tomo 4: os itens de pontuação não são os da medida final da 1C2-13')
        sermoes = O((s, sha(texto(s))) for s in sorted(set(i['sermao'] for i in itens), key=lambda c: int(c[1:])))
        sermoes_tomo = [c for c in L['sermoes']] if isinstance(L['sermoes'], list) else list(L['sermoes'])
        reg = O([('_leia', LEIA), ('passada', 'V13'), ('fase', 'levantamento e conferência (sem aplicação)'),
                 ('tomo', tomo), ('data', '2026-12-15'),
                 ('levantamento', 'levantamento_1883.py levantar %d (texto atual; OCR 2 fora do repositório)' % tomo),
                 ('sermoes_do_tomo', len(sermoes_tomo)),
                 ('sha256_texto', sermoes), ('resumo', None), ('itens', itens)])
        gravar(tomo, reg)
        print('tomo %d: %d itens de pontuação em %d sermões' % (tomo, len(itens), len(sermoes)))


def segmentos(marcar):
    linhas = []
    for p, b in marcar:
        cy = (b[1] + b[3]) / 2
        for L in linhas:
            if L['p'] == p and abs(L['cy'] - cy) < 5:
                L['bb'].append(b)
                break
        else:
            linhas.append({'p': p, 'cy': cy, 'bb': [b]})
    return linhas


def folhas(tomo, saida):
    import pymupdf  # noqa: F401
    from PIL import Image, ImageDraw, ImageFont
    import parenteses_1883 as P
    os.makedirs(saida, exist_ok=True)
    reg = ler(tomo)
    doc = P.documento(tomo)
    fonte = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
    ZOOM, COL, LARG, ALT, JAN = 1.8, 545, 1100, 1800, 300
    mostra = lambda v: '∅' if v == '' else ('?' if v is None else v)  # noqa: E731
    celulas = []
    for it in reg['itens']:
        imgs = []
        linhas = segmentos(it['marcar'])
        for k, L in enumerate(linhas):
            pg = doc[L['p'] - 1]
            x0 = min(b[0] for b in L['bb'])
            x1 = max(b[2] for b in L['bb'])
            if len(linhas) == 1:
                c = (x0 + x1) / 2
                a, z = c - JAN / 2, c + JAN / 2
            elif k == 0:
                a, z = x1 + 30 - JAN, x1 + 30
            else:
                a, z = x0 - 30, x0 - 30 + JAN
            if z - a < x1 - x0 + 20:
                a, z = x0 - 10, x1 + 10
            y0 = max(0, min(b[1] for b in L['bb']) - 4)
            y1 = min(pg.rect.height, max(b[3] for b in L['bb']) + 4)
            clip = pymupdf.Rect(max(0, a), y0, min(pg.rect.width, z), y1)
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), clip=clip)
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            d = ImageDraw.Draw(im)
            for b in L['bb']:
                yb = (b[3] - y0 + 1.5) * ZOOM
                d.line([((b[0] - clip.x0) * ZOOM, yb), ((b[2] - clip.x0) * ZOOM, yb)], fill=(220, 0, 0), width=2)
            if im.width > COL - 6:
                im = im.resize((COL - 6, max(1, int(im.height * (COL - 6) / im.width))))
            imgs.append(im)
        s = it['sinal']
        rot = '%s T«%s» 1«%s» 2«%s»  %s' % (it['id'], mostra(s['texto']), mostra(s['ocr1']), mostra(s['ocr2']),
                                            it['texto_de_trabalho'][:24])
        h = 20 + sum(i.height for i in imgs) + 6
        cel = Image.new('RGB', (COL, h), 'white')
        d = ImageDraw.Draw(cel)
        d.text((4, 1), rot, fill=(0, 0, 160), font=fonte)
        y = 20
        for i in imgs:
            cel.paste(i, (3, y))
            y += i.height
        d.line([(0, h - 2), (COL, h - 2)], fill=(120, 120, 120), width=2)
        celulas.append((it, cel))
    n, pos = 0, 0
    while pos < len(celulas):
        n += 1
        folha = Image.new('RGB', (LARG, ALT), 'white')
        d = ImageDraw.Draw(folha)
        nome = 'p%d-%03d' % (tomo, n)
        for col in range(2):
            y = 0
            while pos < len(celulas) and y + celulas[pos][1].height <= ALT:
                it, cel = celulas[pos]
                folha.paste(cel, (col * (COL + 10), y))
                it['folha'] = nome
                y += cel.height
                pos += 1
        d.line([(COL + 4, 0), (COL + 4, ALT)], fill=(0, 0, 0), width=3)
        folha.save(os.path.join(saida, nome + '.png'))
    gravar(tomo, reg)
    print('tomo %d: %d itens em %d folhas' % (tomo, len(celulas), n))


def decidir(tomo, tsv):
    reg = ler(tomo)
    por_id = O((i['id'], i) for i in reg['itens'])
    vistas, explicitos, erros = [], O(), []
    for n, linha in enumerate(open(tsv, encoding='utf-8'), 1):
        linha = linha.rstrip('\n')
        if not linha.strip() or linha.startswith('#'):
            continue
        c = linha.split('\t')
        if c[0] == 'folha':
            vistas.append('p%d-%s' % (tomo, c[1].strip()))
            continue
        if c[0] not in por_id:
            erros.append('linha %d: id desconhecido %s' % (n, c[0]))
            continue
        if len(c) < 2 or c[1] not in DECISOES:
            erros.append('linha %d: decisão inválida' % n)
            continue
        leitura = c[2] if len(c) > 2 else ''
        nota = c[3] if len(c) > 3 else ''
        if c[1] in ('outra', 'erro1883') and not leitura:
            erros.append('linha %d: %s sem a leitura de 1883' % (n, c[1]))
        if c[1] in ('fora', 'erro1883', 'ilegivel') and not nota:
            erros.append('linha %d: %s sem nota' % (n, c[1]))
        explicitos[c[0]] = (c[1], leitura, nota)
    if erros:
        raise SystemExit('\n'.join(erros))
    novos = 0
    for i in reg['itens']:
        if i['id'] in explicitos:
            dec, leitura, nota = explicitos[i['id']]
            if i['folha'] not in vistas:
                raise SystemExit('%s: decisão sem a folha %s marcada como vista' % (i['id'], i['folha']))
        elif i['folha'] in vistas:
            dec, leitura, nota = '1883', '', ''
        else:
            continue
        if dec == '1883':
            leitura = i['sinal']['ocr1']
        elif dec == 'texto':
            leitura = i['sinal']['texto']
        elif dec in ('ilegivel', 'fora'):
            leitura = None
        novos += i['decisao'] is None
        i['decisao'], i['leitura_1883'], i['nota'] = dec, leitura, nota or None
        i['vista_em'] = 'imagem de 1883, folha de conferência %s (V13, 2026-12-15)' % i['folha']
    gravar(tomo, reg)
    r = reg['resumo']
    print('tomo %d: folhas vistas %d; itens decididos %d de %d (novos %d); %s' % (
        tomo, len(set(vistas)), r['vistos_na_imagem'], r['itens'], novos, r['por_decisao']))


def palavra_seguinte(trecho):
    t = (trecho or '').split()
    return re.sub(r'^[«»“”"\'’(–—\-\s.,;:!?·…]+', '', t[-1]) if t else ''


def caixa():
    """Itens em que a pontuação de 1883 seria aplicada («1883» ou «outra») e a palavra seguinte tem, no OCR 1,
    caixa diferente da do texto (ex.: «firmament ; à» no texto, «firmament. A» em 1883). A V11 não restaura
    maiúsculas automaticamente: a lista vai ao relatório para decisão antes da aplicação. A caixa vem do OCR 1 e
    deve ser conferida na imagem antes de qualquer mudança."""
    itens = []
    for tomo in TOMOS:
        for i in ler(tomo)['itens']:
            if i['decisao'] not in ('1883', 'outra'):
                continue
            a, b = palavra_seguinte(i['texto_de_trabalho']), palavra_seguinte(i['ocr1'])
            if not a or not b or not a[0].isalpha() or not b[0].isalpha() or a[0].isupper() == b[0].isupper():
                continue
            itens.append(O([('tomo', tomo), ('id', i['id']), ('decisao', i['decisao']),
                            ('sinal_no_texto', i['sinal']['texto']), ('sinal_de_1883', i['leitura_1883']),
                            ('texto_de_trabalho', i['texto_de_trabalho']), ('ocr1', i['ocr1']),
                            ('caixa_no_texto', 'maiúscula' if a[0].isupper() else 'minúscula'),
                            ('caixa_no_ocr1', 'maiúscula' if b[0].isupper() else 'minúscula'),
                            ('pagina_1883_pdf', i['pagina_1883_pdf'])]))
    reg = O([('_leia', ['V13: itens em que a aplicação da pontuação de 1883 deixaria a palavra seguinte com caixa '
                        'diferente da de 1883 (segundo o OCR 1; a confirmar na imagem). A V11 não restaura maiúsculas '
                        'automaticamente; o tratamento destes itens depende de decisão do responsável antes da aplicação. '
                        'Gerado por pontuacao_1883.py caixa; nada aplicado.']),
             ('por_tomo', dict(Counter(str(i['tomo']) for i in itens))),
             ('por_sentido', dict(Counter('%s no texto, %s em 1883' % (i['caixa_no_texto'], i['caixa_no_ocr1'])
                                          for i in itens))),
             ('itens', itens)])
    with open(os.path.join(RV, 'pontuacao-caixa.json'), 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('itens: %d %s %s' % (len(itens), reg['por_tomo'], reg['por_sentido']))


def conferir():
    erros, linhas = [], []
    for tomo in TOMOS:
        if not os.path.exists(caminho(tomo)):
            erros.append('tomo %d: sem registro' % tomo)
            continue
        reg = ler(tomo)
        for cod, h in reg['sha256_texto'].items():
            if sha(texto(cod)) != h:
                erros.append('tomo %d %s: o arquivo mudou depois do levantamento (a V13 não aplica nada)' % (tomo, cod))
        ids = [i['id'] for i in reg['itens']]
        if len(ids) != len(set(ids)):
            erros.append('tomo %d: ids repetidos' % tomo)
        for i in reg['itens']:
            d = i['decisao']
            if d is None:
                continue
            if d not in DECISOES:
                erros.append('%s: decisão inválida' % i['id'])
            if d == '1883' and i['leitura_1883'] != i['sinal']['ocr1']:
                erros.append('%s: «1883» com leitura diferente do OCR 1' % i['id'])
            if d == 'texto' and i['leitura_1883'] != i['sinal']['texto']:
                erros.append('%s: «texto» com leitura diferente do texto' % i['id'])
            if d in ('outra', 'erro1883') and not i['leitura_1883']:
                erros.append('%s: %s sem leitura' % (i['id'], d))
            if d in ('fora', 'erro1883', 'ilegivel') and not i['nota']:
                erros.append('%s: %s sem nota' % (i['id'], d))
            if not i['vista_em'] or not i['folha']:
                erros.append('%s: decisão sem a folha em que foi vista' % i['id'])
        if reg['resumo'] != resumo(reg['itens']):
            erros.append('tomo %d: resumo diferente dos itens' % tomo)
        r = reg['resumo']
        linhas.append('tomo %d: %d itens, %d vistos, %s' % (tomo, r['itens'], r['vistos_na_imagem'], r['por_decisao']))
    print('\n'.join(linhas))
    print('erros: %d' % len(erros))
    for e in erros[:30]:
        print(' ', e)
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar':
        levantar(sys.argv[2])
    elif cmd == 'folhas':
        folhas(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'decidir':
        decidir(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    elif cmd == 'caixa':
        caixa()
    else:
        print(__doc__)
