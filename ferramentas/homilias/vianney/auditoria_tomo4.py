#!/usr/bin/env python3
"""Tarefa 1C2-14 (testes e diffs): auditoria das mudanças no texto do tomo 4 desde o texto anterior à revisão.

Para cada commit que mudou os arquivos frances/v64–v85 desde b1b5139 (o texto antes da revisão do tomo 4), refaz
a partir do arquivo do commit anterior, só com o que está registrado para a tarefa daquele commit, o arquivo
esperado, e o compara letra por letra com o arquivo do commit. Se forem iguais, a mudança do commit é exatamente
a registrada: nenhuma palavra, sinal, chamada ou nota mudou sem decisão. Confere também que a camada de 1893
ficou guardada (as variantes registradas são o texto que estava no arquivo) e conta parênteses, chamadas e notas
de cada sermão antes e depois.

Uso (na raiz do repositório, com o histórico do git):
  auditar    refaz tudo e grava revisao-1883/auditoria-tomo4.json
  conferir   refaz tudo e confere com o registro gravado (e o estado final com os arquivos atuais)

Correções posteriores à auditoria (CORRECOES): mudanças do texto autorizadas depois do commit auditado, cada uma com o
seu registro. O arquivo de agora tem de ser o do commit auditado com só as trocas registradas de cada correção.
Um registro cujas trocas têm «posicao_depois» (a V13) aplica-se pela posição de cada troca, em ordem crescente, e cada
trecho «antes» tem de estar exatamente nessa posição; os outros, procurando o trecho «antes» (função trocar).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import OrderedDict as O

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
RV = os.path.join(V, 'revisao-1883')
REG = os.path.join(RV, 'auditoria-tomo4.json')
sys.path.insert(0, AQUI)
from medida_1883 import CONFERENCIA_1C2_13  # noqa: E402
import camadas_1883  # noqa: E402

BASE = 'b1b5139'  # texto do tomo 4 antes da revisão (o mesmo da 1C2-02)
FINAL = '235ed4d'  # último commit que mudou o texto (1C2-13)
TOMO4 = ['v%d' % i for i in range(64, 86)]
DE_1883 = ['v%d' % i for i in range(64, 80)]
# os commits que aplicaram as tarefas, na ordem; nenhum outro commit pode ter mudado os arquivos do tomo 4
COMMITS = O([
    ('e390afa', '1C2-04'), ('b51436d', '1C2-05'), ('37e72be', '1C2-06'), ('44b5c6c', '1C2-07'), ('b9cf3ff', '1C2-09'),
    ('503b7f9', '1C2-10'), ('6954317', '1C2-11'), ('65b6cbd', '1C2-12'), ('235ed4d', '1C2-13'),
])
# correções autorizadas depois do commit auditado (FINAL): tarefa -> registro com as trocas «antes» -> «depois»
CORRECOES = O([
    ('1C2-15', 'revisao-1883/registro-tomo4-e.json'),  # os 8 algarismos no lugar de letras («Corrigir os 8 casos»)
    ('1C2-16', 'revisao-1883/linha-conferencia-tomo4.json'),  # a linha @conferencia cita a correção (ressalva da aprovação)
    ('V13', 'revisao-1883/pontuacao-aplicacao-tomo4.json'),  # pontuação de 1883 conferida na imagem (aplicação autorizada em 16/12/2026)
])
# depois da V13, as camadas de revisao-1883/camadas-posteriores.json (documentação da V13, tarefas da 1C3), na ordem
for _cid, _reg, _ in camadas_1883.camadas():
    CORRECOES[_cid] = _reg
REGISTROS = O([
    ('1C2-04', 'revisao-1883/registro-tomo4.json'), ('1C2-05', 'revisao-1883/registro-tomo4-b.json'),
    ('1C2-06', 'revisao-1883/registro-tomo4-c.json e revisao-1883/epigrafes-tomo4.json'), ('1C2-07', 'revisao-1883/registro-tomo4-d.json'),
    ('1C2-09', 'revisao-1883/registro-notas-tomo4.json'), ('1C2-10', 'revisao-1883/cabecalhos-tomo4.json'),
    ('1C2-11', 'revisao-1883/registro-chamadas-tomo4.json'), ('1C2-12', 'revisao-1883/origem-notas-tomo4.json'),
    ('1C2-13', 'linha @conferencia de medida_1883.py (CONFERENCIA)'),
])


def git(*args):
    r = subprocess.run(['git'] + list(args), capture_output=True, text=True, cwd=RAIZ)
    if r.returncode:
        raise SystemExit('git %s: %s' % (' '.join(args), r.stderr.strip()))
    return r.stdout


def arquivo(commit, cod):
    return git('show', '%s:dados/homilias/vianney/frances/%s.txt' % (commit, cod))


def jl(nome):
    with open(os.path.join(RV, nome), encoding='utf-8') as f:
        return json.load(f)


def sha(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()


# --- trocas de trecho (registros com «antes» e «depois»)

def trocar(texto, antes, depois, alvo):
    """troca uma ocorrência de «antes» por «depois»; entre várias, a que tem no alvo o mesmo contexto"""
    oc = [m.start() for m in re.finditer(re.escape(antes), texto)]
    if not oc:
        return None
    if len(oc) > 1:
        for n in (40, 20, 10, 4):
            boas = [i for i in oc if texto[max(0, i - n):i] + depois + texto[i + len(antes):i + len(antes) + n] in alvo]
            if boas:
                oc = boas
                break
    i = oc[0]
    return texto[:i] + depois + texto[i + len(antes):]


def trocas_por_posicao(texto, regs, erros, onde):
    """aplica as trocas pela posição no texto de depois («posicao_depois»), em ordem crescente; o trecho tem de estar lá"""
    for r in sorted(regs, key=lambda r: r['posicao_depois']):
        p = r['posicao_depois']
        if texto[p:p + len(r['antes'])] != r['antes']:
            erros.append('%s %s: trecho «antes» não está na posição registrada' % (onde, r['id']))
            continue
        texto = texto[:p] + r['depois'] + texto[p + len(r['antes']):]
    return texto


def trocas(texto, regs, alvo, erros, onde):
    for r in regs:
        novo = trocar(texto, r['antes'], r['depois'], alvo)
        if novo is None:
            erros.append('%s %s: trecho «antes» não está no arquivo' % (onde, r['id']))
            continue
        texto = novo
    return texto


def ponto(texto, r, it):
    """posição do item do levantamento no texto, pelo contexto (o «antes» pode ser vazio ou repetido)"""
    esq, dir_ = it['contexto']
    for k in (60, 30, 15, 8, 4):
        alvo = esq[-k:] + r['antes'] + dir_[:k]
        oc = [m.start() + len(esq[-k:]) for m in re.finditer(re.escape(alvo), texto)]
        if len(oc) == 1:
            return oc[0]
    return None


def trocas_por_item(texto, regs, lev, alvo, erros, onde):
    """como revisao_1883.py aplicar: S e H trocam o trecho achado; A e T trocam a palavra no ponto do item
    (inserção: palavra e um espaço; trecho apagado: tira um dos dois espaços que ficariam juntos)"""
    for r in regs:
        if r['acao'] in ('S', 'H') or r['id'] not in lev:
            novo = trocar(texto, r['antes'], r['depois'], alvo)
            if novo is None:
                erros.append('%s %s: trecho «antes» não está no arquivo' % (onde, r['id']))
            else:
                texto = novo
            continue
        ini = ponto(texto, r, lev[r['id']])
        if ini is None:
            erros.append('%s %s: ponto do item não achado' % (onde, r['id']))
            continue
        fim = ini + len(r['antes'])
        novo = r['depois'] + (' ' if not r['antes'] and r['depois'] else '')
        esq, dir_ = texto[:ini], texto[fim:]
        if not novo.strip():
            novo = ''
            if esq.endswith(' ') and (dir_.startswith(' ') or dir_[:1] in (',', '.', '\n')):
                esq = esq[:-1]
            elif esq.endswith('\n') and dir_.startswith(' '):
                dir_ = dir_[1:]
        texto = esq + novo + dir_
    return texto


def renumerar_paragrafos(texto):
    n = [0]

    def f(m):
        n[0] += 1
        return '@paragrafo %d' % n[0]
    return re.sub(r'(?m)^@paragrafo \d+$', f, texto)


# --- notas: partes do arquivo

def partes(texto):
    return texto.split('\n\n')


def num_nota(p):
    m = re.match(r'@nota (\d+)(?: (?:1883|1893|projeto))?\n', p)
    return int(m.group(1)) if m else None


def ordenar_notas(texto):
    fim = texto[len(texto.rstrip('\n')):]
    ps = partes(texto.rstrip('\n'))
    i = next(k for k, p in enumerate(ps) if p.startswith('@nota'))
    notas = ps[i:]
    assert all(p.startswith('@nota') for p in notas)
    com = sorted([p for p in notas if num_nota(p) is not None], key=num_nota)
    sem = [p for p in notas if num_nota(p) is None]
    return '\n\n'.join(ps[:i] + com + sem) + fim


def renumerar(texto, mapa):
    """chamadas [^n] e cabeçalhos @nota n, de uma vez, pelo mapa número antigo → novo («sem chamada» → n)"""
    m = {str(k): str(v) for k, v in mapa.items()}
    texto = re.sub(r'\[\^(\d+)\]', lambda x: '[^%s]' % m.get(x.group(1), x.group(1)), texto)
    texto = re.sub(r'(?m)^@nota (\d+)$', lambda x: '@nota %s' % m.get(x.group(1), x.group(1)), texto)
    if 'sem chamada' in m:
        assert texto.count('@nota-sem-chamada\n') == 1
        texto = texto.replace('@nota-sem-chamada\n', '@nota %s\n' % m['sem chamada'])
    return texto


def protegido(t):
    return t.replace('[^', '[§')


def desproteger(t):
    return t.replace('[§', '[^')


# --- o que cada tarefa registrou, refeito sobre o arquivo do commit anterior

def esperado(tarefa, cod, antes, alvo, erros, camada):
    onde = '%s %s' % (tarefa, cod)
    if tarefa in ('1C2-04', '1C2-05', '1C2-07'):
        arq = {'1C2-04': 'registro-tomo4.json', '1C2-05': 'registro-tomo4-b.json', '1C2-07': 'registro-tomo4-d.json'}[tarefa]
        regs = [r for r in jl(arq)['itens'] if r['codigo'] == cod and r['antes'] != r['depois']]
        lev = {i['id']: i for i in jl('levantamento-tomo4.json')['itens']}
        return renumerar_paragrafos(trocas_por_item(antes, regs, lev, alvo, erros, onde)), len(regs)
    if tarefa == '1C2-06':
        t, n = antes, 0
        epi = [e for e in jl('epigrafes-tomo4.json')['itens'] if e['sermao'] == cod]
        if epi:
            e = epi[0]
            m = re.search(r'(?ms)^@cabecalho\n(.*?)\n\n', t)
            cab = m.group(1).split('\n')
            k = len(e['forma_recebida'])
            if cab[-k:] != e['forma_recebida']:
                erros.append('%s: a forma recebida da epígrafe não é o fim do cabeçalho' % onde)
            camada.append(O([('tarefa', tarefa), ('sermao', cod), ('o_que', 'epígrafe recebida (forma de 1893)'),
                             ('registrada_em', 'epigrafes-tomo4.json (forma_recebida) e catálogo (cabecalho_1893)'),
                             ('igual_ao_arquivo', cab[-k:] == e['forma_recebida'])]))
            novo = '@cabecalho\n' + '\n'.join(cab[:-k]) + '\n\n@epigrafe\n' + '\n'.join(e['decisao']['depois']) + '\n\n'
            t = t[:m.start()] + novo + t[m.end():]
            n += 1
        regs = [r for r in jl('registro-tomo4-c.json')['itens'] if r['codigo'] == cod and r['antes'] != r['depois']]
        t = trocas(t, regs, alvo, erros, onde)
        if cod == 'v74':
            t = renumerar_paragrafos(t)
        return t, n + len(regs)
    if tarefa == '1C2-09':
        R = jl('registro-notas-tomo4.json')
        alts = [a for a in R['alteracoes'] if a['sermao'] == cod]
        t = antes
        for a in alts:
            if a['tipo'] != 'texto de 1883':
                continue
            cab = '@nota-sem-chamada' if a['nota_antes'] == 'sem chamada' else '@nota %s' % a['nota_antes']
            m = re.search(r'(?m)^%s\n(.*)$' % re.escape(cab), t)
            if not m:
                erros.append('%s %s: nota %s não está no arquivo' % (onde, a['id'], a['nota_antes']))
                continue
            if 'variante_1893' in a:
                camada.append(O([('tarefa', tarefa), ('sermao', cod), ('o_que', 'nota %s (%s): redação de 1893' % (a['nota_antes'], a['id'])),
                                 ('registrada_em', 'registro-notas-tomo4.json (variante_1893)'), ('igual_ao_arquivo', m.group(1) == a['variante_1893'])]))
            elif m.group(1) != a['depois']:
                erros.append('%s %s: nota sem variante registrada e com texto diferente' % (onde, a['id']))
            t = t[:m.start(1)] + protegido(a['depois']) + t[m.end(1):]
        mapa = R['sermoes'][cod]['renumeracao'] if cod in R['sermoes'] else {}
        t = renumerar(t, mapa)
        for a in alts:
            if a['tipo'] != 'inclusão':
                continue
            novo = trocar(t, a['corpo_antes'], protegido(a['corpo_depois']), protegido(alvo))
            if novo is None:
                erros.append('%s %s: corpo_antes não está no arquivo' % (onde, a['id']))
                continue
            if 'variante_1893' in a:
                camada.append(O([('tarefa', tarefa), ('sermao', cod), ('o_que', 'trecho do corpo (%s)' % a['id']),
                                 ('registrada_em', 'registro-notas-tomo4.json (variante_1893) e origem-notas-tomo4.json (variantes_1893)'),
                                 ('igual_ao_arquivo', a['variante_1893'] in a['corpo_antes'] and a['variante_1893'] not in a['corpo_depois'])]))
            fim = novo[len(novo.rstrip('\n')):]
            t = novo.rstrip('\n') + '\n\n@nota %s\n%s' % (a['nota_depois'], protegido(a['depois'])) + fim
        return ordenar_notas(desproteger(t)), len(alts)
    if tarefa == '1C2-10':
        it = [i for i in jl('cabecalhos-tomo4.json')['itens'] if i['codigo'] == cod]
        if not it:
            return antes, 0
        i = it[0]
        m = re.search(r'(?ms)^@cabecalho\n(.*?)\n\n', antes)
        cab = m.group(1).split('\n')
        camada.append(O([('tarefa', tarefa), ('sermao', cod), ('o_que', 'cabeçalho (forma recebida, sem a epígrafe)'),
                         ('registrada_em', 'cabecalhos-tomo4.json (cabecalho_antes) e catálogo (cabecalho_1893)'),
                         ('igual_ao_arquivo', cab == i['cabecalho_antes'])]))
        if cab != i['cabecalho_antes']:
            erros.append('%s: cabecalho_antes diferente do arquivo' % onde)
        return antes[:m.start(1)] + '\n'.join(i['cabecalho_depois']) + antes[m.end(1):], int(i['cabecalho_antes'] != i['cabecalho_depois'])
    if tarefa == '1C2-11':
        R = jl('registro-chamadas-tomo4.json')
        alts = [a for a in R['alteracoes'] if a['sermao'] == cod]
        t = antes
        for a in alts:
            novo = trocar(t, a['antes'], protegido(a['depois']), protegido(alvo))
            if novo is None:
                erros.append('%s %s: trecho «antes» não está no arquivo' % (onde, a['id']))
                continue
            t = novo
        t = renumerar(t, R['renumeracao'].get(cod, {}))
        return ordenar_notas(desproteger(t)), len(alts)
    if tarefa == '1C2-12':
        org = {(n['sermao'], n['nota']): n['origem_proposta'] for n in jl('origem-notas-tomo4.json')['notas']}
        falta = []

        def marca(m):
            o = org.get((cod, m.group(1)))
            if not o:
                falta.append(m.group(1))
                return m.group(0)
            return '@nota %s %s' % (m.group(1), o)
        t = re.sub(r'(?m)^@nota (\d+)$', marca, antes)
        if falta:
            erros.append('%s: notas sem origem registrada: %s' % (onde, falta))
        return t, len(re.findall(r'(?m)^@nota \d+$', antes))
    if tarefa == '1C2-13':
        if cod not in DE_1883:
            return antes, 0
        return re.sub(r'(?m)^@conferencia .*$', lambda m: CONFERENCIA_1C2_13, antes, count=1), 1
    raise ValueError(tarefa)


def contagens(t):
    corpo = '\n\n'.join(p for p in partes(t) if p.startswith('@paragrafo') or p.startswith('@epigrafe') or p.startswith('@cabecalho'))
    notas = '\n\n'.join(p for p in partes(t) if p.startswith('@nota'))
    return O([('parenteses_abertos', corpo.count('(')), ('parenteses_fechados', corpo.count(')')),
              ('parenteses_nas_notas', notas.count('(') + notas.count(')')),
              ('chamadas', len(re.findall(r'\[\^\d+\]', corpo))), ('notas', len(re.findall(r'(?m)^@nota', t))),
              ('paragrafos', len(re.findall(r'(?m)^@paragrafo \d+$', t)))])


def auditar():
    erros, camada = [], []
    # 1. nenhum outro commit mudou os arquivos do tomo 4, e nenhum arquivo dos outros tomos mudou desde a base
    log = git('log', '--format=%h', '%s..%s' % (BASE, FINAL), '--', *['dados/homilias/vianney/frances/%s.txt' % c for c in TOMO4]).split()
    if [c[:7] for c in reversed(log)] != list(COMMITS):
        erros.append('commits que mudaram o tomo 4: %s (esperados %s)' % (list(reversed(log)), list(COMMITS)))
    outros = [f for f in git('diff', '--name-only', BASE, FINAL, '--', 'dados/homilias/vianney/frances').split()
              if os.path.basename(f)[:-4] not in TOMO4]
    if outros:
        erros.append('arquivos de outros tomos mudados: %s' % outros)
    # 2. cada commit: arquivo esperado (registro aplicado ao arquivo do commit anterior) = arquivo do commit
    por_commit = O()
    for c, tarefa in COMMITS.items():
        mudados = [os.path.basename(f)[:-4] for f in git('diff', '--name-only', c + '^', c, '--', 'dados/homilias/vianney/frances').split()]
        linhas = O()
        for cod in TOMO4:
            antes, depois = arquivo(c + '^', cod), arquivo(c, cod)
            e, n = esperado(tarefa, cod, antes, depois, erros, camada)
            igual = e == depois
            if not igual:
                erros.append('%s (%s) %s: arquivo diferente do que o registro produz' % (tarefa, c, cod))
            if (cod in mudados) != (antes != depois):
                erros.append('%s %s: lista de mudados' % (tarefa, cod))
            # os 22 sermões ficam no registro, também os que o commit não mudou (comparados do mesmo modo)
            linhas[cod] = O([('mudou', antes != depois), ('operacoes_registradas', n), ('igual_ao_registro', igual)])
        por_commit[c] = O([('tarefa', tarefa), ('registro', REGISTROS[tarefa]), ('sermoes_mudados', mudados), ('sermoes', linhas),
                           ('todos_iguais_ao_registro', all(x['igual_ao_registro'] for x in linhas.values()))])
    # 3. contagens antes e depois, por sermão, e a tarefa (commit) de cada mudança
    cont = O()
    for cod in TOMO4:
        a, d = contagens(arquivo(BASE, cod)), contagens(arquivo(FINAL, cod))
        cont[cod] = O((k, [a[k], d[k]]) for k in a)
        por_tarefa = O()
        for c, tarefa in COMMITS.items():
            x, y = contagens(arquivo(c + '^', cod)), contagens(arquivo(c, cod))
            dif = O((k, [x[k], y[k]]) for k in x if x[k] != y[k])
            if dif:
                por_tarefa[tarefa] = dif
        if por_tarefa:
            cont[cod]['mudancas_por_tarefa'] = por_tarefa
        soma = {k: sum(v[k][1] - v[k][0] for v in por_tarefa.values() if k in v) for k in a}
        if any(soma[k] != d[k] - a[k] for k in a):
            erros.append('%s: contagens sem tarefa' % cod)
    final = O((cod, sha(arquivo(FINAL, cod))) for cod in TOMO4)
    # 4. correções autorizadas depois do commit auditado: arquivo de agora = arquivo de FINAL + só as trocas registradas
    # as correções aplicam-se em sequência, cada uma sobre o resultado da anterior; o resultado final tem de ser o arquivo de agora
    correcoes, atual = [], O()
    cur = O((cod, arquivo(FINAL, cod)) for cod in TOMO4)
    agora = O((cod, open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()) for cod in TOMO4)
    por_correcao = []
    for tarefa, nome in CORRECOES.items():
        r = json.load(open(os.path.join(V, nome), encoding='utf-8'), object_pairs_hook=O)
        linhas = O()
        for cod in TOMO4:
            its = [i for i in r['itens'] if i['codigo'] == cod]
            if its and all('posicao_depois' in i for i in its):
                e = trocas_por_posicao(cur[cod], its, erros, tarefa + ' ' + cod)
            else:
                e = trocas(cur[cod], its, agora[cod], erros, tarefa + ' ' + cod)
            if (e != cur[cod]) != bool(its):
                erros.append('%s %s: mudou sem troca registrada, ou troca registrada sem mudança' % (tarefa, cod))
            linhas[cod] = O([('mudou', e != cur[cod]), ('trocas_registradas', len(its)), ('igual_ao_registro', None)])
            cur[cod] = e
        por_correcao.append((tarefa, nome, r, linhas))
    for cod in TOMO4:
        if cur[cod] != agora[cod]:
            erros.append('%s: arquivo de agora diferente do commit %s com as trocas registradas das correções' % (cod, FINAL))
        atual[cod] = sha(agora[cod])
    for tarefa, nome, r, linhas in por_correcao:
        for cod, x in linhas.items():
            x['igual_ao_registro'] = cur[cod] == agora[cod]
        correcoes.append(O([('tarefa', tarefa), ('registro', nome), ('trocas', sum(1 for i in r['itens'] if i['codigo'] in TOMO4)),
                            ('sermoes_mudados', [c for c, x in linhas.items() if x['mudou']]), ('sermoes', linhas),
                            ('todos_iguais_ao_registro', all(x['igual_ao_registro'] for x in linhas.values()))]))
    reg = O()
    reg['_leia'] = [
        'Tarefa 1C2-14 (testes e diffs). Gerado por ferramentas/homilias/vianney/auditoria_tomo4.py auditar.',
        'Para cada commit que mudou frances/v64–v85 desde %s, o arquivo do commit foi refeito a partir do arquivo do commit anterior só com o registro da tarefa daquele commit, e comparado letra por letra. «igual_ao_registro» verdadeiro: a mudança do commit é exatamente a registrada.' % BASE,
        '«camada_1893»: cada forma de 1893 que saiu do texto e o registro onde ficou guardada, conferida com o texto que estava no arquivo.',
        '«contagens»: [antes, depois] de cada sermão (antes: %s; depois: %s), com a tarefa de cada mudança («mudancas_por_tarefa»); cada mudança está num commit cuja diferença é exatamente a registrada.' % (BASE, FINAL),
        '«correcoes_posteriores»: correções do texto autorizadas depois do commit auditado (%s); o arquivo de agora foi refeito a partir do arquivo daquele commit só com as trocas do registro de cada correção e comparado letra por letra. «sha256_atual»: o texto conferido de agora, que «conferir» exige nos arquivos.' % FINAL,
    ]
    reg['tarefa'] = '1C2-14'
    reg['data'] = '2026-12-15'
    reg['base'] = BASE
    reg['final'] = FINAL
    reg['commits'] = por_commit
    reg['camada_1893'] = camada
    reg['contagens'] = cont
    reg['sha256_final'] = final
    if CORRECOES:
        reg['correcoes_posteriores'] = correcoes
        reg['sha256_atual'] = atual
    reg['resumo'] = O([('commits', len(COMMITS)), ('sermoes_comparados_por_commit', len(TOMO4)),
                       ('comparacoes', len(COMMITS) * len(TOMO4)),
                       ('sermoes_mudados', sum(len(x['sermoes_mudados']) for x in por_commit.values())),
                       ('todos_iguais_ao_registro', all(x['todos_iguais_ao_registro'] for x in por_commit.values())),
                       ('camada_1893_conferida', len(camada)), ('camada_1893_igual', sum(1 for x in camada if x['igual_ao_arquivo'])),
                       ('correcoes_posteriores', [O([('tarefa', x['tarefa']), ('trocas', x['trocas']), ('sermoes_mudados', len(x['sermoes_mudados'])),
                                                     ('todos_iguais_ao_registro', x['todos_iguais_ao_registro'])]) for x in correcoes]),
                       ('erros', len(erros))])
    return reg, erros


def gravar(reg):
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')


def conferir():
    reg, erros = auditar()
    g = json.load(open(REG, encoding='utf-8'), object_pairs_hook=O)
    for k in ('commits', 'camada_1893', 'contagens', 'sha256_final', 'correcoes_posteriores', 'sha256_atual', 'resumo'):
        if json.loads(json.dumps(reg[k])) != json.loads(json.dumps(g[k])):
            erros.append('registro gravado diferente do refeito: %s' % k)
    for cod in TOMO4:  # o texto de agora é o auditado
        if sha(open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8').read()) != g.get('sha256_atual', g['sha256_final'])[cod]:
            erros.append('%s: o arquivo mudou depois do texto auditado (%s e as correções registradas)' % (cod, FINAL))
    return reg, erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd not in ('auditar', 'conferir'):
        print(__doc__)
        sys.exit(2)
    reg, erros = auditar() if cmd == 'auditar' else conferir()
    if cmd == 'auditar':
        gravar(reg)
    for e in erros:
        print('ERRO', e)
    r = reg['resumo']
    print('commits: %d; sermões mudados: %d; todos iguais ao registro: %s; camada de 1893: %d/%d; correções posteriores: %s | erros: %d' % (
        r['commits'], r['sermoes_mudados'], r['todos_iguais_ao_registro'], r['camada_1893_igual'], r['camada_1893_conferida'],
        ', '.join('%s %d trocas em %d sermões, iguais: %s' % (x['tarefa'], x['trocas'], x['sermoes_mudados'], x['todos_iguais_ao_registro'])
                  for x in r['correcoes_posteriores']) or 'nenhuma', len(erros)))
    sys.exit(1 if erros else 0)
