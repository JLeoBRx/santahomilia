#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Passada V13 (pontuação) nos quatro tomos: levantamento, conferência na imagem de 1883, registro das
decisões e, com a autorização de 2026-12-16, aplicação no texto (comando aplicar).

    python3 ferramentas/homilias/vianney/pontuacao_1883.py levantar PASTA
    python3 ferramentas/homilias/vianney/pontuacao_1883.py folhas TOMO SAIDA
    python3 ferramentas/homilias/vianney/pontuacao_1883.py decidir TOMO DECISOES.tsv
    python3 ferramentas/homilias/vianney/pontuacao_1883.py conferir
    python3 ferramentas/homilias/vianney/pontuacao_1883.py caixa
    python3 ferramentas/homilias/vianney/pontuacao_1883.py aplicar TOMO [--simular] [--refazer]
    python3 ferramentas/homilias/vianney/pontuacao_1883.py documentar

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
conferir  confere os registros: cada decisão é válida e as contagens do resumo batem; num tomo sem aplicação,
          os arquivos são os do levantamento; num tomo aplicado, o arquivo é o da aplicação, desfazer as trocas
          devolve o texto do levantamento, e o registro da aplicação é exatamente o que as decisões produzem.
caixa     grava revisao-1883/pontuacao-caixa.json: os itens a aplicar em que a palavra seguinte tem, no OCR 1,
          caixa diferente da do texto (decisão do responsável antes da aplicação; V11 não restaura maiúsculas).
aplicar   aplica no texto as decisões de um tomo (autorização de 2026-12-16; ordem 1, 2, 3, 4) e grava
          revisao-1883/pontuacao-aplicacao-tomoN.json. Itens «1883» e «outra»: o sinal de 1883 no lugar do sinal do
          texto, com o espaçamento do projeto e as reticências na forma do texto; nos 229 itens de caixa, também a
          primeira letra da palavra seguinte, como a conferência na imagem a registrou
          (revisao-1883/pontuacao-caixa-conferencia.tsv); os que ela marca «nao_aplicada» ficam como estão. Itens
          «erro1883»: fica a pontuação do texto (V5), registrada. «texto», «ilegivel», «fora»: nada muda. Cada troca é
          conferida antes: o trecho tem de estar no texto, uma vez, igual ao do levantamento; e a troca só pode mudar
          sinais, travessões e espaços (e a letra conferida). Com --simular, só mostra as contagens.
          As decisões do responsável sobre os itens que a reconferência na imagem não confirmou
          (revisao-1883/pontuacao-decisoes-responsavel.tsv) valem no lugar da decisão da folha. Com --refazer, num
          tomo já aplicado: desfaz as trocas registradas (o arquivo tem de ser o da aplicação e voltar ao texto do
          levantamento) e aplica de novo com as decisões de agora.
documentar  depois da aprovação da V13: troca a linha @conferencia dos 77 sermões de 1883 (registro em
          revisao-1883/linha-conferencia-v13.json, primeira camada de revisao-1883/camadas-posteriores.json) e põe o
          registro da V13 em revisao_1883.registros do catálogo. O texto dos sermões não muda.
"""
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict as O

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import camadas_1883  # noqa: E402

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
    'variante (na aplicação, campo «antes» de revisao-1883/pontuacao-aplicacao-tomoN.json); fora da contagem do '
    'levantamento ficam os parênteses (V11), as aspas, o espaçamento e o '
    'travessão depois do número de seção.',
]


def sha(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()


def texto(cod):
    return open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()


def texto_v13(cod):
    """o texto aplicado da V13: o de agora sem as camadas posteriores (camadas_1883.py); None se não se desfizerem"""
    return camadas_1883.depois_da_v13(cod)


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


# --- aplicação (autorizada em 2026-12-16: «V13 — Aplicação das decisões de pontuação nos quatro tomos») ---

LETRAS = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+|\d+")  # a mesma de revisao_1883.py e levantamento_1883.py
CHAMADA = re.compile(r'\[\^[^\]]+\]')
EST = re.compile(r'\n\n@[^\n]*\n')
SIG = set(',;:.!?…–—')
ASPAS = ('«', '»', '“', '”', '"')
COLADOS = (')', '”', '»', '°')  # ficam com a palavra anterior: o sinal novo entra depois deles («3°, Être», «plus), encore»)
CAIXA_TSV = os.path.join(RV, 'pontuacao-caixa-conferencia.tsv')
RECONF_TSV = os.path.join(RV, 'pontuacao-reconferencia.tsv')
RESP_TSV = os.path.join(RV, 'pontuacao-decisoes-responsavel.tsv')
RESP_DATA = '2026-12-16'
APLICACAO_DATA = '2026-12-16'
RETICENCIAS = ('reticências: vale a forma do texto de trabalho (três pontos, ou o «…» que o texto já tem no lugar); a '
               'contagem de pontos de 1883 (de dois a sete) não é reproduzida. É o critério editorial adotado, não uma '
               'afirmação de que 1883 imprime três pontos.')


def aplicacao_caminho(tomo):
    return os.path.join(RV, 'pontuacao-aplicacao-tomo%d.json' % tomo)


def norm_sinal(s):
    return re.sub(r'\.{2,}', '…', s or '').replace('—', '–')


def elementos(gap):
    """o intervalo entre as duas palavras do item, em elementos: «ws» (espaço), «sig» (sinal da V13; o hífen
    solto conta como travessão) e «prot» (chamada de nota, estrutura, aspas, parênteses e outros: não mudam)"""
    el, i = [], 0
    while i < len(gap):
        m = EST.match(gap, i) or CHAMADA.match(gap, i)
        if m:
            el.append(['prot', m.group(0)])
            i = m.end()
            continue
        m = re.match(r'\.{2,}|…+', gap[i:])
        if m:
            el.append(['sig', m.group(0)])
            i += len(m.group(0))
            continue
        ch = gap[i]
        if ch in ' \n\t':
            j = i
            while j < len(gap) and gap[j] in ' \n\t' and not EST.match(gap, j):
                j += 1
            el.append(['ws', gap[i:j]])
            i = j
            continue
        el.append(['sig' if ch in SIG or ch == '-' else 'prot', ch])
        i += 1
    return el


def render(s, ret_old):
    """sinal de 1883 (sem travessão) na forma do projeto: espaço antes de ; : ! ? (também depois de «.» ou de
    reticências: «F. ?», «... !»); reticências na forma do texto (RETICENCIAS)"""
    out = ''
    for k, ch in enumerate(s):
        if ch == '…':
            out += ret_old or '...'
        elif ch in ';:!?' and k > 0 and s[k - 1] not in ';:!?':
            out += ' ' + ch
        else:
            out += ch
    return out


def eh_estrutura(e):
    return e[0] == 'prot' and e[1].startswith('\n')


def ordem_ocr(ocr1):
    """no OCR 1, o sinal vem antes ou depois das primeiras aspas? («antes», «depois» ou None)"""
    o = ocr1 or ''
    ks = [k for k, ch in enumerate(o) if ch in ',;:.!?…']
    ka = [k for k, ch in enumerate(o) if ch in ASPAS]
    if not ks or not ka:
        return None
    return 'antes' if ks[0] < ka[0] else 'depois'


def novo_intervalo(gap, s_new, ocr1=None):
    """o intervalo com o sinal de 1883 no lugar do sinal do texto. Ficam no lugar e na ordem as chamadas, a
    estrutura, as aspas e os parênteses; mudam só sinais, travessões e os espaços em volta deles (espaçamento do
    projeto: espaço antes de ; : ! ? e do travessão, nenhum antes de , . …)"""
    el = elementos(gap)
    nucleo, tracos = s_new.replace('–', ''), s_new.count('–')
    ret_old = next((e[1] for e in el if e[0] == 'sig' and e[1] in ('...', '…')), None)
    core = [k for k, e in enumerate(el) if e[0] == 'sig' and e[1] not in ('–', '—', '-')]
    dash = [k for k, e in enumerate(el) if e[0] == 'sig' and e[1] in ('–', '—', '-')]
    # ponto do sinal novo: o do primeiro sinal do texto que não vem antes de uma chamada; sem sinal no texto, logo
    # depois da palavra e do que vem colado a ela (chamada, fecho de parêntese ou de aspas, sinal de grau)
    if core:
        livres = [k for k in core if not (k + 1 < len(el) and el[k + 1][0] == 'prot' and el[k + 1][1].startswith('[^'))]
        i0 = (livres or core)[0]
    else:
        i0 = 0
        while i0 < len(el) and el[i0][0] == 'prot' and (el[i0][1] in COLADOS or el[i0][1].startswith('[^')):
            i0 += 1
    qa = [k for k, e in enumerate(el) if e[0] == 'prot' and e[1] in ASPAS]
    o = ordem_ocr(ocr1) if (qa and nucleo) else None  # sinal e aspas: a ordem do OCR 1 (conferida na imagem)
    if o == 'antes' and i0 > qa[0]:
        i0 = qa[0]
        while i0 > 0 and el[i0 - 1][0] == 'ws':
            i0 -= 1
    elif o == 'depois' and i0 < qa[0] and el[qa[0]][1] in ('”', '»'):
        i0 = qa[0] + 1
    marcas = []
    for k, e in enumerate(el):
        if k == i0 and nucleo:
            marcas.append(['new', render(nucleo, ret_old)])
        if e[0] == 'sig':
            if k in dash and tracos and dash.index(k) < tracos:
                marcas.append(['dash', '–'])
            continue
        marcas.append(e)
    if i0 >= len(el) and nucleo:
        marcas.append(['new', render(nucleo, ret_old)])
    falta = tracos - min(tracos, len(dash))  # travessão que 1883 tem e o texto não: depois do sinal e das aspas que fecham
    if falta:
        j = next((j for j, e in enumerate(marcas) if e[0] == 'new'), None)
        if j is None:
            j = i0 - 1
        while j + 1 < len(marcas) and (marcas[j + 1][0] == 'ws' and '\n' not in marcas[j + 1][1] or marcas[j + 1][1] in ('”', '»')) \
                and any(x[1] in ('”', '»') for x in marcas[j + 1:j + 3]):
            j += 1
        for _ in range(falta):
            marcas.insert(j + 1, ['dash', '–'])
            j += 1
    m = []  # espaços: junta os vizinhos e tira os que encostam na estrutura (quebra de parágrafo)
    for e in marcas:
        if m and e[0] == 'ws' and m[-1][0] == 'ws':
            m[-1] = ['ws', m[-1][1] if '\n' in m[-1][1] else e[1]]
        else:
            m.append(e)
    m = [e for j, e in enumerate(m) if not (e[0] == 'ws' and '\n' not in e[1] and
         ((j > 0 and eh_estrutura(m[j - 1])) or (j + 1 < len(m) and eh_estrutura(m[j + 1]))))]
    j = 0
    while j < len(m):
        e = m[j]
        if e[0] in ('new', 'dash'):
            prev = m[j - 1] if j > 0 else None
            if e[0] == 'dash' or e[1][:1] in (';', ':', '!', '?'):
                if prev is not None and prev[0] == 'ws':
                    if '\n' not in prev[1]:
                        prev[1] = ' '
                elif prev is None or not eh_estrutura(prev):
                    m.insert(j, ['ws', ' '])
                    j += 1
            elif prev is not None and prev[0] == 'ws' and '\n' not in prev[1]:
                del m[j - 1]
                j -= 1
            nxt = m[j + 1] if j + 1 < len(m) else None
            if nxt is None or nxt[0] in ('new', 'dash') or (nxt[0] == 'prot' and nxt[1] in ('”', '»', '“', '«', '(', '"')):
                m.insert(j + 1, ['ws', ' '])
        j += 1
    s = ''.join(e[1] for e in m)
    return s if re.search(r'\s', s) else s + ' '


def localizar(t, it):
    """posição do item no texto: o trecho com o contexto do levantamento, uma vez só, igual letra por letra"""
    a, (c0, c1) = it['texto_de_trabalho'], it['contexto']
    pos = [m.start() for m in re.finditer(re.escape(c0 + a.replace('\n', ' ') + c1), t.replace('\n', ' '))]
    if len(pos) != 1:
        return None, 'o trecho com o contexto do levantamento está %d vezes no texto' % len(pos)
    p = pos[0] + len(c0)
    if t[p:p + len(a)] != a:
        return None, 'o trecho no texto é diferente do registrado no levantamento'
    return p, None


def partes(a):
    """fim da primeira palavra e começo da última no trecho do item (as chamadas não contam como palavra)"""
    toks = list(LETRAS.finditer(CHAMADA.sub(lambda m: ' ' * len(m.group(0)), a)))
    return toks[0].end(), toks[-1].start()


def base_letra(ch):
    return unicodedata.normalize('NFD', ch)[0].lower()


def caixa_conferida():
    """revisao-1883/pontuacao-caixa-conferencia.tsv: id -> (resultado, sinal visto, letra vista, nota)"""
    r = O()
    for linha in open(CAIXA_TSV, encoding='utf-8'):
        linha = linha.rstrip('\n')
        if not linha.strip() or linha.startswith('#'):
            continue
        c = linha.split('\t')
        r[c[0]] = (c[1], c[2], c[3], c[4])
    return r


def reconferencia():
    """revisao-1883/pontuacao-reconferencia.tsv: id -> (resultado, leitura vista, nota)"""
    r = O()
    for linha in open(RECONF_TSV, encoding='utf-8'):
        linha = linha.rstrip('\n')
        if not linha.strip() or linha.startswith('#'):
            continue
        c = linha.split('\t')
        r[c[0]] = (c[1], c[2], c[3])
    return r


def decisoes_responsavel():
    """revisao-1883/pontuacao-decisoes-responsavel.tsv: id -> (decisão final, leitura de 1883, nota)"""
    r = O()
    if not os.path.exists(RESP_TSV):
        return r
    for linha in open(RESP_TSV, encoding='utf-8'):
        linha = linha.rstrip('\n')
        if not linha.strip() or linha.startswith('#'):
            continue
        c = linha.split('\t')
        r[c[0]] = (c[1], c[2], c[3])
    return r


def operacao(t, it, cx, rc=None):
    """a troca de um item: (posição, antes, depois, detalhe) ou (None, motivo)"""
    if rc and it['id'] in rc and rc[it['id']][0] != 'confirma':
        res, visto, nota = rc[it['id']]
        return None, ('reconferência na imagem antes da aplicação (%s): %s. A decisão «%s» da conferência (padrão da folha %s) '
                      'não confere com a imagem; o item fica como está, para decisão do responsável'
                      % ('decisão errada' if res == 'errado' else 'inconclusivo', nota, it['decisao'], it['folha']))
    p, err = localizar(t, it)
    if p is None:
        return None, err
    a = it['texto_de_trabalho']
    g0, g1 = partes(a)
    novo = a[:g0] + novo_intervalo(a[g0:g1], norm_sinal(it['leitura_1883']), it['ocr1'])
    caixa = None
    if it['id'] in cx:
        res, visto, letra, nota = cx[it['id']]
        if res != 'confirmada':
            return None, 'caixa da palavra seguinte não aplicável (conferência na imagem): ' + nota
        atual = a[g1]
        if base_letra(letra) != base_letra(atual):
            return None, 'a letra vista em 1883 (%s) não é a do texto (%s)' % (letra, atual)
        caixa = O([('letra_no_texto', atual), ('letra_em_1883', letra), ('muda', letra != atual),
                   ('conferencia', 'imagem de 1883 (revisao-1883/pontuacao-caixa-conferencia.tsv)'), ('nota', nota)])
        novo += letra + a[g1 + 1:]
    else:
        novo += a[g1:]
    return (p, a, novo, caixa), None


def so_pontuacao(antes, depois, caixa):
    """a troca muda só sinais, travessões e espaços (e, nos itens de caixa conferidos, a primeira letra da palavra
    seguinte): palavras, chamadas, estrutura, aspas e parênteses ficam iguais e na mesma ordem"""
    tira = lambda x: re.sub(r'[,;:.!?…–—\-\s]', '', x)  # noqa: E731
    a, d = tira(antes), tira(depois)
    if caixa and caixa['muda']:
        k = len(tira(antes[:partes(antes)[1]]))
        a = a[:k] + caixa['letra_em_1883'] + a[k + 1:]
    return a == d


def calcular(tomo, textos):
    """as trocas do tomo sobre os textos do levantamento: (registro da aplicação, textos aplicados)"""
    reg = ler(tomo)
    cx = caixa_conferida()
    rc = reconferencia()
    resp = decisoes_responsavel()
    # decisões do responsável sobre os itens que a reconferência não confirmou: valem no lugar da decisão da folha
    finais, dr = [], []
    for it in reg['itens']:
        if it['id'] not in resp:
            finais.append(it)
            continue
        dec, leit, nota = resp[it['id']]
        x = O(it)
        x['decisao'], x['leitura_1883'], x['nota'] = dec, leit or None, nota
        x['vista_em'] = ('imagem de 1883, reconferência antes da aplicação (revisao-1883/pontuacao-reconferencia.tsv); decisão do '
                         'responsável de %s (revisao-1883/pontuacao-decisoes-responsavel.tsv)' % RESP_DATA)
        finais.append(x)
        dr.append(O([('id', it['id']), ('sermao', it['sermao']), ('bloco', it['bloco']), ('pagina_1883_pdf', it['pagina_1883_pdf']),
                     ('folha', it['folha']), ('decisao_da_conferencia', it['decisao']), ('leitura_da_conferencia', it['leitura_1883']),
                     ('reconferencia', O(zip(('resultado', 'leitura_vista', 'nota'), rc[it['id']])) if it['id'] in rc else None),
                     ('decisao_final', dec), ('leitura_1883', leit or None), ('nota', nota),
                     ('efeito', 'aplicado' if dec in ('1883', 'outra') else 'intacto'), ('data', RESP_DATA)]))
    rc_ef = O((k, v) for k, v in rc.items() if k not in resp)
    ops, nao = O((cod, []) for cod in textos), []
    for it in finais:
        if it['decisao'] not in ('1883', 'outra'):
            continue
        r, err = operacao(textos[it['sermao']], it, cx, rc_ef)
        if r is None:
            nao.append(O([('id', it['id']), ('sermao', it['sermao']), ('bloco', it['bloco']),
                          ('pagina_1883_pdf', it['pagina_1883_pdf']), ('folha', it['folha']), ('decisao', it['decisao']),
                          ('leitura_atual', it['texto_de_trabalho']), ('leitura_1883', it['leitura_1883']), ('motivo', err)]))
            continue
        p, a, d, caixa = r
        if not so_pontuacao(a, d, caixa):
            raise SystemExit('%s: a troca mexe em algo além da pontuação: %r -> %r' % (it['id'], a, d))
        ops[it['sermao']].append((p, a, d, caixa, it))
    aplicados, depois = [], O()
    for cod, lista in ops.items():
        # a troca de cada item é feita só no intervalo entre as palavras (e na letra conferida da palavra seguinte):
        # dois itens vizinhos podem dividir uma palavra («a , b ; c»), nunca o trecho trocado
        lista.sort(key=lambda x: x[0])
        trechos = []
        for p, a, d, caixa, it in lista:
            g0, g1 = partes(a)
            e = g1 + (1 if caixa and caixa['muda'] else 0)
            trechos.append((p + g0, p + e, d[g0:len(d) - (len(a) - e)]))
        for (x, y), u, v in zip(zip(trechos, trechos[1:]), lista, lista[1:]):
            if x[1] > y[0]:
                raise SystemExit('%s: %s e %s trocam o mesmo trecho' % (cod, u[4]['id'], v[4]['id']))
        # palavra dividida cuja primeira letra muda no item anterior («criant : Miséricorde» e «Miséricorde ! Il»): o
        # «antes» do item seguinte já leva a letra nova (a forma de 1893 dela fica no «antes» do item anterior), para
        # que as trocas se refaçam e se desfaçam em ordem, uma a uma
        letra_de = {}
        for k, (u, v) in enumerate(zip(lista, lista[1:])):
            if u[0] + len(u[1]) > v[0] and u[3] and u[3]['muda']:
                if u[0] + partes(u[1])[1] != v[0]:
                    raise SystemExit('%s: %s e %s dividem uma palavra fora do lugar esperado' % (cod, u[4]['id'], v[4]['id']))
                letra_de[k + 1] = u
        t, out, cur = textos[cod], [], 0
        for i0, i1, novo in trechos:
            out.append(t[cur:i0])
            out.append(novo)
            cur = i1
        out.append(t[cur:])
        depois[cod] = ''.join(out)
        desloc = 0
        for k, ((p, a, d, caixa, it), (i0, i1, novo)) in enumerate(zip(lista, trechos)):
            ret = '…' in norm_sinal(it['leitura_1883'])
            pd = p + desloc
            primeira = None
            if k in letra_de:
                u = letra_de[k]
                primeira = O([('mudada_no_item', u[4]['id']), ('letra_no_texto', a[0]), ('letra_em_1883', u[3]['letra_em_1883'])])
                a = u[3]['letra_em_1883'] + a[1:]
                d = u[3]['letra_em_1883'] + d[1:]
            if depois[cod][pd:pd + len(d)] != d:
                raise SystemExit('%s: o trecho aplicado não é o calculado' % it['id'])
            aplicados.append(O([('id', it['id']), ('codigo', cod), ('bloco', it['bloco']), ('acao', 'S'),
                                ('pagina_1883_pdf', it['pagina_1883_pdf']), ('folha', it['folha']), ('decisao', it['decisao']),
                                ('posicao_antes', p), ('posicao_depois', pd), ('antes', a), ('depois', d),
                                ('sinal_no_texto', it['sinal']['texto']), ('leitura_1883', it['leitura_1883']),
                                ('caixa', caixa), ('primeira_letra', primeira), ('reticencias', RETICENCIAS if ret else None),
                                ('reconferencia', ('a reconferência na imagem não confirmou a decisão da folha; decisão do '
                                                   'responsável de %s: «%s» «%s» (revisao-1883/pontuacao-decisoes-responsavel.tsv)'
                                                   % (RESP_DATA, it['decisao'], it['leitura_1883'])) if it['id'] in resp else
                                 'confirmada na imagem antes da aplicação (revisao-1883/pontuacao-reconferencia.tsv)'
                                 if it['id'] in rc else None),
                                ('motivo', 'V13: pontuação de 1883 conferida na imagem (%s); a forma anterior («antes») é a '
                                           'da camada de 1893 recebida e fica guardada aqui' % it['vista_em'])]))
            desloc += len(novo) - (i1 - i0)
    mantidos = [O([('id', i['id']), ('sermao', i['sermao']), ('bloco', i['bloco']), ('pagina_1883_pdf', i['pagina_1883_pdf']),
                   ('folha', i['folha']), ('impresso_em_1883', i['leitura_1883']), ('sinal_mantido_no_texto', i['sinal']['texto']),
                   ('trecho_mantido', i['texto_de_trabalho']),
                   ('motivo', 'V5: erro evidente de 1883, não reproduzido; fica a pontuação do texto. ' + (i['nota'] or ''))])
                for i in finais if i['decisao'] == 'erro1883']
    intactos = O((d, [i['id'] for i in finais if i['decisao'] == d]) for d in ('texto', 'ilegivel', 'fora'))
    rec = O()
    rec['_leia'] = [
        'Passada V13 (pontuação), aplicação no tomo %d, autorizada em %s («V13 — Aplicação das decisões de pontuação nos '
        'quatro tomos»). Gerado por ferramentas/homilias/vianney/pontuacao_1883.py aplicar %d.' % (tomo, APLICACAO_DATA, tomo),
        '«itens»: as trocas feitas no texto, uma por item «1883» ou «outra» de pontuacao-tomo%d.json: «antes» é a forma '
        'da camada de 1893 recebida (o texto do levantamento), guardada aqui como variante; «depois», a forma com a '
        'pontuação de 1883; «posicao_antes» e «posicao_depois», o começo do trecho no arquivo antes e depois da '
        'aplicação. Cada troca muda só sinais, travessões e espaços; nos itens de caixa («caixa»), também a primeira '
        'letra da palavra seguinte, conferida na imagem.' % tomo,
        '«mantidos_v5»: os erros evidentes de 1883 (V5): fica a pontuação do texto; registra-se o que 1883 imprime.',
        '«nao_aplicados»: itens «1883» ou «outra» que não puderam ser aplicados com segurança, com o motivo; o texto fica '
        'como estava.',
        '«intactos»: itens «texto» (não há diferença), «ilegivel» (sem confirmação na imagem) e «fora» (não é pontuação): '
        'nada muda neles.',
        '«decisoes_do_responsavel»: itens cuja decisão da folha a reconferência na imagem não confirmou, com a decisão final '
        'do responsável (revisao-1883/pontuacao-decisoes-responsavel.tsv), que vale aqui no lugar da decisão da conferência '
        '(os arquivos da conferência não mudam): «outra» aplica a leitura vista; «texto» e «ilegivel» ficam em «intactos». '
        'Uma aplicação feita antes dessas decisões é refeita por «pontuacao_1883.py aplicar N --refazer», que desfaz as '
        'trocas registradas, confere o texto do levantamento e aplica de novo.',
        RETICENCIAS,
        '«sha256_antes» é o texto do levantamento; «sha256_depois», o texto aplicado. Desfazer as trocas, da última para '
        'a primeira, devolve o texto do levantamento (pontuacao_1883.py conferir).',
    ]
    rec['passada'] = 'V13'
    rec['fase'] = 'aplicação'
    rec['tomo'] = tomo
    rec['data'] = APLICACAO_DATA
    rec['sha256_antes'] = O((cod, sha(t)) for cod, t in textos.items())
    rec['sha256_depois'] = O((cod, sha(t)) for cod, t in depois.items())
    rec['resumo'] = O([('aplicados', len(aplicados)),
                       ('por_decisao', dict(sorted(Counter(x['decisao'] for x in aplicados).items()))),
                       ('com_caixa', sum(1 for x in aplicados if x['caixa'])),
                       ('com_caixa_mudada', sum(1 for x in aplicados if x['caixa'] and x['caixa']['muda'])),
                       ('com_reticencias', sum(1 for x in aplicados if x['reticencias'])),
                       ('mantidos_v5', len(mantidos)), ('nao_aplicados', len(nao)), ('decisoes_do_responsavel', len(dr)),
                       ('intactos', O((k, len(v)) for k, v in intactos.items())),
                       ('sermoes_mudados', sum(1 for c in textos if depois[c] != textos[c]))])
    rec['itens'] = aplicados
    rec['mantidos_v5'] = mantidos
    rec['nao_aplicados'] = nao
    rec['intactos'] = intactos
    rec['decisoes_do_responsavel'] = dr
    return rec, depois


def aplicar(tomo, simular=False, de_novo=False):
    """aplica as decisões ao texto do levantamento; com de_novo (--refazer), num tomo já aplicado: desfaz as trocas
    registradas (o arquivo tem de ser o da aplicação e voltar ao texto do levantamento) e aplica com as decisões de agora"""
    reg = ler(tomo)
    existe = os.path.exists(aplicacao_caminho(tomo))
    if existe and not de_novo:
        raise SystemExit('tomo %d: já aplicado (%s)' % (tomo, os.path.relpath(aplicacao_caminho(tomo), RAIZ)))
    if de_novo and not existe:
        raise SystemExit('tomo %d: não aplicado; nada a refazer' % tomo)
    for t in TOMOS:
        if t < tomo and not os.path.exists(aplicacao_caminho(t)):
            raise SystemExit('tomo %d: aplicar antes o tomo %d (ordem 1, 2, 3, 4)' % (tomo, t))
    posteriores = [c for c, _, its in camadas_1883.camadas() if any(x['codigo'] in reg['sha256_texto'] for x in its)]
    if posteriores:
        raise SystemExit('tomo %d: há camadas posteriores à V13 nos sermões (%s); nada aplicado' % (tomo, ', '.join(posteriores)))
    atuais = O((cod, texto(cod)) for cod in reg['sha256_texto'])
    if de_novo:
        ap = json.load(open(aplicacao_caminho(tomo), encoding='utf-8'))
        textos = O()
        for cod, h in reg['sha256_texto'].items():
            if sha(atuais[cod]) != ap['sha256_depois'][cod]:
                raise SystemExit('tomo %d %s: o arquivo mudou depois da aplicação; nada refeito' % (tomo, cod))
            o = desfazer(atuais[cod], ap['itens'], cod)
            if o is None or sha(o) != h:
                raise SystemExit('tomo %d %s: desfeitas as trocas, não volta o texto do levantamento; nada refeito' % (tomo, cod))
            textos[cod] = o
    else:
        for cod, h in reg['sha256_texto'].items():
            if sha(atuais[cod]) != h:
                raise SystemExit('tomo %d %s: o arquivo não é o do levantamento; nada aplicado' % (tomo, cod))
        textos = atuais
    rec, depois = calcular(tomo, textos)
    if not simular:
        for cod, t in depois.items():
            if t != atuais[cod]:
                with open(os.path.join(V, 'frances', cod + '.txt'), 'w', encoding='utf-8') as f:
                    f.write(t)
        with open(aplicacao_caminho(tomo), 'w', encoding='utf-8') as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print('tomo %d%s: %s' % (tomo, ' (simulação)' if simular else '', json.dumps(rec['resumo'], ensure_ascii=False)))
    return rec, depois


def refazer(t, itens, cod):
    """o texto do levantamento com as trocas refeitas, da primeira para a última («posicao_depois»: cada troca cai no
    lugar em que as anteriores a deixam); None se uma troca não estiver no lugar"""
    for x in sorted([x for x in itens if x['codigo'] == cod], key=lambda x: x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['antes'])] != x['antes']:
            return None
        t = t[:p] + x['depois'] + t[p + len(x['antes']):]
    return t


def desfazer(t, itens, cod):
    """o texto aplicado com as trocas desfeitas, da última para a primeira; None se uma troca não estiver no lugar"""
    for x in sorted([x for x in itens if x['codigo'] == cod], key=lambda x: -x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['depois'])] != x['depois']:
            return None
        t = t[:p] + x['antes'] + t[p + len(x['depois']):]
    return t

# --- documentação da V13 aprovada: linha @conferencia dos sermões e catálogo (primeira camada posterior à V13)
DOC_REG = os.path.join(RV, 'linha-conferencia-v13.json')
DOC_DATA = '2026-12-16'


def sufixo_v13(tomo):
    return 'pontuação de 1883 conferida na imagem e aplicada (V13, aprovada; revisao-1883/pontuacao-aplicacao-tomo%d.json)' % tomo


def linha_v13(linha, tomo):
    """a linha @conferencia com a V13: no tomo 4 no lugar de «pontuação pendente (V13)»; nos tomos 1 a 3, no fim"""
    if tomo == 4:
        if linha.count('pontuação pendente (V13)') != 1:
            raise SystemExit('linha @conferencia do tomo 4 sem «pontuação pendente (V13)»: %s' % linha[:80])
        return linha.replace('pontuação pendente (V13)', sufixo_v13(tomo))
    if 'V13' in linha:
        raise SystemExit('linha @conferencia já cita a V13: %s' % linha[:80])
    return linha + '; ' + sufixo_v13(tomo)


def documentar():
    """troca a linha @conferencia dos 77 sermões de 1883 (registro em revisao-1883/linha-conferencia-v13.json, primeira
    camada de revisao-1883/camadas-posteriores.json) e põe o registro da V13 em revisao_1883.registros do catálogo"""
    if os.path.exists(DOC_REG) or camadas_1883.camadas():
        raise SystemExit('documentação da V13 já feita (ou já há camadas posteriores); nada mudou')
    if not all(os.path.exists(aplicacao_caminho(t)) for t in TOMOS):
        raise SystemExit('V13 não aplicada nos quatro tomos')
    itens, textos = [], O()
    for tomo in TOMOS:
        for cod in ler(tomo)['sha256_texto']:
            t = texto(cod)
            m = list(re.finditer(r'(?m)^@conferencia .*$', t))
            if len(m) != 1:
                raise SystemExit('%s: linha @conferencia' % cod)
            antes = m[0].group(0)
            depois = linha_v13(antes, tomo)
            itens.append(O([('id', cod + '-conferencia-v13'), ('codigo', cod), ('tomo', tomo), ('bloco', '@conferencia'), ('acao', 'S'),
                            ('posicao_antes', m[0].start()), ('posicao_depois', m[0].start()), ('antes', antes), ('depois', depois)]))
            textos[cod] = t[:m[0].start()] + depois + t[m[0].end():]
    rec = O([('_leia', ['Atualização documental da V13 aprovada (autorização do responsável de %s, «Vianney — Aprovação da V13, '
                        'atualização documental e execução da 1C3», seção 3). Gerado por pontuacao_1883.py documentar.' % DOC_DATA,
                        'Só a linha de metadados @conferencia de cada sermão de 1883 muda: no tomo 4, «pontuação pendente (V13)» dá '
                        'lugar à V13 aplicada e aprovada; nos tomos 1 a 3, a V13 é acrescentada no fim. O texto dos sermões não '
                        'muda. Primeira camada posterior à V13 (revisao-1883/camadas-posteriores.json): «posicao_depois» é o '
                        'começo da linha no arquivo.']),
               ('tarefa', 'atualização documental da V13'), ('data', DOC_DATA), ('itens', itens)])
    ind = O([('_leia', ['Camadas de mudanças nos sermões depois da aplicação da V13, na ordem em que foram feitas. Cada registro '
                        'tem itens com «codigo», «posicao_depois» (começo do trecho no texto depois da camada), «antes» e «depois». '
                        'Desfeitas da última para a primeira, volta o texto aplicado da V13, que pontuacao_1883.py, '
                        'auditoria_tomo4.py, medida_1883.py, chamadas_1883.py e os testes conferem com os seus registros '
                        '(ferramentas/homilias/vianney/camadas_1883.py).']),
             ('camadas', [O([('id', 'V13-doc'), ('registro', 'revisao-1883/linha-conferencia-v13.json'), ('data', DOC_DATA),
                             ('tarefa', 'atualização documental da V13: linha @conferencia dos 77 sermões de 1883')])])])
    arq_cat = os.path.join(V, 'catalogo.json')
    cat = json.load(open(arq_cat, encoding='utf-8'), object_pairs_hook=O)
    n = 0
    tomo_de = {x['codigo']: x['tomo'] for x in itens}
    for sm in cat['sermoes']:
        if sm['codigo'] not in tomo_de:
            continue
        r = 'revisao-1883/pontuacao-aplicacao-tomo%d.json' % tomo_de[sm['codigo']]
        if r not in sm['revisao_1883']['registros']:
            sm['revisao_1883']['registros'].append(r)
            n += 1
    for cod, t in textos.items():
        with open(os.path.join(V, 'frances', cod + '.txt'), 'w', encoding='utf-8') as f:
            f.write(t)
    for caminho_, obj in ((DOC_REG, rec), (camadas_1883.INDICE, ind), (arq_cat, cat)):
        with open(caminho_, 'w', encoding='utf-8') as f:
            json.dump(obj, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print('linhas @conferencia trocadas: %d; catálogo: %d sermões com o registro da V13' % (len(itens), n))


def conferir_documentacao(erros, linhas):
    if not os.path.exists(DOC_REG):
        return
    doc = json.load(open(DOC_REG, encoding='utf-8'))
    ids = [c[0] for c in camadas_1883.camadas()]
    if not ids or ids[0] != 'V13-doc':
        erros.append('documentação da V13: não é a primeira camada posterior')
    cat = {x['codigo']: x for x in json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']}
    cods = []
    for tomo in TOMOS:
        for cod in ler(tomo)['sha256_texto']:
            cods.append(cod)
            its = [x for x in doc['itens'] if x['codigo'] == cod]
            v13 = texto_v13(cod)
            t = camadas_1883.depois_de(cod, 'V13-doc')
            if len(its) != 1 or v13 is None or t is None:
                erros.append('%s: documentação da V13 sem registro ou camadas que não se desfazem' % cod)
                continue
            x = its[0]
            if x['tomo'] != tomo or x['depois'] != linha_v13(x['antes'], tomo):
                erros.append('%s: linha @conferencia diferente da regra' % cod)
            m = re.search(r'(?m)^@conferencia .*$', v13)
            if not m or m.group(0) != x['antes'] or m.start() != x['posicao_antes']:
                erros.append('%s: «antes» da linha @conferencia não é a do texto aplicado da V13' % cod)
            if camadas_1883.refazer_itens(v13, doc['itens'], cod) != t:
                erros.append('%s: a documentação da V13 muda algo além da linha @conferencia' % cod)
            if 'revisao-1883/pontuacao-aplicacao-tomo%d.json' % tomo not in cat[cod]['revisao_1883']['registros']:
                erros.append('%s: catálogo sem o registro da V13' % cod)
            if 'pendente (V13)' in texto(cod):
                erros.append('%s: «pendente (V13)» no arquivo' % cod)
    if sorted(x['codigo'] for x in doc['itens']) != sorted(cods):
        erros.append('documentação da V13: sermões diferentes dos da V13')
    linhas.append('documentação da V13: %d linhas @conferencia, catálogo com o registro da V13' % len(doc['itens']))


def conferir():
    erros, linhas = [], []
    for tomo in TOMOS:
        if not os.path.exists(caminho(tomo)):
            erros.append('tomo %d: sem registro' % tomo)
            continue
        reg = ler(tomo)
        if not os.path.exists(aplicacao_caminho(tomo)):
            for cod, h in reg['sha256_texto'].items():
                if sha(texto(cod)) != h:
                    erros.append('tomo %d %s: o arquivo mudou depois do levantamento (nada aplicado neste tomo)' % (tomo, cod))
        else:
            # aplicado: o arquivo de agora é o da aplicação; desfeitas as trocas, volta o texto do levantamento; e o
            # registro gravado é exatamente o que as decisões e a conferência da caixa produzem sobre aquele texto
            ap = json.load(open(aplicacao_caminho(tomo), encoding='utf-8'), object_pairs_hook=O)
            if ap['sha256_antes'] != reg['sha256_texto']:
                erros.append('tomo %d: «sha256_antes» da aplicação não é o texto do levantamento' % tomo)
            originais, v13 = O(), O()
            for cod, h in reg['sha256_texto'].items():
                t = texto_v13(cod)  # o arquivo de agora sem as camadas posteriores registradas (camadas_1883.py)
                if t is None:
                    erros.append('tomo %d %s: as camadas posteriores à V13 não se desfazem' % (tomo, cod))
                    t = ''
                v13[cod] = t
                if sha(t) != ap['sha256_depois'].get(cod):
                    erros.append('tomo %d %s: o arquivo mudou depois da aplicação' % (tomo, cod))
                o = desfazer(t, ap['itens'], cod)
                if o is None or sha(o) != h:
                    erros.append('tomo %d %s: desfazer as trocas registradas não devolve o texto do levantamento' % (tomo, cod))
                originais[cod] = o if o is not None else ''
            if not any(e.startswith('tomo %d ' % tomo) for e in erros):
                rec, depois = calcular(tomo, originais)
                if json.loads(json.dumps(rec)) != json.loads(json.dumps(ap)):
                    erros.append('tomo %d: o registro da aplicação não é o que as decisões produzem' % tomo)
                for cod, t in depois.items():
                    if t != v13[cod]:
                        erros.append('tomo %d %s: o arquivo não é o que as decisões produzem' % (tomo, cod))
                for x in ap['itens']:
                    if not so_pontuacao(x['antes'], x['depois'], x['caixa']):
                        erros.append('%s: a troca mexe em algo além da pontuação' % x['id'])
            linhas.append('tomo %d aplicado: %s' % (tomo, json.dumps(ap['resumo'], ensure_ascii=False)))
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
    if os.path.exists(CAIXA_TSV):  # a conferência da caixa cobre exatamente a lista de pontuacao-caixa.json
        cx = caixa_conferida()
        lista = [i['id'] for i in json.load(open(os.path.join(RV, 'pontuacao-caixa.json'), encoding='utf-8'))['itens']]
        if sorted(cx) != sorted(lista):
            erros.append('caixa: a conferência não cobre exatamente os itens de pontuacao-caixa.json')
        for k, (res, visto, letra, nota) in cx.items():
            if res not in ('confirmada', 'nao_aplicada') or len(letra) != 1 or not letra.isalpha() or not nota:
                erros.append('caixa %s: linha inválida' % k)
        linhas.append('caixa: %d itens conferidos na imagem, %s' % (len(cx), dict(Counter(v[0] for v in cx.values()))))
    if os.path.exists(RECONF_TSV):  # a reconferência: decisões «1883» do padrão da folha em que o OCR 2 não confirma o OCR 1
        rc = reconferencia()
        alvo = []
        for tomo in TOMOS:
            lst = {l.split('\t')[0] for l in open(os.path.join(RV, 'pontuacao-decisoes-tomo%d.tsv' % tomo), encoding='utf-8')
                   if not l.startswith('#')}
            alvo += [i['id'] for i in ler(tomo)['itens'] if i['decisao'] == '1883' and i['id'] not in lst
                     and norm_sinal(i['sinal']['ocr2']) != norm_sinal(i['sinal']['ocr1'])]
        if sorted(rc) != sorted(alvo):
            erros.append('reconferência: os itens não são as decisões padrão em que o OCR 2 não confirma o OCR 1')
        for k, (res, visto, nota) in rc.items():
            if res not in ('confirma', 'errado', 'duvida') or not visto or not nota:
                erros.append('reconferência %s: linha inválida' % k)
        linhas.append('reconferência: %d itens, %s' % (len(rc), dict(Counter(v[0] for v in rc.values()))))
    if os.path.exists(RESP_TSV):  # decisões do responsável: só sobre itens que a reconferência não confirmou
        resp, rc = decisoes_responsavel(), reconferencia()
        todos = O((i['id'], i) for t in TOMOS for i in ler(t)['itens'])
        for k, (dec, leit, nota) in resp.items():
            i, r = todos.get(k), rc.get(k)
            if not i or not r or r[0] == 'confirma':
                erros.append('decisão do responsável %s: fora dos itens não confirmados pela reconferência' % k)
            elif (r[0] == 'errado' and dec not in ('texto', 'outra')) or (r[0] == 'duvida' and dec != 'ilegivel'):
                erros.append('decisão do responsável %s: «%s» não cabe no resultado «%s» da reconferência' % (k, dec, r[0]))
            elif dec == 'texto' and leit != i['sinal']['texto']:
                erros.append('decisão do responsável %s: «texto» com leitura diferente do texto' % k)
            elif dec == 'outra' and (not leit or norm_sinal(leit) != norm_sinal(r[1]) or norm_sinal(leit) == norm_sinal(i['sinal']['texto'])):
                erros.append('decisão do responsável %s: «outra» sem a leitura vista na reconferência' % k)
            elif dec == 'ilegivel' and leit:
                erros.append('decisão do responsável %s: «ilegivel» com leitura' % k)
            if not nota:
                erros.append('decisão do responsável %s: sem nota' % k)
        sem = [k for k, r in rc.items() if r[0] != 'confirma' and k not in resp]
        linhas.append('decisões do responsável: %d, %s; não confirmados sem decisão: %d' % (
            len(resp), dict(Counter(v[0] for v in resp.values())), len(sem)))
    conferir_documentacao(erros, linhas)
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
    elif cmd == 'documentar':
        documentar()
        sys.exit(0 if conferir() else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    elif cmd == 'caixa':
        caixa()
    elif cmd == 'aplicar':
        aplicar(int(sys.argv[2]), simular='--simular' in sys.argv, de_novo='--refazer' in sys.argv)
    else:
        print(__doc__)
