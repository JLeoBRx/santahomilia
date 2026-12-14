"""Tarefa 1C2-08 do tomo 4 (revisão dos registros), fase de revisão: triagem automática das alterações aplicadas
de 1C2-04 a 1C2-07 (registro-tomo4.json, -b, -c, -d; só as com antes ≠ depois), à procura de leituras do OCR
aplicadas por engano. Não muda nenhum texto.

  python3 revisao_registros_1883.py triar <saida.json>

As leituras dos dois OCR de cada item vêm do levantamento (levantamento-tomo4.json: OCR 1, a camada de texto do
PDF; OCR 2, o tesseract). Critérios:
  A  caracteres fora do conjunto esperado, ou letra colada a algarismo ou a «!»/«?» na leitura aplicada;
  B  palavra nova (que não estava no trecho antes) sem outra ocorrência no corpus francês (85 sermões);
  C  o levantamento não deu a triagem «confirmada» (os dois OCR não leem o mesmo), a leitura aplicada difere do
     OCR 2, a leitura foi tirada da imagem (T), ou o item é correção manual sem leitura dos dois OCR;
  D  hífen tirado: a forma sem hífen não ocorre em outro lugar (corpus e OCR 1 dos quatro volumes de 1883), ou a
     forma com hífen ocorre em outro lugar do corpus;
  E  mudança só de maiúscula/minúscula (fora v71-d001, V12);
  F  troca de palavra (A ou T) em que nenhum par novo com as palavras vizinhas ocorre em outro lugar do corpus,
     e algum par antigo ocorre.
Cada item sinalizado é revisto na imagem ampliada de 1883 (fora desta ferramenta); as conclusões ficam em
dados/homilias/vianney/revisao-1883/revisao-registros-tomo4.json.
"""
import json, os, re, sys, unicodedata, collections
import pymupdf
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = R + '/dados/homilias/vianney'
RV = V + '/revisao-1883'
PDFDIR = os.path.join(R, 'Homilia dos Santos', 'Homilia de Santos', 'São João Maria Vianney (1786–1859)')
PAL = re.compile(r"[^\W\d_]+|\d+", re.U)
REGS = [('registro-tomo4.json', '1C2-04'), ('registro-tomo4-b.json', '1C2-05'), ('registro-tomo4-c.json', '1C2-06'), ('registro-tomo4-d.json', '1C2-07')]
if len(sys.argv) < 3 or sys.argv[1] != 'triar':
    sys.exit(__doc__)
LEV = {i['id']: i for i in json.load(open(RV + '/levantamento-tomo4.json'))['itens']}

def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

# corpus atual (85 sermões) e camada de texto (OCR 1) dos quatro volumes de 1883
corpus = collections.Counter()
for f in sorted(os.listdir(V + '/frances')):
    if f.startswith('v') and f.endswith('.txt'):
        for w in PAL.findall(open(V + '/frances/' + f, encoding='utf-8').read()):
            corpus[w.lower()] += 1
ocr1883 = collections.Counter()
for n in sorted(os.listdir(PDFDIR)):
    if n.startswith('Sermons_du_venerable') and n.endswith('.pdf'):
        d = pymupdf.open(os.path.join(PDFDIR, n))
        for pg in d:
            for w in PAL.findall(pg.get_text()):
                ocr1883[w.lower()] += 1

PERMITIDOS = set("abcdefghijklmnopqrstuvwxyzàâäçéèêëîïôöùûüÿœæ" + "ABCDEFGHIJKLMNOPQRSTUVWXYZÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸŒÆ" + "0123456789 ,.;:!?’'«»“”()[]-–—…°\n^")

def novas_palavras(antes, depois):
    a = collections.Counter(w.lower() for w in PAL.findall(antes))
    b = collections.Counter(w.lower() for w in PAL.findall(depois))
    return sorted((b - a).elements()), sorted((a - b).elements())

def caixa(antes, depois):
    """palavras que só mudaram de maiúscula/minúscula"""
    pa, pb = PAL.findall(antes), PAL.findall(depois)
    return [(x, y) for x, y in zip(pa, pb) if x != y and x.lower() == y.lower()]

itens = []
for arq, tarefa in REGS:
    for r in json.load(open(RV + '/' + arq))['itens']:
        if r['antes'] == r['depois']:
            continue
        L = LEV.get(r['id'])
        novas, saidas = novas_palavras(r['antes'], r['depois'])
        crit = []
        # A: caracteres ou combinações típicas de erro de OCR na leitura aplicada
        estranhos = sorted({c for c in r['depois'] if c not in PERMITIDOS})
        if estranhos:
            crit.append('A: caractere fora do conjunto esperado %s' % estranhos)
        if re.search(r'[^\W\d_]\d|\d[^\W\d_°]|[^\W\d_][!?]|!°|\b1[a-zé]', r['depois']):
            crit.append('A: letra colada a algarismo ou a «!»/«?»')
        # B: palavra nova que não ocorre em outro lugar do corpus francês
        raras = []
        for w in novas:
            outras = corpus[w] - collections.Counter(x.lower() for x in PAL.findall(r['depois']))[w]
            if outras <= 0:
                raras.append('%s (corpus 0, OCR 1883 %d)' % (w, ocr1883[w]))
        if raras:
            crit.append('B: palavra nova sem outra ocorrência no corpus: ' + ', '.join(raras))
        # C: os dois OCR do levantamento não leem o mesmo, ou a leitura aplicada não é a do OCR 2
        if L:
            o1, o2 = (L.get('ocr1') or ''), (L.get('ocr2') or '')
            def norm(s): return ' '.join(PAL.findall(s.lower()))
            alvo = norm(r['depois']) if r['acao'] in ('A', 'T', 'H') else None
            if L.get('triagem') != 'confirmada':
                crit.append('C: triagem do levantamento «%s» (OCR 1 «%s», OCR 2 «%s»)' % (L.get('triagem'), o1, o2))
            elif alvo is not None and norm(o2).find(alvo) < 0 and alvo.find(norm(o2)) < 0:
                crit.append('C: leitura aplicada diferente do OCR 2 («%s»)' % o2)
            if r['acao'] == 'T':
                crit.append('C: leitura tirada da imagem (OCR 1 «%s», OCR 2 «%s»)' % (o1, o2))
        else:
            crit.append('C: item sem leitura dos dois OCR no levantamento (correção manual)')
        # D: hífen tirado: forma inexistente, ou composto que existe com hífen
        if r['acao'] == 'H':
            j = r['depois'].lower()
            if corpus[j] - 1 <= 0 and ocr1883[j] <= 1:
                crit.append('D: forma sem hífen sem outra ocorrência (corpus %d, OCR 1883 %d)' % (corpus[j] - 1, ocr1883[j]))
            hif = r['antes'].lower()
            outros = sum(open(V + '/frances/' + f, encoding='utf-8').read().lower().count(hif) for f in os.listdir(V + '/frances') if f.endswith('.txt'))
            if outros:
                crit.append('D: a forma com hífen «%s» ocorre %d vez(es) no corpus' % (r['antes'], outros))
        # E: mudança só de maiúscula/minúscula
        cx = caixa(r['antes'], r['depois'])
        if cx and r['id'] != 'v71-d001':
            crit.append('E: mudança de maiúscula/minúscula %s' % cx)
        itens.append({'id': r['id'], 'tarefa': tarefa, 'registro': arq, 'acao': r['acao'], 'codigo': r['codigo'], 'bloco': r['bloco'],
                      'paginas_1883_pdf': r['paginas_1883_pdf'], 'antes': r['antes'], 'depois': r['depois'],
                      'ocr1': L.get('ocr1') if L else None, 'ocr2': L.get('ocr2') if L else None, 'triagem_levantamento': L.get('triagem') if L else None,
                      'palavras_novas': novas, 'criterios': crit, 'sinalizado': bool(crit)})
c = collections.Counter()
for it in itens:
    for k in {x[0] for x in it['criterios']}:
        c[k] += 1
print('itens', len(itens), 'sinalizados', sum(i['sinalizado'] for i in itens), 'por critério', dict(sorted(c.items())))
print('por tarefa', collections.Counter((i['tarefa'], i['sinalizado']) for i in itens))
for it in itens:
    if it['sinalizado']:
        print(it['id'], it['acao'], repr(it['antes'])[:40], '→', repr(it['depois'])[:40], '|', ' || '.join(it['criterios'])[:260])

# F: contexto. Para as trocas de palavras com vizinhas conhecidas (levantamento), os pares (anterior, nova) e
# (nova, seguinte) ocorrem em outro lugar do corpus? Sinaliza quando nenhum par novo ocorre e algum par antigo ocorre.
toks = []
for f in sorted(os.listdir(V + '/frances')):
    if f.startswith('v') and f.endswith('.txt'):
        toks += [w.lower() for w in PAL.findall(open(V + '/frances/' + f, encoding='utf-8').read())]
bi = collections.Counter(zip(toks, toks[1:]))
toks83 = []
for n in sorted(os.listdir(PDFDIR)):
    if n.startswith('Sermons_du_venerable') and n.endswith('.pdf'):
        for pg in pymupdf.open(os.path.join(PDFDIR, n)):
            toks83 += [w.lower() for w in PAL.findall(pg.get_text())]
bi83 = collections.Counter(zip(toks83, toks83[1:]))
nf = 0
for it in itens:
    L = LEV.get(it['id'])
    if not L or it['acao'] not in ('A', 'T') or not L.get('contexto'):
        continue
    pa = [w.lower() for w in PAL.findall(it['antes'])]
    pd = [w.lower() for w in PAL.findall(it['depois'])]
    ant = [w.lower() for w in PAL.findall(L['contexto'][0])][-1:]
    seg = [w.lower() for w in PAL.findall(L['contexto'][1])][:1]
    def pares(meio):
        s = ant + meio + seg
        return list(zip(s, s[1:]))
    novos, velhos = pares(pd), pares(pa)
    # o próprio lugar conta uma vez no corpus atual (já com a troca): desconta
    cn = [bi[p] - 1 for p in novos]
    cv = [bi[p] for p in velhos]
    c83 = [bi83[p] for p in novos]
    it['contexto_pares'] = {'novos': [' '.join(p) for p in novos], 'corpus_novos': cn, 'ocr1883_novos': c83, 'velhos': [' '.join(p) for p in velhos], 'corpus_velhos': cv}
    if novos and all(x <= 0 for x in cn) and any(x > 0 for x in cv):
        it['criterios'].append('F: nenhum par novo de palavras vizinhas ocorre em outro lugar do corpus; o antigo ocorre (%s → %s)' % (velhos, novos))
        it['sinalizado'] = True
        nf += 1

# integridade: cada leitura aplicada continua no texto (ou foi trocada depois por outra troca registrada)
txt = {c: open(V + '/frances/%s.txt' % c, encoding='utf-8').read() for c in {i['codigo'] for i in itens}}
falta = []
for it in itens:
    d = it['depois'].replace('\n', ' ')
    t = txt[it['codigo']].replace('\n', ' ')
    if d and d not in t:
        falta.append(it['id'])
json.dump(itens, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('F sinalizou', nf, '| sinalizados agora', sum(i['sinalizado'] for i in itens))
print('leituras aplicadas que não estão no texto tal qual:', falta)
for it in itens:
    if any(c.startswith('F') for c in it['criterios']):
        print(it['id'], it['acao'], repr(it['antes']), '→', repr(it['depois']), it['contexto_pares'])
