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

Em João (livros.py), os arquivos são latim/joNN.txt, com «Jo» nas referências; o capítulo 0 é o prefácio.
"""
import collections
import difflib
import json
import os
import re

import colacao_marcos as C
import leitura as L
from livros import LIVRO, NOME

SECOES = os.path.join(L.M, 'secoes.json')
DESLOCAMENTO = LIVRO['deslocamento']
SIGLA = LIVRO['sigla']
VALOR = str.maketrans({'I': '1', 'i': '1', 'l': '1', 'L': '1', 't': '1', 'T': '1', 'S': '5', 's': '5', 'O': '0',
                       'o': '0', 'Z': '2', 'À': '4', 'A': '4', '&': '4'})
CONFUSOES = {3: {5, 9, 8}, 5: {3, 9, 6}, 9: {3, 5}, 6: {5, 8}, 8: {3, 6}, 13: {15, 18, 12}, 15: {13, 16}, 1: {4}, 12: {19, 15, 13},
             4: {1}, 11: {1}, 10: {1}}
FIM_DE_FRASE = re.compile(r'[\.\?\!\:\)»;]$')
SEGUNDO_NOME = {'Nyssenus', 'Nissenus', 'Antiochenus', 'Chrysologus', 'Damascenus', 'Magnus', 'Papa', 'Presbyter',
                'Episcopus', 'Alexandrinus', 'Hierosolymitanus'}
INDICACAO_INICIO = {'in', 'super', 'de', 'ubi', 'ad', 'contra', 'lib', 'hom', 'homil', 'serm', 'epist', 'tract',
                    'cap', 'quaest', 'quaestionum', 'Marc', 'Mare', 'Matth', 'Luc', 'Joan', 'Commen', 'Comment',
                    'Comm', 'prope', 'non', 'paulo', 'circa', 'versus', 'post', 'ante', 'inter', 'sup', 'Moral'}
ABREV = re.compile(r'^(cons|consen|conc|Evang|lib|cap|hom|homil|Matth|Marc|Mare|Mar|Luc|Joan|Comm|Commen|Comment|princ|prine|'
                   r'med|sup|serm|epist|tract|quaest|ord|al|vel|init|circ|ant|post|Psal|Isa|Gen|Exod|Rom|Cor|'
                   r'Gal|Ephes|Hebr|Jac|Petr|Apoc|Ps|Prov|Eccl|Sap|Eccli|Jer|Ezech|Dan|Os|Mich|Zach|Mal|Tim|Tit|'
                   r'Thess|Phil|Col|Reg|Paral|Esd|Num|Deut|Jos|Jud|Ruth|Tob|Judith|Esth|Job|Cant|Bar|Joel|Amos|'
                   r'Abd|Jon|Nah|Hab|Soph|Agg|Mach|Act|Joann|Moral|Dial|ep|n|c|v|tom|Opp|Bibl|Biblioth|PP|S|'
                   r'civit|civ|Civit|Civ|Trin|vet|veter|testam|Quaest|nov|exempl|exemp|Hist|hist|Eccle|ordin|cir|Mor|imperf|'
                   r'prin|ibid|ult|par|Com|conc)\.$')


def numero(t):
    """o número de parágrafo ou de seção que a palavra é, lido com as trocas do OCR (l por 1, S por 5, À por 4…);
    só de letras, precisa do ponto ou da vírgula depois (para não ler «si» ou «A» como número)"""
    for txt in (t.get('bruto', t['txt']).strip(), t['txt'].strip()):
        m = re.match(r'^([0-9IilLtSsOoTZÀA&]{1,2})([\.,;:]?)$', txt)
        if not m or (not re.search(r'\d', m.group(1)) and m.group(2) not in ('.', ',')):
            continue
        v = m.group(1).translate(VALOR)
        if v.isdigit():
            return int(v)
    return None


LEX = set()          # o léxico da colação; quem chama o preenche
PROVAVEIS = []       # nomes de autor deduzidos só pelo lugar, para a conferência
SUSPEITAS = []       # palavras das indicações de obra com sinal de erro de leitura, para a conferência
# as abreviaturas das indicações, que nunca levam vírgula logo depois («Comment, in Marc.» é «Comment. in Marc.»)
ABREV_SEM_VIRGULA = {'comment', 'comm', 'commen', 'com', 'vet', 'veter', 'marc', 'mar', 'matth', 'luc', 'joan',
                     'cap', 'lib', 'hom', 'homil', 'quaest', 'evang', 'ord', 'ordin', 'princ', 'prin', 'med', 'circ',
                     'cir', 'testam', 'trin', 'civ', 'civit', 'tract', 'serm', 'epist', 'mor', 'par', 'ibid', 'ult',
                     'cons', 'conc', 'imperf', 'prope', 'init'}


def suspeitas_da_indicacao(ind_ts, texto_ind):
    """as palavras da indicação que pedem a imagem: sinal estranho, palavra de nenhum léxico, «Mare» por «Marc.»,
    abreviatura com vírgula, dois-pontos, parênteses desiguais"""
    achadas = []
    for t in ind_ts:
        if t.get('regra') == 'decisao' or not t.get('chave'):
            continue
        txt, n = t['txt'], L.normalizar(t['nucleo'])
        motivo = None
        if re.search(r"[^A-Za-zÀ-ÿ0-9 .,;:?()'«»\-]", txt):  # o «?» vem das palavras do Evangelho citadas
            motivo = 'sinal estranho'
        elif n == 'mare':
            motivo = '«Mare» por «Marc.»'
        elif re.fullmatch(r'[A-Za-z]+,', txt) and n in ABREV_SEM_VIRGULA - {'par', 'prope'}:
            motivo = 'abreviatura com vírgula'
        elif ':' in txt:
            motivo = 'dois-pontos'
        elif n and not n.isdigit() and n not in LEX and n not in ABREV_SEM_VIRGULA and len(n) > 1 and \
                not ABREV.match(txt) and t.get('regra') not in ('unanime', 'maioria'):
            motivo = 'palavra de nenhum léxico'
        if motivo:
            achadas.append((t, motivo))
    if texto_ind.count('(') != texto_ind.count(')') and ind_ts and not any(t.get('regra') == 'decisao' for t in ind_ts):
        alvo = next((t for t in ind_ts if t.get('chave') and t.get('regra') != 'decisao'), None)
        if alvo is not None and all(a[0] is not alvo for a in achadas):
            achadas.append((alvo, 'parênteses desiguais'))
    for t, motivo in achadas:
        SUSPEITAS.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'proposta': t['txt'],
                          'indicacao': texto_ind, 'motivo': 'indicação: ' + motivo})


def eh_autor(t, frouxo=False, seguinte=None):
    """o nome do autor, se a palavra é um: exata, ou trocada pelo nome na votação (regra 'autor'); com frouxo, também
    o nome deformado pelo versalete numa palavra que não é latim conhecido; e, se a palavra seguinte abre parênteses
    (o lugar típico do nome, antes da indicação da obra), o nome mais próximo, que fica anotado para conferência"""
    n = L.normalizar(t['nucleo'])
    if n in C.AUTOR_N:
        return C.AUTOR_N[n]
    if not frouxo or not t['nucleo'] or n in LEX or not (t['nucleo'][0].isupper() or t['nucleo'][0] in 'l1['):
        return None
    a = C.autor_versalete(t['nucleo'])
    if a:
        return a
    if seguinte is not None and (seguinte['txt'].startswith('(') or t['txt'].endswith('.')) and len(n) >= 3 \
            and not ABREV.match(t['txt']):
        a, d = C.autor_mais_proximo(t['nucleo'])
        if d <= 0.45 * len(a):
            PROVAVEIS.append({'chave': t.get('chave'), 'lido': t['txt'], 'autor': a})
            return a
    return None


def sem_vazias(ts):
    """tira as palavras vazias (sinais soltos que a votação descartou, como «|» e «—»); o recuo de parágrafo de uma
    delas passa à palavra seguinte"""
    out, recuo = [], 0
    for t in ts:
        if not t['txt'].strip():
            recuo = max(recuo, t.get('recuo', 0))
            continue
        if recuo > 35 and t.get('recuo', 0) <= 35 and not out or (recuo > 35 and out and out[-1]['linha'] != t['linha']
                                                                   and t.get('recuo', 0) <= 35):
            t = dict(t, recuo=recuo)
        out.append(t)
        recuo = 0
    return out


def paginas(ts):
    ps = sorted({t['img'] - DESLOCAMENTO for t in ts})
    if not ps:
        return ''
    return f'p. {ps[0]}' if ps[0] == ps[-1] else f'p. {ps[0]}–{ps[-1]}'


# ---------- títulos ----------

ORDINAIS = ['PRIMUM', 'SECUNDUM', 'TERTIUM', 'QUARTUM', 'QUINTUM', 'SEXTUM', 'SEPTIMUM', 'OCTAVUM', 'NONUM',
            'DECIMUM', 'UNDECIMUM', 'DUODECIMUM', 'DECIMUMTERTIUM', 'DECIMUMQUARTUM', 'DECIMUMQUINTUM',
            'DECIMUMSEXTUM', 'DECIMUMSEPTIMUM', 'DECIMUMOCTAVUM', 'DECIMUMNONUM', 'VIGESIMUM',
            'VIGESIMUMPRIMUM'][:LIVRO['capitulos']]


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


# a outra ordem dos ordinais compostos, que Parma também usa em João («CAPUT TERTIUMDECIMUM», ao lado de
# «CAPUT DECIMUMQUARTUM»): só para reconhecer o título
ORDINAIS_INVERTIDOS = ['TERTIUMDECIMUM', 'QUARTUMDECIMUM', 'QUINTUMDECIMUM', 'SEXTUMDECIMUM', 'SEPTIMUMDECIMUM',
                       'OCTAVUMDECIMUM', 'NONUMDECIMUM']


def titulos_de_capitulo(texto):
    caps = []
    ordinais = ORDINAIS + (ORDINAIS_INVERTIDOS if NOME == 'joao' else [])
    for i, j, s in linhas_de_titulo(texto):
        u = re.sub(r'[^A-Z]', '', s.upper())
        if any(x in u for x in LIVRO['titulo_do_livro']):
            continue
        # em João, o «C» de «CAPUT» que o OCR perde («APUT TEATIUMDECIMUM», a imagem 406)
        if 'CAPUT' in u or (NOME == 'joao' and 'APUT' in u) or \
                any(difflib.SequenceMatcher(None, o, u.replace('CAPUT', '')).ratio() > 0.8 for o in ordinais):
            caps.append((i, j, s))
    if NOME == 'joao' and len(caps) < LIVRO['capitulos']:
        # João: o título que o OCR novo não leu como linha de título (as imagens 377, «CAPUT NONUM», e 470, «CAPUT
        # VIG IMUMPRIMUM») e que a votação trouxe no meio do texto: «CAPUT» em maiúsculas seguido de um ordinal
        for k, t in enumerate(texto):
            if t.get('nucleo') != 'CAPUT' or any(i <= k < j for i, j, _ in caps):
                continue
            j = k + 1
            while j < len(texto) and j - k <= 3 and re.fullmatch(r'[A-Z]{2,}', texto[j].get('nucleo') or ''):
                j += 1
            u = ''.join(x['nucleo'] for x in texto[k + 1:j])
            if u and any(difflib.SequenceMatcher(None, o, u).ratio() > 0.8 for o in ordinais):
                caps.append((k, j, ' '.join(x['bruto'] for x in texto[k:j])))
        caps.sort()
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


VULGATA = {}


def versiculo(c, v):
    if not VULGATA:
        for l in L.vulgata()[1].split('\n'):
                m = re.match(r'(\d+):(\d+)\s+(.*)', l.strip())
                if m:
                    VULGATA[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return VULGATA.get((c, v), '')


def palavras_n(ts, i, k):
    """as k primeiras palavras normalizadas a partir de i, sem números e pontuação"""
    out = []
    while i < len(ts) and len(out) < k:
        if ts[i]['nucleo'] and numero(ts[i]) is None:
            out.append(L.normalizar(ts[i]['nucleo']))
        i += 1
    return out


def casa_incipit(bloco, i, c, v, k=3):
    """o texto a partir de i começa pelo versículo c,v? Pelo menos k − 1 das k primeiras palavras do versículo entre
    as k + 1 primeiras do texto, na ordem (a Catena às vezes tira o «Et» inicial ou põe um «autem»)"""
    alvo = [L.normalizar(w) for w in re.findall(r'[A-Za-zæœ]+', versiculo(c, v))][:k]
    tem = palavras_n(bloco, i, k + 1)
    if len(alvo) < k:
        return False
    achou, j = 0, 0
    for a in alvo:
        for x in range(j, len(tem)):
            if difflib.SequenceMatcher(None, a, tem[x]).ratio() >= 0.75:
                achou, j = achou + 1, x + 1
                break
    return achou >= k - 1


def procurar_incipit(bloco, c, v, desde):
    for i in range(desde + 1, len(bloco)):
        if bloco[i]['nucleo'] and casa_incipit(bloco, i, c, v, 4):
            return i
    return None


def dividir_capitulo(ts, n, secoes=None):
    """o bloco do Evangelho e o comentário, cada um dividido nas n seções: {'evangelho': [[...]...],
    'comentario': [[...]...], 'avisos': [...]}"""
    avisos = []
    # começo do comentário: «1.» que abre parágrafo, em letra de corpo, seguido de autor
    ini_com = None
    for i in range(len(ts) - 1):
        t = ts[i]
        if t.get('recuo', 0) > 35 and numero(t) in (1, 4, 11) and eh_autor(ts[i + 1], True, ts[i + 2]) and \
                (t.get('altura') or 0) >= 35:
            ini_com = i
            break
    if ini_com is None:
        return None, ['começo do comentário não encontrado']
    bloco, com = ts[:ini_com], ts[ini_com:]
    # seções do Evangelho: no bloco, cada parágrafo é uma seção (o número pode faltar ou vir colado à palavra);
    # se um começo de parágrafo se perdeu, acha-se o começo do versículo inicial da seção (Vulgata)
    # (em João, sem a «palavra» alta demais para ser texto, que é ornamento ou capitular lida pelo OCR: «LneG», 169
    # pixels de altura, no capítulo 1)
    ev = [i for i, t in enumerate(bloco) if t.get('recuo', 0) > 35 and not (NOME == 'joao' and (t.get('altura') or 0) > 80)]
    if len(ev) != n and secoes is not None:
        achados = []
        for k, sec in enumerate(secoes):
            c, a = map(int, re.match(SIGLA + r' (\d+),(\d+)', sec['vulgata']).groups())
            perto = [i for i in ev if casa_incipit(bloco, i, c, a)]
            if perto:
                achados.append(perto[0])
            elif not partido(sec):
                x = procurar_incipit(bloco, c, a, achados[-1] if achados else 0)
                if x is not None:
                    achados.append(x)
                    avisos.append(f'seção {k + 1}: começo achado pelo texto da Vulgata ({SIGLA} {c},{a}), sem recuo')
        if len(achados) == n and achados == sorted(set(achados)):
            ev = achados
    if len(ev) != n:
        return None, avisos + [f'bloco do Evangelho: {len(ev)} parágrafos, {n} seções esperadas']
    nums_ev = [bloco[i]['bruto'] for i in ev]
    evangelho = []
    for k in range(n):
        parte = bloco[ev[k]:(ev[k + 1] if k + 1 < n else len(bloco))]
        if parte and numero(parte[0]) is not None:
            parte = parte[1:]
        elif parte and re.match(r'^\d{1,2}\.-?', parte[0]['bruto']):
            pass  # «9.-Et»: o número colado já saiu na votação
        evangelho.append(parte)
    # seções do comentário
    cands, vals, fica_antes = [], [], set()
    for i in range(len(com) - 2):
        t = com[i]
        if numero(t) is None:
            # parágrafo que abre com nome de autor e recuo grande: o número se perdeu no OCR
            if t.get('recuo', 0) > 35 and eh_autor(t, True, com[i + 1]):
                cands.append((i - 1, True, None))
                vals.append(None)
                # em João, se a palavra de antes está noutra linha, ela não é o número perdido, é a última palavra
                # da seção anterior, e fica nela («qua morte esset moriturus.», no capítulo 12; tarefa 1-04)
                if NOME == 'joao' and i > 0 and (com[i - 1]['img'], com[i - 1]['linha']) != (t['img'], t['linha']):
                    fica_antes.add(i - 1)
            # em João, o número lido como letra («A.» pelo 4, no capítulo 1), com recuo grande e o autor depois
            elif NOME == 'joao' and t.get('recuo', 0) > 35 and re.fullmatch(r'\W?\w{1,2}[.,]', t['txt']) and \
                    eh_autor(com[i + 1], True, com[i + 2]):
                cands.append((i, True, None))
                vals.append(None)
            continue
        if NOME == 'joao' and numero(t) > n + 8 and t.get('recuo', 0) > 35 and eh_autor(com[i + 1], True, com[i + 2]):
            # em João, o número de seção lido errado demais para valer («59.» pelo 5, no capítulo 19), com recuo e o
            # autor depois: candidata sem número
            cands.append((i, True, None))
            vals.append(None)
            continue
        if numero(t) > n + 8 or not (eh_autor(com[i + 1], True, com[i + 2]) or
                                      (NOME == 'joao' and t.get('recuo', 0) > 35)):
            # (em João vale também o parágrafo com recuo que abre com número de seção, quando o nome do autor depois
            # dele saiu ilegível no OCR: «16. factus», «17. omnes», no capítulo 1; «9. majus», pelo 5, no 10)
            continue
        ant = com[i - 1]['txt'] if i > 0 else '.'
        if i == 0 or FIM_DE_FRASE.search(ant) or t.get('recuo', 0) > 35:
            cands.append((i, t.get('recuo', 0) > 35, numero(t)))
            vals.append(numero(t))
    esc = escolher(cands, n, vals)
    if esc is None:
        return None, avisos + [f'comentário: {len(cands)} candidatas a começo de seção, {n} esperadas']
    pos = [cands[e][0] for e in esc]
    if pos[0] != 0:
        avisos.append('a primeira seção do comentário não está no começo')
    comentario = [com[pos[k] + 1:(pos[k + 1] + (1 if pos[k + 1] in fica_antes else 0) if k + 1 < n else len(com))]
                  for k in range(n)]
    nums_com = [com[p]['txt'] for p in pos]
    for k in range(n):
        for nome, nums in (('Evangelho', nums_ev), ('comentário', nums_com)):
            v = numero({'txt': nums[k]})
            if v != k + 1:
                avisos.append(f'seção {k + 1}: no {nome} o OCR lê «{nums[k]}»')
    return {'evangelho': evangelho, 'comentario': comentario, 'pos_comentario': [ini_com + p for p in pos]}, avisos


# ---------- trechos ----------

FECHO_LIDO_ERRADO = re.compile(r'^[jJ\]1I35l|;]{1,2}[\.\);,]{0,2}$')
avisos_indicacao = []  # chaves de indicações cujo fim não se achou, para a conferência


def indicacao(ts, i):
    """a indicação da obra depois do nome do autor em ts[i]; devolve (texto, índice do começo do trecho)"""
    j = i + 1
    nome = ts[i]['nucleo']
    if j < len(ts) and ts[j]['nucleo'] in SEGUNDO_NOME:
        j += 1
    # o ponto depois do nome (mal lido) não fecha a frase se a palavra seguinte é minúscula («super Lucam»): o trecho
    # nunca começa por minúscula
    if FIM_DE_FRASE.search(ts[j - 1]['txt']) and not (j < len(ts) and (ts[j]['txt'].startswith('(') or
                                                                        ts[j]['nucleo'][:1].islower())):
        return '', j
    partes = []
    k = j
    # «Gregorius 7 Moral.», «Augustinus 21 de Civ. Dei»: o número do livro antes da abreviatura da obra (ou de
    # «de» e da abreviatura) também abre a indicação
    livro = k + 1 < len(ts) and numero(ts[k]) is not None and (
        ABREV.match(ts[k + 1]['txt']) or (ts[k + 1]['nucleo'] == 'de' and k + 2 < len(ts) and
                                          ABREV.match(ts[k + 2]['txt'])))
    if k < len(ts) and not ts[k]['txt'].startswith('(') and ts[k]['nucleo'].rstrip('.') not in INDICACAO_INICIO \
            and not ABREV.match(ts[k]['txt']) and not livro:
        return '', j
    # palavras soltas («in Prologo», «de cons. Evang.»), depois os parênteses
    while k < len(ts) and len(partes) < 12 and not ts[k]['txt'].startswith('('):
        partes.append(ts[k]['txt'])
        adiante = ts[k + 1:k + 9]
        # em João, as obras citadas com abreviaturas que Marcos não traz («de ver. Dom. (serm. 38)», «de Verb.
        # Domini. (serm. 40)», «de con. Evang. (lib. 4...)», «contra ser. Arian. (cap. 9)», «in praef. Moral. (cap. 5)»,
        # «lib. 83. Quaest. (quaest. 65)»): a abreviatura maiúscula com ponto logo antes do parêntese ainda é da indicação
        # (a abreviatura e o parêntese podem vir numa palavra só da decisão: «Dom. (serm.»; e «Domini», por extenso, vem
        # sem ponto: «de ver. Domini (serm. 41 in princ.)», e assim «contra serm. Arianorum (cap. 14)»,
        # «de praedest. Sanctorum (cap. 8)»)
        if NOME == 'joao' and ts[k]['txt'].endswith('.') and k + 2 < len(ts) and (
                (re.fullmatch(r'[A-Z][a-z]+\.|Domini|Arianorum|Sanctorum', ts[k + 1]['txt']) and ts[k + 2]['txt'].startswith('(')) or
                re.fullmatch(r'[A-Z][a-z]+\. \(\S+', ts[k + 1]['txt'])):
            k += 1
            continue
        # «Remigius super Matth. Idcirco»: depois da abreviatura, a palavra maiúscula que não é abreviatura, número
        # nem começo de indicação já é o trecho
        if ts[k]['txt'].endswith('.') and ABREV.match(ts[k]['txt']) and k + 1 < len(ts) and len(partes) >= 2 and \
                ts[k + 1]['nucleo'][:1].isupper() and not ts[k + 1]['txt'].startswith('(') and \
                not ABREV.match(ts[k + 1]['txt']) and ts[k + 1]['nucleo'] not in INDICACAO_INICIO and \
                numero(ts[k + 1]) is None and not ts[k + 1]['txt'].endswith('.') and \
                not (ts[k]['nucleo'].lower() in ('civ', 'civit') and ts[k + 1]['nucleo'] == 'Dei'):
            return ' '.join(partes), k + 1  # («de Civ. Dei» segue)
        if ts[k]['txt'].endswith('.') and not ABREV.match(ts[k]['txt']) and \
                not (k + 1 < len(ts) and ts[k + 1]['nucleo'][:1].islower()) and \
                not (any(')' in x['txt'] for x in adiante) and not any('(' in x['txt'] for x in adiante)):
            k += 1
            if not (k < len(ts) and ts[k]['txt'].startswith('(')):
                return ' '.join(partes), k
            break
        k += 1
    if k < len(ts) and ts[k]['txt'].startswith('('):
        prof = 0
        inicio = k
        while k < len(ts) and k - inicio < 30:
            t = ts[k]
            if k > inicio and FECHO_LIDO_ERRADO.match(t['txt']) and t.get('regra') in ('so_a_base', 'duvida') and \
                    not any(re.search(r'\d', v) for v in t.get('outras_leituras', ())):
                # o «)» que o OCR leu como «j», «J», «]», «3»...: vale como «)» e sai do texto
                partes.append(')' + ('.' if t['txt'].endswith('.') else ''))
                k += 1
                break
            partes.append(t['txt'])
            prof += t['txt'].count('(') - t['txt'].count(')')
            k += 1
            # o «)» que a base traz logo adiante vale mais que o fecho das outras leituras
            adiante = []
            for x in ts[k:k + 10]:
                if '(' in x['txt']:
                    break  # outra indicação: o fecho dela não é desta
                adiante.append(x)
            fecha_adiante = any(')' in x['txt'] or x.get('fecha') for x in adiante)
            if prof <= 0 or (t.get('fecha') and not fecha_adiante):
                break
            # depois de «sup.» vem o lema citado, com maiúscula («sup. «Et filii ejus ibant...» cap. 8...)»)
            if k < len(ts) and k - inicio >= 2 and re.search(r'[\.\?]$', t['txt']) and t['nucleo'] != 'sup' and \
                    ts[k]['nucleo'][:1].isupper() and not ABREV.match(ts[k]['txt']) and \
                    ts[k]['nucleo'] not in INDICACAO_INICIO and numero(ts[k]) is None and not fecha_adiante:
                break  # fim de frase e palavra maiúscula: começa o trecho (o «)» se perdeu)
        else:
            avisos_indicacao.append(ts[inicio].get('chave'))
        # o «)» que só a base traz depois do fim da indicação (mal lido «3.», ou solto: «). Magnum»): sai do texto
        if k < len(ts) and partes and ((FECHO_LIDO_ERRADO.match(ts[k]['txt']) and ts[k].get('regra') == 'so_a_base')
                                       or (not ts[k]['nucleo'] and re.match(r'^[\)»]', ts[k]['txt']))):
            if ')' not in partes[-1]:
                partes.append(')')
            if ts[k]['txt'].endswith('.') and not partes[-1].endswith('.'):
                partes[-1] += '.'
            k += 1
        if k < len(ts) and ts[k]['txt'] in ('.', ':', ','):
            partes.append(ts[k]['txt'])
            k += 1
        return ' '.join(partes), k
    return ' '.join(partes), k


POSPOSITIVAS = {'uero', 'autem', 'enim', 'quidem', 'igitur', 'ergo', 'quoque', 'tamen', 'itaque'}


def trechos(ts, comeca_com_autor=True):
    """divide uma seção do comentário (ou o prefácio) em [('trecho', autor, indicação, palavras),
    ('ligacao', None, '', palavras)]; as palavras levam a marca de parágrafo"""
    out = []
    atual = None
    i = 0
    while i < len(ts):
        t = ts[i]
        a = eh_autor(t)
        if a and i + 1 < len(ts) and L.normalizar(ts[i + 1]['nucleo']) in POSPOSITIVAS:
            a = None  # «Petrus vero ut...»: o nome é do texto, não do autor do trecho
        if a == 'Petrus' and not (i + 1 < len(ts) and ts[i + 1]['nucleo'] in SEGUNDO_NOME):
            # Pedro só é autor na Catena com o segundo nome («Petrus Chrysologus»); «Petrus semel negavit», no começo
            # do trecho de outro autor, é do texto
            a = None
        ant = ts[i - 1]['txt'] if i > 0 else '.'
        abre = t.get('recuo', 0) > 35
        if a and (i == 0 or FIM_DE_FRASE.search(ant) or abre) and (t['nucleo'][:1].isupper()):
            ind, j = indicacao(ts, i)
            suspeitas_da_indicacao(ts[i + 1:j], ind)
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
    """a indicação da obra em forma limpa: sem espaços junto dos parênteses e dos sinais, sem o ponto solto depois
    do «(», com o parêntese que o OCR perdeu de um dos lados"""
    s = re.sub(r'\(\s+', '(', s)
    s = re.sub(r'\s+\)', ')', s)
    s = re.sub(r'\s+([\.,;:\?])', r'\1', s)
    s = re.sub(r'«\s+', '«', s)
    s = re.sub(r'\s+»', '»', s)
    s = re.sub(r'\(\.\s*', '(', s)
    s = re.sub(r'\s{2,}', ' ', s).strip()
    s = re.sub(r'\),$', ').', s)
    # «de Quaest. Evang. (4).»: tirada a chamada de nota, o ponto dela fica junto ao da abreviatura
    s = re.sub(r'\.\.$', '.', s)
    if s.count('(') > s.count(')'):
        s = s.rstrip('.') + ')' if not s.endswith(').') else s
        if s.count('(') > s.count(')'):
            s += ')'
    elif s.count(')') > s.count('(') and s[0] != '(':
        m = re.match(r'^((?:de|in|super|contra|ad)\b[^()]*?)\s+(\S.*\))', s)
        s = '(' + s if not m else s
    return s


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
            # o sinal solto de Parma que repete o que a palavra já traz de outra testemunha («sacrificiis,» + «,»)
            # não se dobra («dicis?» + «?»)
            if x in ('.', ',', ';', ':', '?', '!') and partes[-1].endswith(x):
                continue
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


def parenteses_do_texto(ws):
    """o parêntese do texto que fica sem par (um «(idem» por «fidem», um «)» perdido): vai para a conferência"""
    abertos = []
    for t in ws:
        for ch in t['txt']:
            if ch == '(':
                abertos.append(t)
            elif ch == ')':
                if abertos:
                    abertos.pop()
                elif t.get('chave') and t.get('regra') != 'decisao':
                    SUSPEITAS.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'proposta': t['txt'],
                                      'indicacao': None, 'motivo': 'parêntese sem par no texto'})
    for t in abertos:
        if t.get('chave') and t.get('regra') != 'decisao':
            SUSPEITAS.append({'chave': t['chave'], 'img': t['img'], 'caixa': t['caixa'], 'proposta': t['txt'],
                              'indicacao': None, 'motivo': 'parêntese sem par no texto'})


def escrever_capitulo(c, ts, partes, tab):
    linhas = [f'@capitulo {c} | Parma {paginas(ts)}', '']
    for k, sec in enumerate(tab['secoes']):
        ev, com = partes['evangelho'][k], partes['comentario'][k]
        # o Evangelho de todas as seções vem junto no começo do capítulo: as páginas dele e as do comentário vão à parte
        linhas.append(f"@secao {k + 1} | Vulgata {sec['vulgata']} | atual {sec['referencia_atual']} | "
                      f"Parma {paginas(ev)} (Evangelho), {paginas(com)} (comentário)")
        linhas += ['@evangelho', frase(ev), '']
        parenteses_do_texto(ev)
        for tipo, autor, ind, ws in trechos(list(com)):
            parenteses_do_texto(ws)
            if tipo == 'trecho':
                linhas.append(f'@trecho {autor}' + (f' | {ind}' if ind else ''))
            else:
                linhas.append('@ligacao')
            linhas += [frase(ws), '']
    return '\n'.join(linhas).rstrip('\n') + '\n'


# ---------- conferência da divisão ----------

# seções cujo Evangelho, em Parma, não acaba como o último versículo da Vulgata (conferido na imagem)
FIM_DIFERENTE = {
    'marcos': {
        (1, 9): 'Parma acrescenta a Mc 1,28 «quoniam invidia diaboli mors intravit in orbem terrarum contra ipsum», '
                'com a nota dos editores de que Nicolai omite e de que não está na Bíblia (p. 337)',
    },
    'joao': {
        (5, 2): 'a Vulgata Clementina põe «Respondit itaque Jesus, et dixit eis» no fim de Jo 5,18; na numeração atual '
                'é o começo de 5,19, e é onde Parma começa a seção 3 (p. 314, imagem 326)',
        (5, 8): 'Parma acrescenta «Patris» no fim de Jo 5,30 («voluntatem ejus qui misit me Patris», p. 314, imagem 326), '
                'que a Vulgata Clementina não traz',
        (14, 3): 'a Vulgata Clementina põe «alioquin propter opera ipsa credite» no começo de Jo 14,12; na numeração atual '
                 'é o fim de 14,11, e é onde Parma acaba a seção 3 (p. 404, imagem 416)',
        (16, 1): 'a Vulgata Clementina põe «Haec autem vobis ab initio non dixi, quia vobiscum eram» no começo de Jo 16,5; '
                 'na numeração atual é o fim de 16,4, e é onde Parma acaba a seção 1 (p. 420, imagem 432)',
    },
}[NOME]

# seções cujo Evangelho, em Parma, não começa como o primeiro versículo da Vulgata (conferido na imagem)
INICIO_DIFERENTE = {
    'marcos': {},
    'joao': {
        (5, 3): FIM_DIFERENTE.get((5, 2)),
        (14, 1): 'Parma começa Jo 14,1 por «Et ait discipulis suis.» (p. 404, imagem 416), que a Vulgata Clementina não traz',
        (14, 4): FIM_DIFERENTE.get((14, 3)),
        (16, 2): FIM_DIFERENTE.get((16, 1)),
    },
}[NOME]

# onde a conferência procura o número de cada seção do comentário (João não tem a edição de Turim)
TESTEMUNHAS_DO_NUMERO = {'marcos': 'Vivès ou Turim'}.get(NOME, 'Vivès')


def partido(sec):
    """a seção começa no meio do versículo (o nome do campo é um em Marcos e outro na tabela da Etapa 0 de João)"""
    return sec.get('versiculo_inicial_partido') or sec.get('comeca_no_meio_do_versiculo')


def acaba_como(bloco, c, v, k=3):
    """o texto acaba como o versículo c,v? Pelo menos uma das k últimas palavras igual à do versículo, na mesma
    posição a contar do fim (a Catena às vezes muda a ordem ou um verbo no fim)"""
    # a palavra decidida que junta duas («unum sumus.», que o OCR lera colada) conta como duas
    fim = [L.normalizar(w) for t in bloco if t['nucleo'] and numero(t) is None
           for w in (t['txt'].split() if NOME == 'joao' and ' ' in t['txt'].strip() else [t['nucleo']])][-k:]
    alvo = [L.normalizar(w) for w in re.findall(r'[A-Za-zæœÆŒ]+', versiculo(c, v))][-k:]
    return any(difflib.SequenceMatcher(None, x, y).ratio() >= 0.75 for x, y in zip(fim[::-1], alvo[::-1]))


def conferir_divisao(c, partes, secoes, outras):
    """confere a divisão de um capítulo: cada seção do Evangelho começa pelo versículo inicial da Vulgata e acaba
    pelo final (a não ser que a seção seguinte comece no meio dele), e o começo de cada seção do comentário
    corresponde, em Vivès e em Turim, a um número de seção igual ao esperado"""
    problemas = []
    for k, sec in enumerate(secoes):
        cc, a, b = map(int, re.match(SIGLA + r' (\d+),(\d+)-(\d+)', sec['vulgata']).groups())
        ev = partes['evangelho'][k]
        if not partido(sec) and (c, k + 1) not in INICIO_DIFERENTE and not casa_incipit(ev, 0, cc, a):
            problemas.append(f'seção {k + 1}: o Evangelho não começa por {SIGLA} {cc},{a} ({" ".join(t["txt"] for t in ev[:5])})')
        seguinte_partida = k + 1 < len(secoes) and partido(secoes[k + 1])
        if not seguinte_partida and (c, k + 1) not in FIM_DIFERENTE and not acaba_como(ev, cc, b):
            problemas.append(f'seção {k + 1}: o Evangelho não acaba como {SIGLA} {cc},{b} '
                             f'(«… {" ".join(t["txt"] for t in ev[-5:])}»)')
        com = partes['comentario'][k]
        if not com:
            problemas.append(f'seção {k + 1}: comentário vazio')
            continue
        votos = []
        for nome in C.OUTRAS:
            # a primeira das palavras do começo que se alinhou nesta testemunha (o nome do autor, deformado, às
            # vezes não se alinha), e o número logo antes dela
            d, j = next(((d, t['alinh'][nome]) for d, t in enumerate(com[:8]) if nome in t.get('alinh', {})),
                        (None, None))
            if j is None:
                continue
            ws = outras[nome][max(0, j - d - 3):j - d + 1]
            nums = [numero(w) if numero(w) is not None else C.ROMANOS.get(L.normalizar(w['nucleo']))
                    for w in ws]
            nums = [int(x) for x in nums if x is not None]
            if nums:
                votos.append((nome, nums[-1]))
        bate = lambda v: v == k + 1 or v in CONFUSOES.get(k + 1, ())
        if votos and not any(bate(v) for _, v in votos):
            problemas.append(f'seção {k + 1}: no começo do comentário, ' +
                             ', '.join(f'{n} traz o número {v}' for n, v in votos))
        if not votos:
            problemas.append(f'seção {k + 1}: sem número correspondente em {TESTEMUNHAS_DO_NUMERO}')
    return problemas


# ---------- o livro inteiro ----------

# a última imagem do livro (Marcos: 457, o capítulo 16 acaba com «Amen.»; as seguintes não são de Marcos)
ULTIMA_IMAGEM = LIVRO['ultima_imagem'] or LIVRO['imagens'][-1]


def capitulo_zero(ts):
    """a epístola dedicatória (depois do título «EPISTOLA DEDICATORIA») e o prefácio (depois do título «PRAEFATIO»,
    até o título do Evangelho), com a epígrafe (Isa. 49) em letra menor no começo do prefácio. João não tem epístola:
    o prefácio vem depois do título «PRAEFATIO», com a epígrafe de Isa. 6"""
    if NOME == 'joao':
        return prefacio_sem_epistola(ts)
    ini = next(k for k, t in enumerate(ts) if L.normalizar(t['nucleo']).startswith('dedicator')) + 1
    pref = next(k for k, t in enumerate(ts) if k > ini and t.get('titulo'))
    carta = [t for t in ts[ini:pref] if not t.get('titulo')]
    resto = sem_vazias([t for t in ts[pref:] if not t.get('titulo')])
    k = 0
    while k < len(resto) and (resto[k].get('altura') or 40) < 36:
        k += 1
    epigrafe, prefacio = resto[:k], resto[k:]
    if carta:
        carta[0] = dict(carta[0], recuo=0)
    linhas = [f'@capitulo 0 | Parma {paginas(carta + resto)}', '',
              f'@parte Epistola dedicatoria | Parma {paginas(carta)}', frase(carta), '',
              f'@parte Praefatio | Parma {paginas(resto)}', '@epigrafe', frase([dict(t, recuo=0) for t in epigrafe]), '']
    parenteses_do_texto(carta)
    for tipo, autor, ind, ws in trechos(list(prefacio)):
        parenteses_do_texto(ws)
        linhas.append(f'@trecho {autor}' + (f' | {ind}' if ind else '') if tipo == 'trecho' else '@ligacao')
        linhas += [frase(ws), '']
    return '\n'.join(linhas).rstrip('\n') + '\n', {'carta': len(carta), 'epigrafe': len(epigrafe),
                                                     'prefacio': len(prefacio)}


def prefacio_sem_epistola(ts):
    """o prefácio de João: depois da linha de título «PRAEFATIO» (as linhas de título de antes, «Sancti Thomae
    Aquinatis Catena super Joannis Evangelium», ficam fora), com a epígrafe em letra menor no começo"""
    # a palavra do título que se parece com «PRAEFATIO» (o OCR novo lê «P-h'AVEFATIO»; a dúvida vai à imagem)
    pref = max(k for k, t in enumerate(ts) if t.get('titulo') and
               difflib.SequenceMatcher(None, 'praefatio', t['nucleo'].lower()).ratio() > 0.6)
    resto = sem_vazias([t for t in ts[pref:] if not t.get('titulo')])
    # a epígrafe acaba na linha da indicação «Isa. 6, 1.»: a altura das letras não serve, porque as linhas da
    # epígrafe com «p», «j», «q» saem tão altas quanto as do texto
    isa = next((k for k, t in enumerate(resto[:80]) if re.match(r'(?i)isa', t['nucleo'])), None)
    if isa is not None:
        k = isa
        while k < len(resto) and resto[k]['img'] == resto[isa]['img'] and resto[k].get('linha') == resto[isa].get('linha'):
            k += 1
    else:
        k = 0
        while k < len(resto) and (resto[k].get('altura') or 40) < 36:
            k += 1
    epigrafe, prefacio = resto[:k], resto[k:]
    linhas = [f'@capitulo 0 | Parma {paginas(resto)}', '',
              f'@parte Praefatio | Parma {paginas(resto)}', '@epigrafe', frase([dict(t, recuo=0) for t in epigrafe]), '']
    for tipo, autor, ind, ws in trechos(list(prefacio)):
        parenteses_do_texto(ws)
        linhas.append(f'@trecho {autor}' + (f' | {ind}' if ind else '') if tipo == 'trecho' else '@ligacao')
        linhas += [frase(ws), '']
    return '\n'.join(linhas).rstrip('\n') + '\n', {'carta': 0, 'epigrafe': len(epigrafe), 'prefacio': len(prefacio)}


def gerar_textos(texto, outras):
    """{capítulo: (texto do arquivo latim/mcNN.txt, avisos da divisão, problemas da conferência da divisão)} e, para
    cada palavra do texto votado, o capítulo em que ficou"""
    tab = ler_secoes()
    texto = [t for t in texto if t['img'] <= ULTIMA_IMAGEM]
    caps = titulos_de_capitulo(texto)
    ncap = LIVRO['capitulos']
    if len(caps) != ncap:
        raise SystemExit(f'achados {len(caps)} títulos de capítulo, e não {ncap}')
    del PROVAVEIS[:], avisos_indicacao[:], SUSPEITAS[:]
    out, cap_de = {}, {}
    zero, info = capitulo_zero(texto[:caps[0][0]])
    out[0] = (zero, [f'epístola: {info["carta"]} palavras; epígrafe: {info["epigrafe"]}; prefácio: {info["prefacio"]}'], [])
    for t in texto[:caps[0][0]]:
        cap_de[t.get('chave') or f"+{t['img']}:{t['caixa'][0]}:{t['caixa'][1]}"] = 0
    for c in range(1, ncap + 1):
        i, j, s = caps[c - 1]
        fim = caps[c][0] if c < ncap else len(texto)
        for t in texto[i:fim]:
            cap_de[t.get('chave') or f"+{t['img']}:{t['caixa'][0]}:{t['caixa'][1]}"] = c
        ts = sem_vazias([t for t in texto[j:fim] if not t.get('titulo')])
        partes, av = dividir_capitulo(ts, len(tab[c]['secoes']), tab[c]['secoes'])
        if not partes:
            raise SystemExit(f'capítulo {c}: a divisão em seções falhou: {av}')
        out[c] = (escrever_capitulo(c, ts, partes, tab[c]), av, conferir_divisao(c, partes, tab[c]['secoes'], outras))
    return out, cap_de
