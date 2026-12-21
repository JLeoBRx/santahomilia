#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Levantamento das diferenças entre o texto de trabalho (frances/vNN.txt) e a edição de 1883, por categoria,
para a conferência na imagem (Etapa 1C2, tarefa 1C2-02). Não altera o texto de trabalho.

  levantar <tomo> <pasta-ocr2> <saida-dir> [<arquivo>]
      grava as folhas de conferência em <saida-dir> (folha-<categoria>-NNN.png, com o índice de cada
      categoria) e o levantamento em <arquivo> (por padrão, <saida-dir>/levantamento.json)

Usa duas leituras independentes da digitalização de 1883:
  OCR 1  a camada de texto do PDF (a mesma das passadas de revisao_1883.py);
  OCR 2  o tesseract (parenteses_1883.py segundo_ocr <tomo> <pasta-ocr2>, arquivo ocr2-tomoN.json).

Categorias (cada diferença entra numa só):
  palavras    palavras diferentes, a mais ou a menos: as passadas a e b de revisao_1883.py preparar, com os
              mesmos ids (vNN-NNN e vNN-bNNN) que a 1C2-03 e a 1C2-05 vão decidir. Inclui os acentos que
              distinguem palavras ou formas (a/à, la/là, ou/où, fit/fît…), tirados da categoria ortografia.
  pontuacao   sinais , ; : . ! ? … e travessão entre duas palavras que os dois lados têm (vNN-sNNN)
  hifens      hífen entre duas palavras; hífen no meio de uma palavra; as mesmas letras juntas num lado
              e separadas no outro (vNN-hNNN)
  ortografia  a mesma palavra com outras maiúsculas, outros acentos ou outra ligadura (vNN-oNNN)
  estrutura   números de seção e enumerações (I., II., 1°…) (vNN-eNNN)
  chamadas    chamada de nota de 1883 sem chamada no texto de trabalho naquele ponto (vNN-nNNN)
Fora da contagem, só contados: os parênteses (decisão V11), as aspas (o texto de trabalho usa “ ” onde
1883 usa « »), o espaçamento, o travessão depois do número de seção («I. –», convenção do texto de
trabalho, mantida nos tomos 1 a 3), o corte de palavra no fim da linha em 1883, as chamadas que só o texto
de trabalho tem (notas de 1893 ou do projeto) e os rodapés de 1883 que o OCR 1 leu no corpo.

Triagem automática de cada diferença que o OCR 1 mostra:
  confirmada     o OCR 2 lê o mesmo que o OCR 1;
  ruido          o OCR 2 lê como o texto de trabalho (a diferença é erro de leitura do OCR 1);
  indeterminada  o OCR 2 lê uma terceira coisa, ou não leu o trecho.
A triagem não decide nada: só ordena o trabalho. Cada diferença é conferida na imagem na 1C2-03.
"""
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import colacionar_1883 as C  # noqa: E402
import parenteses_1883 as P  # noqa: E402
import revisao_1883 as R  # noqa: E402

V = R.V
LETRAS = R.LETRAS
CHAMADA_T = re.compile(r'\[\^[^\]]+\]')
# chamada de nota de 1883 no corpo: «(1)», que os OCR leem também «(i)», «(l)», «(I)», «(t)», «(4)», «(*)»
CHAMADA_1883 = re.compile(r'\(\s*[\dIiltjJ*]{1,2}\s*[)jJ]')
SINAIS = ',;:.!?…–'
ROMANO = re.compile(r'^(?:I{1,3}|IV|VI{0,3}|IX|XI{0,3}|X)$')
# acentos que distinguem palavras ou formas verbais: diferença de palavra, não de grafia
PARES_DISTINTIVOS = {frozenset(p) for p in [('a', 'à'), ('la', 'là'), ('ou', 'où'), ('du', 'dû'), ('des', 'dès'),
                                               ('sur', 'sûr'), ('sure', 'sûre'), ('mur', 'mûr'), ('cru', 'crû'), ('tache', 'tâche')]}
SUBJUNTIVO = re.compile(r'^(.*[^a])[îû](n?t)$|^(.*)â(t)$')  # fît/fit, eût/eut, obtînt/obtint (passado simples × subjuntivo); não paraît/parait


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def distintivo(a, b):
    a, b = a.lower(), b.lower()
    if frozenset((a, b)) in PARES_DISTINTIVOS:
        return True
    for x, y in ((a, b), (b, a)):
        m = SUBJUNTIVO.match(x)
        if m and sem_acento(x) == y:
            return True
    return False


# ------------------------------------------------------------------ leituras de 1883

def palavras_ocr2(ocr2, pal1, p0, p1):
    """palavras do OCR 2 no corpo das páginas p0..p1, na ordem do tesseract. O corpo é a faixa vertical
    que as palavras do OCR 1 ocupam na página (sem o título corrente e sem os rodapés)."""
    out = []
    for p in range(p0, p1 + 1):
        corpo = [b for w in pal1 if w['p'] == p for b in w['bbox']]
        if not corpo or str(p) not in ocr2:
            continue
        y_min, y_max = min(b[1] for b in corpo) - 2, max(b[3] for b in corpo) + 2
        pag, linha, ult = [], 0, None
        for x0, y0, x1, y1, t in ocr2[str(p)]:
            yc = (y0 + y1) / 2
            if not (y_min <= yc <= y_max):
                continue
            if ult and (x0 < ult[0] - 20 or abs(yc - (ult[1] + ult[3]) / 2) > (y1 - y0) * 0.7):
                linha += 1
            ult = (x0, y0, x1, y1)
            pag.append({'p': p, 'bbox': [(x0, y0, x1, y1)], 'linha': (p, linha), 't': t})
        k = 0
        while k < len(pag):  # palavra cortada por hífen no fim da linha, como em palavras_1883
            w = pag[k]
            prox = pag[k + 1] if k + 1 < len(pag) else None
            if prox and w['t'].endswith('-') and len(w['t']) > 1 and prox['linha'] != w['linha'] and prox['t'][:1].islower():
                junto = w['t'][:-1] + prox['t']
                base = re.match(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ’']+", junto)
                if base and C.norm_palavra(base.group(0).split("'")[-1].split('’')[-1]) in C.VOCABULARIO:
                    w = {'p': w['p'], 'bbox': w['bbox'] + prox['bbox'], 'linha': prox['linha'], 't': junto}
                    k += 1
            out.append(w)
            k += 1
    return out


def leitura(pal):
    """texto corrido (palavras separadas por um espaço) e tokens com a posição de cada um nele"""
    J, offs = '', []
    for w in pal:
        offs.append(len(J))
        J += w['t'] + ' '
    to = [{'n': C.norm_palavra(m.group(0)), 'w': i, 'ini': offs[i] + m.start(), 'fim': offs[i] + m.end()}
          for i, w in enumerate(pal) for m in LETRAS.finditer(w['t'])]
    return J, to


def alinhar(a, to):
    """mapa token do texto -> token do OCR (palavras iguais) e as operações do alinhamento"""
    b = [x['n'] for x in to]
    j0, j9 = R.recortar(a, b)
    sm = C.difflib.SequenceMatcher(None, a, b[j0:j9], autojunk=False)
    mapa = {}
    for bl in sm.get_matching_blocks():
        for d in range(bl.size):
            mapa[bl.a + d] = j0 + bl.b + d
    ops = [(op, i1, i2, j0 + j1, j0 + j2) for op, i1, i2, j1, j2 in sm.get_opcodes()]
    return mapa, ops


class Lado:
    """uma leitura de 1883 alinhada ao texto"""

    def __init__(self, pal, a):
        self.pal = pal
        self.J, self.to = leitura(pal)
        self.m, self.ops = alinhar(a, self.to) if self.to else ({}, [])

    def ancoras(self, i1, i2, alcance=4):
        """tokens do texto, antes de i1 e a partir de i2, que esta leitura tem (no máximo `alcance` adiante)"""
        ka = next((k for k in range(i1 - 1, max(-1, i1 - 1 - alcance), -1) if k in self.m), None)
        kb = next((k for k in range(i2, i2 + alcance) if k in self.m), None)
        if ka is None or kb is None or self.m[kb] <= self.m[ka]:
            return None
        return ka, kb

    def entre(self, ka, kb):
        """o que esta leitura tem entre os tokens ka e kb do texto"""
        return self.J[self.to[self.m[ka]]['fim']:self.to[self.m[kb]]['ini']]


def normas(s):
    return [C.norm_palavra(m.group(0)) for m in LETRAS.finditer(CHAMADA_T.sub(' ', CHAMADA_1883.sub(' ', s)))]


# ------------------------------------------------------------------ sinais entre duas palavras

def intervalo(J, to, j, jn):
    """o que o OCR tem entre os tokens j e jn; None se houver outra palavra no meio (só chamadas de nota
    e sinais podem estar entre eles)"""
    g = J[to[j]['fim']:to[jn]['ini']]
    resto = CHAMADA_1883.sub(' ', g)
    if re.search(r'[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ\d]', resto):
        return None
    return g


def analisar(g, texto):
    """sinais de um intervalo entre duas palavras: pontuação, hífen, chamadas, parênteses, aspas"""
    if texto:
        chamadas = len(CHAMADA_T.findall(g))
        g = CHAMADA_T.sub(' ', g)
        quebra = bool(re.search(r'\n\n@', g))
        g = re.sub(r'\n\n@[^\n]*\n', ' ', g)
    else:
        chamadas = len(CHAMADA_1883.findall(g))
        g = CHAMADA_1883.sub(' ', g)
        quebra = False
    par = (g.count('('), g.count(')'))
    aspas = len(re.findall(r'[«»“”"]|<<|>>', g))
    g = re.sub(r'[()«»“”"]|<<|>>', ' ', g)
    g = re.sub(r'\.{2,}', '…', g).replace('—', '–')
    hifen = g.startswith('-')  # hífen colado à palavra anterior (também no fim da linha)
    resto = g[1:] if hifen else g
    resto = re.sub(r'(^|\s)-+(?=\s|$)', r'\1–', resto)  # traço solto: travessão
    sinais = ''.join(ch for ch in resto if ch in SINAIS)
    return {'sinais': sinais, 'hifen': hifen, 'chamadas': chamadas, 'par': par, 'aspas': aspas, 'quebra': quebra}


def triagem(t, o1, o2):
    if o2 is None:
        return 'indeterminada'
    if o2 == t:
        return 'ruido'
    if o2 == o1:
        return 'confirmada'
    return 'indeterminada'


def sub_pontuacao(t, o):
    """subcategoria de uma diferença de pontuação (t: sinais do texto, o: sinais de 1883)"""
    if t.replace('–', '') == o.replace('–', ''):
        return 'travessão só no texto' if t.count('–') > o.count('–') else 'travessão só em 1883'
    if t.replace(',', '') == o.replace(',', ''):
        return 'vírgula a mais no texto' if t.count(',') > o.count(',') else 'vírgula a menos no texto'
    if not o:
        return 'outro sinal a mais no texto'
    if not t:
        return 'outro sinal a menos no texto'
    return 'sinal trocado'


def forma(s):
    """o modo de escrever as letras de um trecho: palavras e o que as separa (hífen, espaço, apóstrofo);
    o corte de palavra no fim da linha («véri- table») conta como palavra junta"""
    s = re.sub(r"[’']", "'", CHAMADA_T.sub('', s))
    s = re.sub(r'[^\w\-\' ]', ' ', s)
    s = re.sub(r'(\w)- +(?=[a-zà-ÿœæ])', r'\1', s)
    return sem_acento(re.sub(r' +', ' ', s).strip().lower())


# ------------------------------------------------------------------ levantamento

class Sermao:
    def __init__(self, s, doc, ocr2):
        self.cod = s['codigo']
        self.partes = R.ler_sermao(self.cod)
        self.texto = '\n\n'.join(self.partes)
        self.base = [0]
        for p in self.partes[:-1]:
            self.base.append(self.base[-1] + len(p) + 2)
        self.tt = P.tokens_texto(self.partes)
        self.a = [x['n'] for x in self.tt]
        p0, p1 = s['paginas_1883_pdf']
        pal1 = P.juntar_hifen(R.palavras_1883(doc, p0, p1))
        self.o1 = Lado(pal1, self.a)
        self.o2 = Lado(palavras_ocr2(ocr2, pal1, p0, p1), self.a)

    def tokens_do_trecho(self, parte, ini, fim):
        """tokens do texto entre as posições ini e fim da parte (como nos itens de montar_itens)"""
        a0, a1 = self.base[parte] + ini, self.base[parte] + fim
        i1 = next((i for i, x in enumerate(self.tt) if x['ini'] >= a0), len(self.tt))
        i2 = next((i for i, x in enumerate(self.tt) if x['ini'] >= a1 and i >= i1), len(self.tt))
        if a1 > a0 and i2 == i1:
            i2 = i1 + 1
        return i1, i2

    def leituras(self, i1, i2, alcance=6):
        """o que o texto, o OCR 1 e o OCR 2 têm entre as mesmas âncoras (palavras que os três têm),
        a mais próxima antes de i1 e a mais próxima a partir de i2"""
        ambos = lambda k: k in self.o1.m and k in self.o2.m  # noqa: E731
        ka = next((k for k in range(i1 - 1, max(-1, i1 - 1 - alcance), -1) if ambos(k)), None)
        kb = next((k for k in range(i2, min(len(self.tt), i2 + alcance)) if ambos(k)), None)
        if ka is None or kb is None or self.o1.m[kb] <= self.o1.m[ka] or self.o2.m[kb] <= self.o2.m[ka]:
            return None
        t = self.texto[self.tt[ka]['fim']:self.tt[kb]['ini']]
        return t, self.o1.entre(ka, kb), self.o2.entre(ka, kb)

    def item(self, i_ini, i_fim, j, jn):
        """campos comuns (texto, recorte e marcação na página) de um item entre os tokens i_ini e i_fim do texto,
        com as palavras j..jn do OCR 1"""
        tt, texto, pal = self.tt, self.texto, self.o1.pal
        k = tt[i_ini]['parte']
        rot = self.partes[k].split('\n')[0]
        ini, fim = tt[i_ini]['ini'], tt[i_fim]['fim']
        w0, w1 = self.o1.to[j]['w'], self.o1.to[jn]['w']
        ctx0, ctx1 = max(0, w0 - 4), min(len(pal) - 1, w1 + 4)
        return {'codigo': self.cod, 'parte': k, 'bloco': rot,
                'antes': texto[ini:fim],
                'ctx_trabalho': [texto[max(self.base[k] + len(rot) + 1, ini - 60):ini].replace('\n', ' '),
                                 texto[fim:fim + 60].replace('\n', ' ')],
                'ocr': ' '.join(w['t'] for w in pal[w0:w1 + 1]),
                'marcar': [[w['p'], list(b)] for w in pal[w0:w1 + 1] for b in w['bbox']],
                'ponto': None,
                'recorte': [[w['p'], list(b)] for w in pal[ctx0:ctx1 + 1] for b in w['bbox']],
                'pagina_1883_pdf': sorted({w['p'] for w in pal[w0:w1 + 1]})}


CORPUS = []


def COMPOSTA(t):
    """palavra composta escrita sempre com hífen no texto de trabalho (c’est-à-dire): a forma com hífen
    aparece ao menos 3 vezes e a forma junta nenhuma"""
    if not CORPUS:
        CORPUS.append('\n'.join(open(os.path.join(V, 'frances', f), encoding='utf-8').read()
                                for f in sorted(os.listdir(os.path.join(V, 'frances'))) if f.startswith('v') and not f.startswith('v00')).lower())
    c = CORPUS[0]
    junta = t.replace('-', '').lower()
    return c.count(t.lower()) >= 3 and not re.search(r'(?<![\w-])' + re.escape(junta) + r'(?![\w-])', c)


def levantar_sermao(S, fora):
    itens = []
    cham = Counter()
    tt, texto, o1, o2 = S.tt, S.texto, S.o1, S.o2

    def novo(cat, sub, it, t, l1, l2, tri=None):
        letra = {'pontuacao': 's', 'hifens': 'h', 'ortografia': 'o', 'estrutura': 'e', 'chamadas': 'n'}[cat]
        it.update(id='%s-%s%03d' % (S.cod, letra, sum(1 for x in itens if x['categoria'] == cat) + 1),
                  categoria=cat, subcategoria=sub, tipo=cat + ' · ' + sub,
                  texto_de_trabalho=t, ocr1=l1, ocr2=l2, triagem=tri or triagem(t, l1, l2))
        itens.append(it)

    # 1. entre duas palavras seguidas do texto que o OCR 1 também tem seguidas: pontuação, hífen, chamadas
    for i in range(len(tt) - 1):
        if i not in o1.m or i + 1 not in o1.m:
            continue
        j, jn = o1.m[i], o1.m[i + 1]
        if jn <= j:
            continue
        g1 = intervalo(o1.J, o1.to, j, jn)
        if g1 is None:
            continue
        gt = texto[tt[i]['fim']:tt[i + 1]['ini']]
        if '\n\n' in gt and not re.match(r'^[^\n]*\n\n@paragrafo \d+\n[^\n]*$', gt):
            continue  # só entre parágrafos seguidos
        st, s1 = analisar(gt, True), analisar(g1, False)
        s2 = None
        if i in o2.m and i + 1 in o2.m and o2.m[i + 1] > o2.m[i]:
            g2 = intervalo(o2.J, o2.to, o2.m[i], o2.m[i + 1])
            s2 = analisar(g2, False) if g2 is not None else None
        if st['par'] != s1['par']:
            fora['parenteses: o OCR 1 não leu como no texto (V11)'] += 1
        elif st['par'] != (0, 0):
            fora['parenteses: sinais iguais no texto e no OCR 1'] += st['par'][0] + st['par'][1]
        if st['aspas'] or s1['aspas']:
            fora['aspas (convenção “ ” do texto de trabalho)'] += 1
        ctx = lambda: S.item(i, i + 1, j, jn)  # noqa: E731
        sig_t, sig_1 = st['sinais'], s1['sinais']
        sig_2 = s2['sinais'] if s2 else None
        inicio_secao = (i == 0 or tt[i - 1]['parte'] != tt[i]['parte']) and ROMANO.match(texto[tt[i]['ini']:tt[i]['fim']])
        if inicio_secao and sig_t.replace('–', '') == sig_1.replace('–', '') and sig_t != sig_1:
            fora['travessão depois do número de seção (convenção do texto de trabalho)'] += 1
        elif sig_t != sig_1:
            sub = sub_pontuacao(sig_t, sig_1) + (' (fim de parágrafo)' if st['quebra'] else '')
            novo('pontuacao', sub, ctx(), sig_t, sig_1, sig_2)
            if st['par'] != (0, 0) or s1['par'] != (0, 0):
                itens[-1]['junto_a_parentese_V11'] = True
        if st['hifen'] != s1['hifen']:
            w, wn = o1.pal[o1.to[j]['w']], o1.pal[o1.to[jn]['w']]
            fim_linha = w['t'].endswith('-') and wn['linha'] != w['linha']
            sub = ('hífen em 1883, não no texto' if s1['hifen'] else 'hífen no texto, não em 1883') + (' (no fim da linha em 1883)' if fim_linha else '')
            novo('hifens', sub, ctx(), '-' if st['hifen'] else '', '-' if s1['hifen'] else '', ('-' if s2['hifen'] else '') if s2 else None)
        if s1['chamadas']:
            cham['chamadas_1883_achadas'] += s1['chamadas']
        if s1['chamadas'] and not st['chamadas']:
            novo('chamadas', 'chamada de 1883 sem chamada no texto neste ponto', ctx(), '', '(%d)' % s1['chamadas'],
                 ('(%d)' % s2['chamadas'] if s2['chamadas'] else '') if s2 else None)
        elif st['chamadas'] and not s1['chamadas']:
            fora['chamadas só no texto de trabalho (notas de 1893 ou do projeto)'] += st['chamadas']
            cham['chamadas_so_no_texto'] += st['chamadas']
        elif st['chamadas']:
            fora['chamadas no mesmo ponto em 1883 e no texto'] += 1
            cham['chamadas_no_mesmo_ponto'] += 1

    # 2. a mesma palavra escrita de outro modo (maiúsculas, acentos, ligadura)
    for i, j in sorted(o1.m.items()):
        wt = texto[tt[i]['ini']:tt[i]['fim']]
        w1 = o1.J[o1.to[j]['ini']:o1.to[j]['fim']]
        if wt == w1 or wt.isdigit():
            continue
        w2 = o2.J[o2.to[o2.m[i]]['ini']:o2.to[o2.m[i]]['fim']] if i in o2.m else None
        if distintivo(wt, w1):
            cat, sub = 'palavras', 'acento que distingue palavras ou formas (a/à, fit/fît…)'
        elif wt.lower() == w1.lower():
            cat, sub = 'ortografia', 'maiúscula/minúscula'
        elif sem_acento(wt) == sem_acento(w1):
            cat, sub = 'ortografia', 'acento em maiúscula' if any(x != y and (x.isupper() or y.isupper()) for x, y in zip(wt, w1)) else 'acentos'
        elif sem_acento(wt).lower() == sem_acento(w1).lower():
            cat, sub = 'ortografia', 'maiúscula e acento'
        else:
            cat, sub = 'ortografia', 'ligadura (œ, æ)'
        if cat == 'palavras':  # fica entre as palavras, com id próprio (vNN-aNNN)
            it = S.item(i, i, j, j)
            it.update(id='%s-a%03d' % (S.cod, sum(1 for x in itens if x['id'].startswith(S.cod + '-a')) + 1),
                      categoria=cat, subcategoria=sub, tipo=cat + ' · ' + sub, texto_de_trabalho=wt, ocr1=w1, ocr2=w2,
                      triagem=triagem(wt, w1, w2))
            itens.append(it)
        else:
            novo(cat, sub, S.item(i, i, j, j), wt, w1, w2)

    # 3. as mesmas letras juntas num lado e separadas no outro, ou com hífen no meio da palavra
    for op, i1, i2, j1, j2 in o1.ops:
        if op != 'replace' or ''.join(S.a[i1:i2]) != ''.join(x['n'] for x in o1.to[j1:j2]) or (i2 - i1) == (j2 - j1):
            continue
        t = texto[tt[i1]['ini']:tt[i2 - 1]['fim']]
        l1 = o1.J[o1.to[j1]['ini']:o1.to[j2 - 1]['fim']]
        if forma(t) == forma(l1):
            fora['corte de palavra no fim da linha em 1883 (a mesma palavra)'] += 1
            continue
        lt = S.leituras(i1, i2)
        l2 = None
        if lt:
            l2 = lt[2].strip()
            l2 = l2 if l2 else None
        ft, f1, f2 = forma(t), forma(l1), (forma(l2) if l2 else None)
        if (i2 - i1) > (j2 - j1):  # o texto separa o que 1883 junta
            if '-' in t and ' ' not in t.strip() and COMPOSTA(t):
                fora['hífen de palavra composta que o OCR 1 juntou (c’est-à-dire…)'] += 1
                continue
            sub = ('hífen no meio da palavra só no texto' if '-' in t and ' ' not in t.strip()
                   else 'duas palavras no texto, uma em 1883')
        else:
            sub = 'hífen em 1883, palavra junta no texto' if '-' in l1 else 'uma palavra no texto, duas em 1883'
        novo('hifens', sub, S.item(i1, i2 - 1, j1, j2 - 1), t, l1, l2, tri=triagem(ft, f1, f2))

    # 4. números de seção e enumerações: começo de parágrafo («II.») e número antes de «°»
    def numeral(s, romano):
        s = re.sub(r'[\s.,;:–—\-°*]', '', s)
        return s.translate(str.maketrans('lL1i|!', 'IIIIII')) if romano else s.translate(str.maketrans('lIi|!', '11111'))
    for i, x in enumerate(tt):
        wt = texto[x['ini']:x['fim']]
        depois = texto[x['fim']:x['fim'] + 2]
        inicio = i == 0 or tt[i - 1]['parte'] != x['parte']
        romano = inicio and ROMANO.match(wt) and depois.startswith('.')
        if not (romano or (wt.isdigit() and depois.startswith('°'))):
            continue
        if i in o1.m and o1.J[o1.to[o1.m[i]]['ini']:o1.to[o1.m[i]]['fim']] == wt:
            fora['números de seção e enumerações iguais'] += 1
            continue
        lt = S.leituras(i, i + 1)
        if not lt:
            continue
        n1, n2 = numeral(lt[1], romano), numeral(lt[2], romano)
        if n1 == wt:
            fora['números de seção e enumerações iguais'] += 1
            continue
        j = o1.m.get(i) if i in o1.m else o1.m[o1.ancoras(i, i + 1, 4)[0]]
        novo('estrutura', 'número de seção ou enumeração', S.item(i, i, j, j), wt, lt[1].strip(), lt[2].strip(), tri=triagem(wt, n1, n2))
    for m in re.finditer(r'[!|][°0-9]', texto):  # enumeração estragada no texto de trabalho («!°» por «1°»)
        k = max(kk for kk in range(len(S.base)) if S.base[kk] <= m.start())
        rot = S.partes[k].split('\n')[0]
        if not (rot.startswith('@paragrafo') or rot == '@epigrafe'):
            continue
        i_prev = max(ii for ii in range(len(tt)) if tt[ii]['fim'] <= m.start())
        lt = S.leituras(i_prev + 1, i_prev + 1)
        if not lt or i_prev not in o1.m:
            continue
        it = S.item(i_prev, i_prev, o1.m[i_prev], o1.m[i_prev])
        it['antes'] = texto[tt[i_prev]['ini']:m.end() + 1]
        n1, n2 = numeral(lt[1], False), numeral(lt[2], False)
        novo('estrutura', 'enumeração estragada no texto de trabalho («!°»)', it, m.group(0), lt[1].strip(), lt[2].strip(),
             tri=triagem('!', n1, n2) if n1 else 'indeterminada')
    # chamadas de nota (contagem para as tarefas de notas, 1C2-09 a 1C2-12): as de 1883 achadas pelo OCR 1
    # entre duas palavras do texto, e as do texto de trabalho
    contagem = OrderedDict([('chamadas_no_texto', len(CHAMADA_T.findall('\n\n'.join(p for p in S.partes if p.startswith('@paragrafo') or p.startswith('@epigrafe'))))),
                            ('chamadas_1883_achadas', cham['chamadas_1883_achadas']),
                            ('chamadas_no_mesmo_ponto', cham['chamadas_no_mesmo_ponto']),
                            ('chamadas_so_no_texto', cham['chamadas_so_no_texto'])])
    return itens, contagem


def categoria_palavras(it):
    """categoria de um item das passadas a e b (revisao_1883.py preparar)"""
    ocr = it['ocr']
    if re.match(r'^\(\s*[\dIil]\s*\)', ocr.strip()) or re.search(r'\(\s*[\dIil1]\s*\)\s+[A-ZÀ-Ý][^()]*\b(note|Voir|Trait|raconté|vénérable|Vénérable)', ocr):
        return 'rodape_no_corpo', 'rodapé de 1883 que o OCR 1 leu no corpo (não é diferença do texto)'
    curtos = re.findall(r"\S+", it['antes'] + ' ' + ocr)
    if curtos and all(re.fullmatch(r'[IVXL]{1,4}\.?|\d{1,2}[.;°]?|[!;:,.–-]+', w) for w in curtos):
        return 'estrutura', 'número de seção ou enumeração'
    if re.fullmatch(r'(?:[^\s]\s){3,}[^\s]?.*', ocr) or re.search(r'[*^®]', ocr):
        return 'palavras', 'primeira linha em letras espaçadas ou capitular (o OCR 1 lê mal)'
    return 'palavras', it['tipo']


def levantar(tomo, pasta_ocr2, saida):
    os.makedirs(saida, exist_ok=True)
    P.vocabulario()
    for f in os.listdir(os.path.join(V, 'frances')):
        if f.startswith('v') and not f.startswith('v00'):
            for m in LETRAS.finditer(open(os.path.join(V, 'frances', f), encoding='utf-8').read()):
                C.VOCABULARIO.add(C.norm_palavra(m.group(0)))
    ocr2 = json.load(open(os.path.join(pasta_ocr2, 'ocr2-tomo%d.json' % tomo)))
    doc = P.documento(tomo)
    superficie = R.vocabulario_superficie()
    todos, fora, por_sermao = [], Counter(), OrderedDict()
    for s in P.sermoes(tomo):
        S = Sermao(s, doc, ocr2)
        pal = []
        # palavras: as passadas a e b, com os ids que a 1C2-03 e a 1C2-05 usarão
        for passada in ('a', 'b'):
            for it in R.montar_itens(S.cod, S.partes, doc, s['paginas_1883_pdf'], superficie, 0, passada):
                cat, sub = categoria_palavras(it)
                i1, i2 = S.tokens_do_trecho(it['parte'], it['ini'], it['fim'])
                lt = S.leituras(i1, i2)
                if cat == 'rodape_no_corpo':
                    tri, l2 = 'não se aplica', None
                elif lt:
                    l2 = lt[2].strip()
                    tri = triagem(normas(lt[0]), normas(lt[1]), normas(lt[2]))
                else:
                    tri, l2 = 'indeterminada', None
                it.update(categoria=cat, subcategoria=sub, passada=passada, texto_de_trabalho=it['antes'], ocr1=it['ocr'],
                          ocr2=l2, triagem=tri,
                          pagina_1883_pdf=sorted({p for p, _ in it['marcar']} or ({it['ponto'][0]} if it['ponto'] else set())))
                it.pop('padrao', None)
                pal.append(it)
        outros, contagem = levantar_sermao(S, fora)
        todos += pal + outros
        por_sermao[S.cod] = OrderedDict([('titulo', s.get('titulo', '')), ('paginas_1883_pdf', s['paginas_1883_pdf']),
                                          ('palavras_do_texto', len(S.tt)), ('alinhadas_ocr1', len(S.o1.m)), ('alinhadas_ocr2', len(S.o2.m))]
                                         + list(contagem.items()))
    cont = Counter((it['categoria'], it['triagem']) for it in todos)
    for k, v in sorted(cont.items()):
        print('%-16s %-14s %4d' % (k[0], k[1], v))
    print('fora da contagem:', json.dumps(dict(fora), ensure_ascii=False))
    return todos, doc, fora, por_sermao


def folhas(saida, doc, itens, prefixo='folha'):
    """folhas de conferência com os recortes das páginas (as mesmas de revisao_1883.py), com a triagem
    e, para as categorias novas, a leitura dos dois OCR"""
    desenho = []
    for it in itens:
        d = dict(it)
        d['tipo'] = '%s · %s' % (it['subcategoria'] if it['categoria'] != 'palavras' else it['tipo'], it['triagem'])
        if it['categoria'] == 'palavras' and it.get('passada'):
            pass  # a proposta é a de revisao_1883.py
        else:
            mostra = lambda v: '∅' if v == '' else (v if v is not None else 'não leu')  # noqa: E731
            d['proposta'] = 'OCR 1: %s · OCR 2: %s · texto: %s' % (mostra(it['ocr1']), mostra(it['ocr2']), mostra(it['texto_de_trabalho']))
        desenho.append(d)
    return R.desenhar(doc, desenho, saida, prefixo=prefixo)


ORDEM = ['palavras', 'estrutura', 'chamadas', 'pontuacao', 'hifens', 'ortografia', 'rodape_no_corpo']


LEIA = [
    'Levantamento das diferenças entre o texto de trabalho e a edição de 1883 (Etapa 1C2, tarefa 1C2-02), feito por '
    'ferramentas/homilias/vianney/levantamento_1883.py. O texto de trabalho não foi alterado: cada item guarda a leitura '
    'do texto de trabalho como estava, para a conferência individual na imagem (1C2-03 em diante).',
    'Duas leituras independentes da digitalização de 1883: OCR 1 (a camada de texto do PDF, a mesma das passadas da '
    'revisão) e OCR 2 (tesseract, gerado por parenteses_1883.py segundo_ocr). Triagem de cada diferença que o OCR 1 '
    'mostra: «confirmada» (o OCR 2 lê o mesmo que o OCR 1), «ruido» (o OCR 2 lê como o texto de trabalho: erro de '
    'leitura do OCR 1), «indeterminada» (o OCR 2 lê outra coisa ou não leu o trecho). A triagem não decide nada: só '
    'ordena a conferência, que é feita na imagem.',
    'Categorias: palavras (passadas a e b de revisao_1883.py, ids vNN-NNN e vNN-bNNN, e os acentos que distinguem '
    'palavras ou formas, vNN-aNNN); estrutura (números de seção e enumerações, vNN-eNNN); chamadas (chamada de nota de '
    '1883 sem chamada no texto naquele ponto, vNN-nNNN); pontuacao (vNN-sNNN); hifens (vNN-hNNN); ortografia '
    '(maiúsculas, acentos e ligaduras da mesma palavra, vNN-oNNN); rodape_no_corpo (rodapé de 1883 que o OCR 1 leu '
    'no corpo: não é diferença do texto). Cada diferença entra numa só categoria.',
    'Fora da contagem (fora_da_contagem): os parênteses (decisão V11), as aspas (o texto de trabalho usa “ ” onde '
    '1883 usa « »), o espaçamento, o travessão depois do número de seção («I. –», mantido nos tomos 1 a 3), o corte de '
    'palavra no fim da linha em 1883, o hífen de palavra composta que o OCR juntou, as chamadas que só o texto de '
    'trabalho tem (notas de 1893 ou do projeto) e as chamadas de 1883 no mesmo ponto do texto.',
    'Limites: só se compara o que fica entre duas palavras que o texto e o OCR 1 têm seguidas; trechos que o OCR 1 '
    'leu mal (primeira linha em letras espaçadas, capitulares) ficam como palavras indeterminadas. Os dois OCR '
    'confundem às vezes 1 e 4 e não leem bem o acento circunflexo do i; a triagem dessas diferenças é fraca.',
    'Campos de cada item: texto_de_trabalho (o trecho como está no texto), contexto (antes e depois), ocr1 (as '
    'palavras do OCR 1 no trecho), ocr2 (o que o OCR 2 tem entre as mesmas palavras de apoio, nas palavras), sinal '
    '(nas outras categorias: o sinal no texto, no OCR 1 e no OCR 2), proposta_1883 (nas passadas a e b, a leitura '
    'proposta por revisao_1883.py), pagina_1883_pdf, folha (folha de conferência) e marcar (caixas das palavras na página).',
]


def resumo(todos, por_sermao):
    por_cat = OrderedDict()
    for cat in ORDEM:
        xs = [it for it in todos if it['categoria'] == cat]
        if not xs:
            continue
        c = Counter(it['triagem'] for it in xs)
        por_cat[cat] = OrderedDict([('achadas_pelo_ocr1', len(xs)), ('confirmadas', c['confirmada']),
                                    ('indeterminadas', c['indeterminada']), ('ruido', c['ruido']),
                                    ('a_conferir', c['confirmada'] + c['indeterminada'])])
        if cat == 'rodape_no_corpo':
            por_cat[cat] = OrderedDict([('achadas_pelo_ocr1', len(xs)), ('a_conferir', 0)])
    por_sub = OrderedDict()
    for cat in ORDEM:
        subs = sorted({it['subcategoria'] for it in todos if it['categoria'] == cat})
        if subs:
            por_sub[cat] = OrderedDict((sb, OrderedDict(sorted(Counter(it['triagem'] for it in todos if it['categoria'] == cat and it['subcategoria'] == sb).items())))
                                       for sb in subs)
    por_s = OrderedDict()
    for cod in por_sermao:
        por_s[cod] = OrderedDict((cat, sum(1 for it in todos if it['codigo'] == cod and it['categoria'] == cat and it['triagem'] in ('confirmada', 'indeterminada')))
                                 for cat in ORDEM if cat != 'rodape_no_corpo')
    return OrderedDict([('a_conferir_total', sum(v['a_conferir'] for v in por_cat.values())),
                        ('confirmadas_total', sum(v.get('confirmadas', 0) for v in por_cat.values())),
                        ('por_categoria', por_cat), ('por_subcategoria', por_sub), ('a_conferir_por_sermao', por_s)])


def verificar_v11(tomo):
    """os parênteses repostos (e os que já estavam) na passada V11 continuam no texto"""
    reg = json.load(open(os.path.join(V, 'revisao-1883', 'parenteses-tomo%d.json' % tomo), encoding='utf-8'))
    itens = [i for i in reg['itens'] if i['acao'] in ('A', 'P')]
    textos = {}
    presentes = sum(1 for i in itens if i['depois'] and i['depois'] in textos.setdefault(
        i['sermao'], open(os.path.join(V, 'frances', i['sermao'] + '.txt'), encoding='utf-8').read()))
    return OrderedDict([('repostos', sum(1 for i in itens if i['acao'] == 'A')), ('ja_presentes', sum(1 for i in itens if i['acao'] == 'P')),
                        ('no_texto', presentes)])


def gravar(tomo, saida, todos, doc, fora, por_sermao, arquivo=None):
    """folhas de conferência por categoria (folha-<categoria>-NNN.png) e o arquivo do levantamento"""
    todos.sort(key=lambda it: (ORDEM.index(it['categoria']), it['codigo'], it['id']))
    folha_de = {}
    for cat in ORDEM:
        grupo = [it for it in todos if it['categoria'] == cat]
        if not grupo:
            continue
        folhas(saida, doc, grupo, prefixo='folha-' + cat)
        for f in json.load(open(os.path.join(saida, 'folha-%ss.json' % cat))):
            for iid in f['itens']:
                folha_de[iid] = 'folha-%s-%03d.png' % (cat, f['folha'])
    arred = lambda cx: [[p, [round(v, 1) for v in b]] for p, b in cx]  # noqa: E731
    v11 = verificar_v11(tomo)
    itens = []
    for it in todos:
        x = OrderedDict([('id', it['id']), ('sermao', it['codigo']), ('categoria', it['categoria']), ('subcategoria', it['subcategoria']),
                         ('triagem', it['triagem'])])
        if it.get('passada'):
            x['passada'] = it['passada']
        if it.get('junto_a_parentese_V11'):
            x['junto_a_parentese_V11'] = True
        x.update([('bloco', it['bloco']), ('texto_de_trabalho', it['antes']), ('contexto', it['ctx_trabalho']), ('ocr1', it['ocr'])])
        if it.get('passada'):
            x.update([('ocr2', it['ocr2']), ('proposta_1883', it['proposta'])])
        else:
            x['sinal'] = OrderedDict([('texto', it['texto_de_trabalho']), ('ocr1', it['ocr1']), ('ocr2', it['ocr2'])])
        x.update([('pagina_1883_pdf', it['pagina_1883_pdf']), ('folha', folha_de.get(it['id'])), ('marcar', arred(it['marcar']))])
        itens.append(x)
    cab = OrderedDict([('_leia', LEIA), ('tomo', tomo), ('resumo', resumo(todos, por_sermao)),
                       ('fora_da_contagem', OrderedDict(sorted(fora.items()))), ('parenteses_V11', v11), ('sermoes', por_sermao)])
    txt = json.dumps(cab, ensure_ascii=False, indent=1)[:-2]
    txt += ',\n "itens": [\n' + ',\n'.join('  ' + json.dumps(x, ensure_ascii=False) for x in itens) + '\n ]\n}\n'
    json.loads(txt)
    open(arquivo or os.path.join(saida, 'levantamento.json'), 'w', encoding='utf-8').write(txt)


if __name__ == '__main__':
    if sys.argv[1] == 'levantar':
        tomo, pasta, saida = int(sys.argv[2]), sys.argv[3], sys.argv[4]
        gravar(tomo, saida, *levantar(tomo, pasta, saida), arquivo=sys.argv[5] if len(sys.argv) > 5 else None)
