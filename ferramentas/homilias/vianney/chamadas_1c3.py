"""Tarefa 1C3-02: notas sem chamada e chamadas sem nota nos tomos 1 a 3.

O inventário de partida é a lista «Notas de rodapé com problema na transcrição» de COLACAO.md (14 sermões, feita na
importação). Os casos já resolvidos nas etapas 1A, 1B, 1C1 e 1C2-11 ficam rastreados em HISTORICO, com o registro
onde estão. Os três que restavam (v19, v36, v52, notas de 1893 sem chamada) foram examinados na transcrição de 1893
(fonte interna «transcricao-1893»: a página da chamada impressa e o rodapé com o mesmo número) e na imagem de 1883.

Só se aplica a chamada cujo lugar está impresso (DECISOES, «aplicar»): o algarismo da chamada na transcrição, na
mesma página do rodapé com o mesmo número. Sem esse algarismo, a nota fica sem chamada («preservar»), mesmo quando
o conteúdo sugere um lugar (regra da 1C3-02: não criar chamadas por proximidade temática).

A aplicação é uma camada posterior à V13 (camadas_1883.py): o registro guarda cada troca com a posição no texto
depois dela; desfeita, volta o texto de antes. Pôr uma chamada renumera as notas seguintes (notas_origem.juntar).

    python3 ferramentas/homilias/vianney/chamadas_1c3.py simular    # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/chamadas_1c3.py aplicar    # grava os sermões, o registro e a camada
    python3 ferramentas/homilias/vianney/chamadas_1c3.py conferir   # confere sermões, registro e camada
"""
import difflib
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict as O

sys.path.insert(0, os.path.dirname(__file__))
import camadas_1883  # noqa: E402
from notas_origem import separar, juntar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
NOME_REG = 'revisao-1883/chamadas-tomos1a3.json'
REG = os.path.join(V, NOME_REG)
CAMADA = '1C3-02'
DATA = '2026-12-16'

HISTORICO = [
    ('v19', 1, '1 nota sem chamada', 'examinada nesta tarefa (DECISOES)', None),
    ('v21', 1, '1 nota sem chamada',
     'resolvida na etapa 1A: a nota de 1883 «Pour nous montrer deux choses» foi chamada no vestígio «approcher de lui 2.» '
     '(1883, p. 396 do PDF)', 'revisao-1883/notas-tomo1.json («alteracoes», v21, «chamada»)'),
    ('v30', 2, '1 chamada sem nota',
     'resolvida na etapa 1B: a extração tinha emendado numa nota de 1893 o texto da nota G bis de 1883, que voltou para '
     'a sua chamada («le peuple»); a nota H de 1883 também foi reposta (1883, pp. 476–477 do PDF)',
     'revisao-1883/notas-tomo2.json («alteracoes», v30)'),
    ('v36', 2, '1 nota sem chamada', 'examinada nesta tarefa (DECISOES); o vestígio «point 1.» foi retirado na etapa 1B, '
     'com a indicação de tratar a chamada com as notas', 'revisao-1883/registro-tomo2.json (v36-012)'),
    ('v47', 3, '1 chamada sem nota',
     'resolvida na etapa 1C1: a extração tinha emendado duas notas de 1893 numa só; a segunda voltou para a sua chamada '
     '(«une poignée de foin»)', 'revisao-1883/notas-tomo3.json («alteracoes», v47)'),
    ('v51', 3, '1 nota sem chamada',
     'resolvida na etapa 1C1: chamada no espaço solto de «l’impératrice Élisabeth ,», lugar da chamada perdida',
     'revisao-1883/notas-tomo3.json («alteracoes», v51)'),
    ('v52', 3, '2 notas sem chamada',
     'uma resolvida na etapa 1C1 («I COR, XII, 3.», chamada no vestígio «Saint-Esprit 2»); a outra («MATTH. XV, 25.») '
     'examinada nesta tarefa (DECISOES)', 'revisao-1883/registro-tomo3.json (v52-004); revisao-1883/notas-tomo3.json'),
    ('v55', 3, '1 nota sem chamada',
     'resolvida na etapa 1C1: chamada no vestígio «martyrs 1.»; 1883 não tem nota nesse ponto (p. 238 do PDF)',
     'revisao-1883/registro-tomo3.json (v55-003); revisao-1883/notas-tomo3.json'),
    ('v58', 3, '1 chamada sem nota',
     'resolvida na etapa 1C1: a extração tinha emendado duas notas de 1893 numa só; a segunda voltou para a sua chamada '
     '(«qui produit la virginité»)', 'revisao-1883/notas-tomo3.json («alteracoes», v58)'),
    ('v64', 4, '1 nota sem chamada', 'resolvida na 1C2-11 (tomo 4)', 'revisao-1883/registro-chamadas-tomo4.json'),
    ('v69', 4, '1 nota sem chamada', 'resolvida na 1C2-11 (tomo 4)', 'revisao-1883/registro-chamadas-tomo4.json'),
    ('v75', 4, '1 nota sem chamada', 'resolvida na 1C2-11 (tomo 4)', 'revisao-1883/registro-chamadas-tomo4.json'),
    ('v76', 4, '1 nota sem chamada', 'resolvida na 1C2-11 (tomo 4)', 'revisao-1883/registro-chamadas-tomo4.json'),
    ('v79', 4, '1 nota sem chamada', 'resolvida na 1C2-11 (tomo 4)', 'revisao-1883/registro-chamadas-tomo4.json'),
]

DECISOES = [
    O([
        ('id', 'v19-sc'), ('sermao', 'v19'), ('tomo', 1), ('nota', 'Matth. xxiv, 43.'), ('decisao', 'aplicar'),
        ('antes', 'dans le moment où il est le plus endormi 3 ; de même'),
        ('depois', 'dans le moment où il est le plus endormi[^+] ; de même'),
        ('evidencia', O([
            ('transcricao_1893', 'página 197 do PDF do tomo 1: «…dans le moment où il est le plus endormi⏎3 ; de même, '
                                 'nous dit-il…» e, no rodapé da mesma página, «3 Matth. xxiv, 43.» (rodapés 1 e 2 da '
                                 'página: «Joan. xii, 35.», «Marc. xiii, 33.»)'),
            ('texto_de_trabalho', 'o «3» da chamada continuava no texto, solto («le plus endormi 3 ;»)'),
            ('imagem_1883', 'p. 348 do PDF do tomo 1: «dans le moment où il est le plus endormi ; de même»; sem algarismo, '
                            'sem chamada e sem rodapé na página (a nota não é de 1883)'),
            ('conteudo', 'Mt 24,43 é o ladrão que vem de noite e surpreende o dono da casa, a frase do sermão; e a nota '
                         'seguinte, «Ibid. 27.», só faz sentido depois de «Matth. xxiv, 43.» (Mt 24,27 é o relâmpago «de '
                         'l’Orient à l’Occident» do sermão), ao passo que antes ficava depois de «Marc. xiii, 33.»; isto '
                         'confirma, não decide'),
        ])),
        ('motivo', 'O lugar da chamada está impresso na transcrição de 1893, na página do rodapé com o mesmo número, e o '
                   'algarismo ainda estava no texto: o «3» solto é a chamada da nota sem chamada. Sai o algarismo, entra '
                   'a chamada; 1883 não tem nada nesse ponto, e o texto de 1883 continua igual.'),
    ]),
    O([
        ('id', 'v36-sc'), ('sermao', 'v36'), ('tomo', 2), ('nota', 'Vie des Pères du désert, t.II, p.417.'),
        ('decisao', 'aplicar'),
        ('antes', 'vous n’en avez point. ” Hélas'),
        ('depois', 'vous n’en avez point[^+]. ” Hélas'),
        ('evidencia', O([
            ('transcricao_1893', 'página 130 do PDF do tomo 2: «…vous n’avez qu’une fausse vertu ou, plutôt, vous n’en '
                                 'avez point⏎1. ” Hélas, M.F.…» e, no rodapé da mesma página, «1 Vie des Pères du désert, '
                                 't.II, p.417.» (o outro rodapé da página: «2 III REG. XIV.»)'),
            ('texto_de_trabalho', 'o «1» da chamada foi retirado na etapa 1B (registro-tomo2.json, v36-012: «o «1» solto '
                                  'era a chamada da nota (a nota fica sem chamada; tratar na conferência das notas)»)'),
            ('imagem_1883', 'p. 285 do PDF do tomo 2: «vous n’en avez point. » Hélas !»; sem algarismo, sem chamada e sem '
                            'rodapé na página'),
        ])),
        ('motivo', 'O lugar da chamada está impresso na transcrição de 1893, na página do rodapé com o mesmo número, e o '
                   'vestígio foi registrado na 1B. A chamada volta ao lugar do algarismo retirado; o texto de 1883 '
                   'continua igual.'),
    ]),
    O([
        ('id', 'v52-sc'), ('sermao', 'v52'), ('tomo', 3), ('nota', 'MATTH. XV, 25.'), ('decisao', 'preservar'),
        ('evidencia', O([
            ('transcricao_1893', 'página 85 do PDF do tomo 3: o rodapé «7 MATTH. XV, 25.» está nessa página; as chamadas 1 '
                                 'a 6 da página estão impressas grudadas às palavras («bon1», «vivre3», «endroit4», '
                                 '«miracles5», «ciel6»); depois de «ciel6» o texto da página vai até «…comme la Chananéenne '
                                 'qui se jeta à genoux aux pieds du Sauveur devant tout le monde» sem nenhum «7»; a página '
                                 '86 começa « ; comme Magdeleine… assemblée1» (numeração nova)'),
            ('imagem_1883', 'p. 181 do PDF do tomo 3: «…aux pieds du Sauveur devant tout le monde ; comme Madeleine…»; sem '
                            'chamada e sem rodapé na página'),
            ('o_que_se_sabe', 'a chamada estava na página 85 da transcrição, depois da chamada 6; o lugar exato não está '
                              'impresso'),
        ])),
        ('motivo', 'Sem algarismo impresso, o lugar só poderia ser escolhido pelo conteúdo (a Cananeia, Mt 15,25), o que a '
                   'regra da 1C3-02 não permite («não criar chamadas por proximidade temática»). A nota continua sem '
                   'chamada, preservada como nota de 1893 (V10). Exceção apresentada no relatório.'),
    ]),
]


def ler(c):
    with open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8') as f:
        return f.read()


def novo_texto(t, d):
    """põe a chamada da nota sem chamada no lugar decidido e renumera; devolve o texto novo"""
    assert t.count(d['antes']) == 1, '%s: trecho de antes não achado uma vez' % d['id']
    corpo, notas = separar(t)
    soltas = [n for n in notas if n['num'] is None and n['texto'] == d['nota']]
    assert len(soltas) == 1, '%s: nota sem chamada não achada' % d['id']
    assert '[^+]' not in corpo
    corpo = corpo.replace(d['antes'], d['depois'])
    soltas[0]['num'] = '+'
    return juntar(corpo, notas)


def trocas(c, a, b):
    """as trocas entre o texto de antes (a) e o de depois (b): por linha e, dentro de linhas trocadas uma a uma, por
    caractere; cada uma com posicao_antes e posicao_depois"""
    la, lb = a.splitlines(keepends=True), b.splitlines(keepends=True)
    oa = [0]
    for x in la:
        oa.append(oa[-1] + len(x))
    ob = [0]
    for x in lb:
        ob.append(ob[-1] + len(x))
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        if op == 'replace' and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                x, y = la[i1 + k], lb[j1 + k]
                for op2, p1, p2, q1, q2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
                    if op2 != 'equal':
                        # um número trocado aparece inteiro («10» → «11», não «0» → «1»)
                        while p1 > 0 and q1 > 0 and x[p1 - 1] == y[q1 - 1] and x[p1 - 1].isdigit():
                            p1, q1 = p1 - 1, q1 - 1
                        while p2 < len(x) and q2 < len(y) and x[p2] == y[q2] and x[p2].isdigit():
                            p2, q2 = p2 + 1, q2 + 1
                        out.append([oa[i1 + k] + p1, ob[j1 + k] + q1, x[p1:p2], y[q1:q2]])
        else:
            out.append([oa[i1], ob[j1], ''.join(la[i1:i2]), ''.join(lb[j1:j2])])
    return [O([('codigo', c), ('posicao_antes', pa), ('posicao_depois', pd), ('antes', x), ('depois', y)])
            for pa, pd, x, y in out]


def renumeracao(a, b):
    """{número antigo: número novo} das notas numeradas; a nota que ganhou chamada aparece como «sem chamada»"""
    _, na = separar(a)
    _, nb = separar(b)
    por_texto = {}
    for n in nb:
        por_texto.setdefault((n['origem'], n['texto']), []).append(n['num'])
    m = O()
    for n in na:
        novo = por_texto[(n['origem'], n['texto'])].pop(0)
        chave = n['num'] if n['num'] is not None else 'sem chamada'
        if chave != novo:
            m[chave] = novo
    return m


def montar(textos):
    itens, ren, por = [], O(), O()
    for d in DECISOES:
        if d['decisao'] != 'aplicar':
            continue
        c = d['sermao']
        a = textos[c]
        b = novo_texto(a, d)
        its = trocas(c, a, b)
        for k, x in enumerate(its, 1):
            x['id'] = '%s-%03d' % (d['id'], k)
            x.move_to_end('id', last=False)
        itens += its
        ren[c] = renumeracao(a, b)
        por[c] = b
    return itens, ren, por


def registro(itens, ren, head):
    return O([
        ('_leia', [
            'Tarefa 1C3-02: notas sem chamada e chamadas sem nota nos tomos 1 a 3. Gerado por '
            'ferramentas/homilias/vianney/chamadas_1c3.py aplicar.',
            'Partida: a lista de 14 sermões de COLACAO.md («Notas de rodapé com problema na transcrição»), feita na importação; '
            '«historico» diz onde cada caso foi resolvido. Os três restantes estão em «decisoes», com a evidência.',
            'Aplica-se só a chamada cujo lugar está impresso na transcrição de 1893 (o algarismo na página do rodapé com o '
            'mesmo número); sem isso, a nota fica sem chamada. A transcrição de 1893 é a fonte interna «transcricao-1893», '
            'fora do repositório; as páginas citadas são as do PDF dela.',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-02»): «itens» tem cada troca com '
            'posicao_antes e posicao_depois; desfeitas da última para a primeira, volta o texto de antes. As trocas de número '
            'de chamadas e notas são a renumeração (em «renumeracao»).',
        ]),
        ('tarefa', '1C3-02'),
        ('fase', 'conferência, decisão e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', 'Documento do responsável de 16/12/2026 («Vianney — Aprovação da V13, atualização documental e '
                        'execução da 1C3»), seção 5, 1C3-02; «Iniciar 1C3-02» (16/12/2026).'),
        ('historico', [O([('sermao', c), ('tomo', t), ('problema_na_importacao', p), ('situacao', s), ('registro', r)])
                       for c, t, p, s, r in HISTORICO]),
        ('decisoes', DECISOES),
        ('resumo', O([
            ('sermoes_do_inventario', len(HISTORICO)),
            ('resolvidos_antes', sum(1 for h in HISTORICO if h[4] and 'nesta tarefa' not in h[3])),
            ('aplicadas_aqui', [d['id'] for d in DECISOES if d['decisao'] == 'aplicar']),
            ('preservadas_sem_chamada', [d['id'] for d in DECISOES if d['decisao'] == 'preservar']),
            ('chamadas_sem_nota_restantes', 0),
            ('trocas', len(itens)),
        ])),
        ('renumeracao', ren),
        ('itens', itens),
    ])


def notas_iguais(a, b):
    _, na = separar(a)
    _, nb = separar(b)
    return Counter((n['origem'], n['texto']) for n in na) == Counter((n['origem'], n['texto']) for n in nb)


def catalogo_atualizado(cat, textos):
    for s in cat['sermoes']:
        c = s['codigo']
        if c not in textos:
            continue
        _, notas = separar(textos[c])
        s['notas'] = sum(1 for n in notas if n['num'] is not None)
        regs = s['revisao_1883']['registros']
        if NOME_REG not in regs:
            regs.append(NOME_REG)
    return cat


def simular():
    textos = {d['sermao']: ler(d['sermao']) for d in DECISOES}
    itens, ren, por = montar(textos)
    for x in itens:
        print('%s %s @%d: %r → %r' % (x['id'], x['codigo'], x['posicao_depois'], x['antes'][:70], x['depois'][:70]))
    for c, m in ren.items():
        print(c, 'renumeração:', dict(m))
    for c, b in por.items():
        assert camadas_1883.refazer_itens(textos[c], itens, c) == b, c
        assert camadas_1883.desfazer_itens(b, itens, c) == textos[c], c
        assert notas_iguais(textos[c], b), c
    print('simulação: %d trocas em %d sermões; refazer e desfazer conferem' % (len(itens), len(por)))
    return itens, ren, por, textos


def aplicar():
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'), object_pairs_hook=O)
    if any(c['id'] == CAMADA for c in ind['camadas']):
        print('ERRO a camada %s já existe' % CAMADA)
        return False
    itens, ren, por, _ = simular()
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in por.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(itens, ren, head), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-02: chamadas das notas de 1893 sem chamada de v19 e v36, postas no lugar '
                                        'impresso na transcrição de 1893; renumeração das notas seguintes')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = json.load(open(cp, encoding='utf-8'), object_pairs_hook=O)
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(catalogo_atualizado(cat, por), f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('aplicado: %s' % ', '.join(por))
    return True


def conferir():
    erros = []
    r = json.load(open(REG, encoding='utf-8'))
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'))
    ids = [c['id'] for c in ind['camadas']]
    if CAMADA not in ids:
        erros.append('camada %s ausente do índice' % CAMADA)
    aplicar_ = [d for d in DECISOES if d['decisao'] == 'aplicar']
    if [d['id'] for d in r['decisoes']] != [d['id'] for d in DECISOES]:
        erros.append('decisões do registro diferentes das da ferramenta')
    cat = {s['codigo']: s for s in json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']}
    for d in aplicar_:
        c = d['sermao']
        agora = ler(c)
        antes = camadas_1883.depois_de(c, ids[ids.index(CAMADA) - 1]) if CAMADA in ids else None
        depois = camadas_1883.depois_de(c, CAMADA)
        if antes is None or depois is None:
            erros.append('%s: as camadas não se desfazem' % c)
            continue
        if novo_texto(antes, d) != depois:
            erros.append('%s: o texto da camada não é o da decisão aplicada ao texto de antes' % c)
        its = [x for x in r['itens'] if x['codigo'] == c]
        if trocas(c, antes, depois) != [{k: v for k, v in x.items() if k != 'id'} for x in its]:
            erros.append('%s: trocas do registro diferentes das recalculadas' % c)
        if not notas_iguais(antes, depois):
            erros.append('%s: as notas (origem e texto) mudaram' % c)
        if dict(renumeracao(antes, depois)) != r['renumeracao'].get(c):
            erros.append('%s: renumeração diferente da do registro' % c)
        # o que muda: só a chamada nova, o algarismo solto (v19) e os números de chamadas e notas
        chamadas_novas = 0
        for x in its:
            de, para = x['antes'], x['depois']
            if re.fullmatch(r'\d+', de) and re.fullmatch(r'\d+', para):
                continue  # número de chamada ou de nota
            if re.fullmatch(r'(?: \d+)?', de) and re.fullmatch(r'\[\^\d+\]', para):
                chamadas_novas += 1  # chamada nova, no lugar do algarismo solto (v19) ou do retirado na 1B (v36)
                continue
            bloco = de or para
            if not (de and para) and (re.fullmatch(re.escape(d['nota']) + r'\n\n@nota \d+ (?:1883|1893|projeto)\n', bloco)
                                       or bloco == '\n@nota-sem-chamada 1893\n%s\n' % d['nota']):
                continue  # a nota sai do fim (sem chamada) e entra no lugar da sua chamada
            erros.append('%s: troca que não é de chamada ou número de nota: %r → %r' % (x['id'], de, para))
        if chamadas_novas != 1:
            erros.append('%s: %d chamadas novas (esperada 1)' % (c, chamadas_novas))
        if '@nota-sem-chamada' in agora.split(d['nota'])[0][-40:]:
            erros.append('%s: a nota continua sem chamada' % c)
        _, notas = separar(agora)
        if cat[c]['notas'] != sum(1 for n in notas if n['num'] is not None):
            erros.append('%s: «notas» do catálogo diferente do texto' % c)
        if NOME_REG not in cat[c]['revisao_1883']['registros']:
            erros.append('%s: registro ausente do catálogo' % c)
    for d in DECISOES:
        if d['decisao'] == 'preservar':
            if not re.search(r'^@nota-sem-chamada 1893\n%s$' % re.escape(d['nota']), ler(d['sermao']), re.M):
                erros.append('%s: a nota preservada não está sem chamada' % d['id'])
            if any(x['codigo'] == d['sermao'] for x in r['itens']):
                erros.append('%s: troca registrada num sermão preservado' % d['id'])
    # nos 85 sermões: as únicas notas sem chamada são as preservadas; nenhuma chamada sem nota
    for s in cat.values():
        corpo, notas = separar(ler(s['codigo']))
        chamadas = re.findall(r'\[\^([^\]]+)\]', corpo)
        nums = [n['num'] for n in notas if n['num'] is not None]
        if sorted(set(chamadas)) != sorted(nums) or len(set(chamadas)) != len(chamadas):
            erros.append('%s: chamadas e notas não correspondem' % s['codigo'])
        for n in notas:
            if n['num'] is None and not any(d['sermao'] == s['codigo'] and d['decisao'] == 'preservar' and
                                            d['nota'] == n['texto'] for d in DECISOES):
                erros.append('%s: nota sem chamada fora das preservadas' % s['codigo'])
    for e in erros:
        print('ERRO', e)
    print('1C3-02: %d trocas; aplicadas %s; preservadas %s | erros: %d' % (
        len(r['itens']), r['resumo']['aplicadas_aqui'], r['resumo']['preservadas_sem_chamada'], len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'simular':
        simular()
        sys.exit(0)
    if cmd == 'aplicar':
        sys.exit(0 if aplicar() else 1)
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    print(__doc__)
    sys.exit(2)
