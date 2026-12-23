"""Catena Aurea, Marcos: divisão do texto votado (colacao_marcos.py) em epístola dedicatória, prefácio, capítulos,
seções e trechos, e escrita dos arquivos latim/mcNN.txt (Etapa 1, tarefas 1-02 e 1-03).

Como a divisão se acha no texto de Parma:
- capítulo: a linha de título «CAPUT ...», de uma coluna à outra;
- seções do bloco do Evangelho: os parágrafos (linha com recuo) que começam por número, logo depois do título;
- seções do comentário: o número seguido de nome de autor; a primeira sempre abre parágrafo, as outras podem vir
  no meio da linha. Os números do OCR não são de confiança (o 3 de Parma sai 5 ou 9), por isso vale a ordem: das
  posições candidatas escolhem-se, em ordem, tantas quantas seções o capítulo tem em secoes.json;
- trecho: o nome do autor depois de fim de frase, com a indicação da obra que os editores acrescentaram (entre
  parênteses, ou «in Prologo», «super Marcum», «de cons. Evang.» etc.);
- ligação: no começo de parágrafo, o que vem antes do nome do autor («Sequitur: ...»), que é do compilador.

Formato de latim/mcNN.txt (uma marca por linha, texto nas linhas seguintes; parágrafos separados por linha vazia):
  @capitulo N | Parma p. X–Y
  @secao K | Vulgata Mc c,a-b | atual Mc c,a-b | Parma p. X–Y
  @evangelho
  @trecho Autor | indicação
  @ligacao
No capítulo 0: @parte Epistola dedicatoria, @parte Praefatio, @epigrafe.
"""
import collections
import difflib
import json
import os
import re

import colacao_marcos as C
import leitura as L

SECOES = os.path.join(L.M, 'secoes.json')
DESLOCAMENTO = 16
VALOR = str.maketrans({'I': '1', 'i': '1', 'l': '1', 'L': '1', 't': '1', 'T': '1', 'S': '5', 's': '5', 'O': '0',
                       'o': '0', 'Z': '2', 'À': '4', 'A': '4', '&': '4'})
CONFUSOES = {3: {5, 9, 8}, 5: {3, 9, 6}, 9: {3, 5}, 6: {5, 8}, 8: {3, 6}, 13: {15, 18, 12}, 15: {13, 16}, 1: {4},
             4: {1}, 11: {1}, 10: {1}}
FIM_DE_FRASE = re.compile(r'[\.\?\!\:\)»;]$')
SEGUNDO_NOME = {'Nyssenus', 'Antiochenus', 'Chrysologus', 'Damascenus', 'Magnus', 'Papa', 'Presbyter',
                'Episcopus', 'Alexandrinus', 'Hierosolymitanus'}
INDICACAO_INICIO = {'in', 'super', 'de', 'ubi', 'ad', 'contra', 'lib', 'hom', 'homil', 'serm', 'epist', 'tract',
                    'cap', 'quaest', 'quaestionum', 'Marc', 'Mare', 'Matth', 'Luc', 'Joan', 'Commen', 'Comment',
                    'Comm', 'prope', 'non', 'paulo', 'circa', 'versus', 'post', 'ante', 'inter', 'sup', 'Moral'}
ABREV = re.compile(r'^(cons|Evang|lib|cap|hom|homil|Matth|Marc|Mare|Mar|Luc|Joan|Comm|Commen|Comment|princ|prine|'
                   r'med|sup|serm|epist|tract|quaest|ord|al|vel|init|circ|ant|post|Psal|Isa|Gen|Exod|Rom|Cor|'
                   r'Gal|Ephes|Hebr|Jac|Petr|Apoc|Ps|Prov|Eccl|Sap|Eccli|Jer|Ezech|Dan|Os|Mich|Zach|Mal|Tim|Tit|'
                   r'Thess|Phil|Col|Reg|Paral|Esd|Num|Deut|Jos|Jud|Ruth|Tob|Judith|Esth|Job|Cant|Bar|Joel|Amos|'
                   r'Abd|Jon|Nah|Hab|Soph|Agg|Mach|Act|Joann|Moral|Dial|ep|n|c|v|tom|Opp|Bibl|Biblioth|PP|S)\.$')


def numero(t):
    m = re.match(r'^([0-9IilLtSsOoTZÀA&]{1,2})[\.,;:]?$', t.get('bruto', t['txt']).strip()) or \
        re.match(r'^([0-9IilLtSsOoTZÀA&]{1,2})[\.,;:]?$', t['txt'].strip())
    if not m:
        return None
    v = m.group(1).translate(VALOR)
    return int(v) if v.isdigit() else None


def eh_autor(t, frouxo=False):
    """o nome do autor, se a palavra é um: exata, ou trocada pelo nome na votação (regra 'autor'); com frouxo, também
    o nome deformado pelo versalete numa palavra que a votação não resolveu"""
    n = L.normalizar(t['nucleo'])
    if n in C.AUTOR_N:
        return C.AUTOR_N[n]
    if frouxo and t.get('regra') in ('duvida', 'so_a_base'):
        return C.autor_versalete(t['nucleo'])
    return None


def paginas(ts):
    ps = sorted({t['img'] - DESLOCAMENTO for t in ts})
    if not ps:
        return ''
    return f'p. {ps[0]}' if ps[0] == ps[-1] else f'p. {ps[0]}–{ps[-1]}'


# ---------- títulos ----------

ORDINAIS = ['PRIMUM', 'SECUNDUM', 'TERTIUM', 'QUARTUM', 'QUINTUM', 'SEXTUM', 'SEPTIMUM', 'OCTAVUM', 'NONUM',
            'DECIMUM', 'UNDECIMUM', 'DUODECIMUM', 'DECIMUMTERTIUM', 'DECIMUMQUARTUM', 'DECIMUMQUINTUM',
            'DECIMUMSEXTUM']


def linhas_de_titulo(texto):
    """[(índice da primeira palavra, índice depois da última, texto bruto)] das linhas de título"""
    out, i = [], 0
    while i < len(texto):
        if texto[i].get('titulo'):
            j = i
            while j < len(texto) and texto[j].get('titulo') and texto[j]['linha'] == texto[i]['linha']:
                j += 1
            out.append((i, j, ' '.join(t['bruto'] for t in texto[i:j])))
            i = j
        else:
            i += 1
    return out


def titulos_de_capitulo(texto):
    caps = []
    for i, j, s in linhas_de_titulo(texto):
        u = re.sub(r'[^A-Z]', '', s.upper())
        if 'EVANGEL' in u or 'MARC' in u:
            continue
        if 'CAPUT' in u or any(difflib.SequenceMatcher(None, o, u.replace('CAPUT', '')).ratio() > 0.8
                               for o in ORDINAIS):
            caps.append((i, j, s))
    return caps


# ---------- seções ----------

def escolher(cands, n, valores):
    """escolhe n das posições candidatas, em ordem, para as seções 1..n, preferindo as que têm o número certo (ou
    um número que o OCR costuma trocar por ele) e as que abrem parágrafo"""
    m = len(cands)
    NEG = -10 ** 9

    def nota(k, c):
        v = valores[c]
        s = 0
        if v == k:
            s += 4
        elif v in CONFUSOES.get(k, ()) or (v is not None and k >= 10 and v % 10 == k % 10):
            s += 2
        elif v is not None:
            s -= 2
        if cands[c][1]:
            s += 1
        return s
    melhor = [[NEG] * (m + 1) for _ in range(n + 1)]
    de = [[None] * (m + 1) for _ in range(n + 1)]
    for c in range(m + 1):
        melhor[0][c] = 0
    for k in range(1, n + 1):
        for c in range(1, m + 1):
            # a seção k na candidata c-1, ou c-1 pulada
            pula = melhor[k][c - 1]
            usa = melhor[k - 1][c - 1] + nota(k, c - 1) if melhor[k - 1][c - 1] > NEG else NEG
            if usa >= pula:
                melhor[k][c], de[k][c] = usa, ('usa', c - 1)
            else:
                melhor[k][c], de[k][c] = pula, ('pula', None)
    if melhor[n][m] <= NEG // 2:
        return None
    escolha, k, c = [], n, m
    while k > 0:
        tipo, x = de[k][c]
        if tipo == 'usa':
            escolha.append(x)
            k -= 1
        c -= 1
    return list(reversed(escolha))


def dividir_capitulo(ts, n):
    """o bloco do Evangelho e o comentário, cada um dividido nas n seções: {'evangelho': [[...]...],
    'comentario': [[...]...], 'avisos': [...]}"""
    avisos = []
    # começo do comentário: «1.» que abre parágrafo, em letra de corpo, seguido de autor
    ini_com = None
    for i in range(len(ts) - 1):
        t = ts[i]
        if t.get('recuo', 0) > 35 and numero(t) in (1, 4, 11) and eh_autor(ts[i + 1], frouxo=True) and \
                (t.get('altura') or 0) >= 35:
            ini_com = i
            break
    if ini_com is None:
        return None, ['começo do comentário não encontrado']
    bloco, com = ts[:ini_com], ts[ini_com:]
    # seções do Evangelho: parágrafos que começam por número
    ev = [i for i, t in enumerate(bloco) if t.get('recuo', 0) > 35 and numero(t) is not None]
    if len(ev) != n:
        avisos.append(f'bloco do Evangelho: {len(ev)} parágrafos numerados, {n} seções esperadas')
        vals = [numero(bloco[i]) for i in ev]
        esc = escolher([(i, True) for i in ev], n, vals) if len(ev) > n else None
        if esc is None:
            return None, avisos
        ev = [ev[e] for e in esc]
    evangelho = [bloco[ev[k] + 1:(ev[k + 1] if k + 1 < n else len(bloco))] for k in range(n)]
    nums_ev = [bloco[i]['txt'] for i in ev]
    # seções do comentário
    cands, vals = [], []
    for i in range(len(com) - 1):
        t = com[i]
        if numero(t) is None or not eh_autor(com[i + 1], frouxo=True):
            continue
        ant = com[i - 1]['txt'] if i > 0 else '.'
        if i == 0 or FIM_DE_FRASE.search(ant) or t.get('recuo', 0) > 35:
            cands.append((i, t.get('recuo', 0) > 35))
            vals.append(numero(t))
    esc = escolher(cands, n, vals)
    if esc is None:
        return None, avisos + [f'comentário: {len(cands)} candidatas a começo de seção, {n} esperadas']
    pos = [cands[e][0] for e in esc]
    if pos[0] != 0:
        avisos.append('a primeira seção do comentário não está no começo')
    comentario = [com[pos[k] + 1:(pos[k + 1] if k + 1 < n else len(com))] for k in range(n)]
    nums_com = [com[p]['txt'] for p in pos]
    for k in range(n):
        for nome, nums in (('Evangelho', nums_ev), ('comentário', nums_com)):
            v = numero({'txt': nums[k]})
            if v != k + 1:
                avisos.append(f'seção {k + 1}: no {nome} o OCR lê «{nums[k]}»')
    return {'evangelho': evangelho, 'comentario': comentario, 'pos_comentario': [ini_com + p for p in pos]}, avisos


# ---------- trechos ----------

def indicacao(ts, i):
    """a indicação da obra depois do nome do autor em ts[i]; devolve (texto, índice do começo do trecho)"""
    j = i + 1
    nome = ts[i]['nucleo']
    if j < len(ts) and ts[j]['nucleo'] in SEGUNDO_NOME:
        j += 1
    if FIM_DE_FRASE.search(ts[j - 1]['txt']) and not (j < len(ts) and ts[j]['txt'].startswith('(')):
        return '', j
    partes = []
    k = j
    if k < len(ts) and not ts[k]['txt'].startswith('(') and ts[k]['nucleo'].rstrip('.') not in INDICACAO_INICIO \
            and not ABREV.match(ts[k]['txt']):
        return '', j
    # palavras soltas («in Prologo», «de cons. Evang.»), depois os parênteses
    while k < len(ts) and len(partes) < 12 and not ts[k]['txt'].startswith('('):
        partes.append(ts[k]['txt'])
        if ts[k]['txt'].endswith('.') and not ABREV.match(ts[k]['txt']):
            k += 1
            if not (k < len(ts) and ts[k]['txt'].startswith('(')):
                return ' '.join(partes), k
            break
        k += 1
    if k < len(ts) and ts[k]['txt'].startswith('('):
        prof = 0
        while k < len(ts) and len(partes) < 30:
            partes.append(ts[k]['txt'])
            prof += ts[k]['txt'].count('(') - ts[k]['txt'].count(')')
            k += 1
            if prof <= 0:
                break
        if k < len(ts) and ts[k]['txt'] in ('.', ':', ','):
            partes.append(ts[k]['txt'])
            k += 1
        return ' '.join(partes), k
    return ' '.join(partes), k


def trechos(ts, comeca_com_autor=True):
    """divide uma seção do comentário (ou o prefácio) em [('trecho', autor, indicação, palavras),
    ('ligacao', None, '', palavras)]; as palavras levam a marca de parágrafo"""
    out = []
    atual = None
    i = 0
    while i < len(ts):
        t = ts[i]
        a = eh_autor(t)
        ant = ts[i - 1]['txt'] if i > 0 else '.'
        abre = t.get('recuo', 0) > 35
        if a and (i == 0 or FIM_DE_FRASE.search(ant) or abre) and (t['nucleo'][:1].isupper()):
            ind, j = indicacao(ts, i)
            nome = a if not (i + 1 < len(ts) and ts[i + 1]['nucleo'] in SEGUNDO_NOME) else a + ' ' + ts[i + 1]['nucleo']
            atual = ['trecho', nome, limpar_indicacao(ind), []]
            out.append(atual)
            if abre and j < len(ts):
                ts[j] = dict(ts[j], recuo=0)
            i = j
            continue
        if abre and atual is not None:
            # parágrafo novo: se um autor vem logo, o que está antes é ligação do compilador
            k = i
            while k < len(ts) and k < i + 40 and not (eh_autor(ts[k]) and k > i and FIM_DE_FRASE.search(ts[k - 1]['txt'])
                                                     and ts[k]['nucleo'][:1].isupper()):
                if k > i and ts[k].get('recuo', 0) > 35:
                    break
                k += 1
            if k < len(ts) and k < i + 40 and eh_autor(ts[k]) and k > i:
                out.append(['ligacao', None, '', ts[i:k]])
                i = k
                continue
        if atual is None:
            atual = ['ligacao', None, '', []]
            out.append(atual)
        atual[3].append(t)
        i += 1
    return out


def limpar_indicacao(s):
    s = re.sub(r'\(\s+', '(', s)
    s = re.sub(r'\s+\)', ')', s)
    s = re.sub(r'\s+([\.,;:])', r'\1', s)
    return s.strip()


# ---------- escrita ----------

def frase(ts):
    """as palavras em texto corrido: a pontuação solta cola na palavra anterior; o recuo abre parágrafo"""
    partes = []
    for t in ts:
        x = t['txt']
        if not x:
            continue
        if t.get('recuo', 0) > 35 and partes:
            partes.append('\n\n')
        if partes and re.fullmatch(r'[\.,;:\?\!\)»]+', x):
            partes[-1] = partes[-1] + x
        else:
            partes.append(x)
    s = ' '.join(partes).replace(' \n\n ', '\n\n')
    s = re.sub(r'\( ', '(', s)
    s = re.sub(r'« ', '«', s)
    return s.strip()


def ler_secoes():
    with open(SECOES, encoding='utf-8') as f:
        return {c['capitulo']: c for c in json.load(f)['capitulos']}


def escrever_capitulo(c, ts, partes, tab):
    linhas = [f'@capitulo {c} | Parma {paginas(ts)}', '']
    for k, sec in enumerate(tab['secoes']):
        ev, com = partes['evangelho'][k], partes['comentario'][k]
        atual = sec['referencia_atual'].replace('-', '–') if '-' in sec['referencia_atual'] else sec['referencia_atual']
        linhas.append(f"@secao {k + 1} | Vulgata {sec['vulgata']} | atual {sec['referencia_atual']} | "
                      f"Parma {paginas(ev + com)}")
        linhas += ['@evangelho', frase(ev), '']
        for tipo, autor, ind, ws in trechos(list(com)):
            if tipo == 'trecho':
                linhas.append(f'@trecho {autor}' + (f' | {ind}' if ind else ''))
            else:
                linhas.append('@ligacao')
            linhas += [frase(ws), '']
    return '\n'.join(linhas).rstrip('\n') + '\n'
