"""Tarefa 3-04: correção do texto francês de v80, epígrafe, «conse-quetur» → «consequetur» (hífen de corte de linha).

Um só caso, achado na prévia do site (tarefa 3-03) e autorizado pelo responsável em 23/12/2026 («Corrigir hífen v80»),
depois da publicação. v80 é inédito da edição de 1893 (não está na de 1883): não há imagem de 1883 para conferir (V1).
A V19 registrou o hífen como resto do corte de linha da transcrição («CONSE-/QUETUR») e o manteve por falta de imagem
(V16); a palavra é «consequetur» (Pr 28,13 na Vulgata). A forma anterior fica registrada como variante. Nada mais muda:
o «ascondit» da mesma epígrafe, os outros 23 hífens dos inéditos (1C3-04), as notas, as chamadas e os outros sermões
ficam como estão.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 2-19.

    python3 ferramentas/homilias/vianney/correcao_hifen_v80.py simular    # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/correcao_hifen_v80.py aplicar    # grava v80, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/correcao_hifen_v80.py conferir   # confere sermões, registro e camada
"""
import json
import os
import re
import subprocess
import sys
from collections import OrderedDict as O

sys.path.insert(0, os.path.dirname(__file__))
import camadas_1883  # noqa: E402
from divergencias_1c3 import ler, catalogo, todos, palavras, lugar, novo_texto, chamadas  # noqa: E402
from notas_origem import separar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
NOME_REG = 'revisao-1883/correcao-hifen-v80.json'
REG = os.path.join(V, NOME_REG)
CAMADA = '3-04'
ANTERIOR = '2-19'
DATA = '2026-12-23'
AUTORIZACAO = ('«Corrigir hífen v80» (responsável, 23/12/2026), em resposta à pergunta «Autoriza corrigir o hífen '
               '«conse-quetur» no v80, no francês e na tradução?», depois da publicação dos sermões no site (3-03).')
DECISOES = [O([
    ('id', 'C01'),
    ('sermao', 'v80'),
    ('tomo', 4),
    ('decisao', '3-04: correção pontual achada na prévia do site, depois da publicação'),
    ('bloco', '@epigrafe'),
    ('antes', 'qui autem confessus fuerit et reliquerit ea, misericordiam '),
    ('texto', 'conse-quetur'),
    ('depois', '.'),
    ('novo', 'consequetur'),
    ('forma_anterior', 'conse-quetur'),
    ('forma_adotada', 'consequetur'),
    ('pagina_1883_pdf', None),
    ('leitura_1883', None),
    ('evidencia', 'O hífen é o do corte de linha da transcrição: no texto de trabalho, a epígrafe estava partida no '
                  '@cabecalho em «CONSE-/QUETUR» (V19, «formacao_do_bloco»). A palavra é «consequetur» (Pr 28,13 na '
                  'Vulgata). Muda só o hífen; o «ascondit» e a pontuação da epígrafe ficam como a transcrição dá (V19).'),
    ('motivo_fora_da_etapa1', 'A V19 e a 1C3-04 (V16) mantiveram o hífen por falta de imagem de 1883 para os inéditos (V1), à '
                              'espera de uma digitalização da edição de 1893. O responsável autorizou a correção deste caso '
                              'só, sem essa imagem; os outros 23 hífens dos inéditos ficam como estão.'),
])]
VARIANTES = [O([
    ('sermao', 'v80'),
    ('bloco', '@epigrafe'),
    ('forma_recebida', 'misericordiam conse-quetur'),
    ('forma_adotada', 'misericordiam consequetur'),
    ('leitura_1883', None),
    ('origem_da_forma_recebida', 'camada de 1893 recebida (o texto de trabalho, transcrição da edição de 1893, com o corte de '
                                 'linha «CONSE-/QUETUR»); como não há digitalização da edição de 1893 (V1), não se afirma que '
                                 'ela imprima assim'),
    ('decisao', 'C01'),
])]


def textos_anteriores():
    """o texto de cada sermão logo depois da 2-19 (antes desta camada)"""
    ids = [c[0] for c in camadas_1883.camadas()]
    return {c: (camadas_1883.depois_de(c, ANTERIOR) if CAMADA in ids else ler(c)) for c in todos()}


def montar(textos):
    itens, novos = [], O()
    for d in DECISOES:
        c = d['sermao']
        a = textos[c]
        b, its = novo_texto(c, a, [d])
        assert separar(a)[1] == separar(b)[1], '%s: notas mudaram' % c
        assert chamadas(a) == chamadas(b), '%s: chamadas mudaram' % c
        assert re.findall(r'(?m)^@.*$', a) == re.findall(r'(?m)^@.*$', b), '%s: cabeçalhos mudaram' % c
        for i, x in enumerate(its, 1):
            x['id'] = '%s-c%03d' % (c, i)
            x.move_to_end('id', last=False)
        itens += its
        novos[c] = b
    return itens, novos


def checar(textos):
    erros = []
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    for d in DECISOES:
        c = d['sermao']
        if d['tomo'] != cat[c]['tomo'] or not cat[c]['inedito']:
            erros.append('%s: tomo errado ou não inédito' % d['id'])
        if lugar(textos[c], d) is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
        if d['texto'].replace(d['forma_anterior'], d['forma_adotada']) != d['novo'] or d['texto'].count(d['forma_anterior']) != 1:
            erros.append('%s: a troca não é só «%s» → «%s»' % (d['id'], d['forma_anterior'], d['forma_adotada']))
        p = lugar(textos[c], d)
        if p is not None:
            ini = textos[c].rfind('\n@', 0, p) + 1
            if not textos[c].startswith(d['bloco'] + '\n', ini):
                erros.append('%s: o caso não está no %s' % (d['id'], d['bloco']))
    # «conse-quetur» só em v80, uma vez, no corpus inteiro
    onde = [(c, t.count('conse-quetur')) for c, t in textos.items() if 'conse-quetur' in t]
    if onde != [('v80', 1)]:
        erros.append('«conse-quetur» no corpus: %s (esperado só v80, uma vez)' % onde)
    return erros


def resumo(itens, novos):
    return O([('casos', len(DECISOES)), ('vistos_na_imagem', sum(1 for d in DECISOES if d['pagina_1883_pdf'])),
              ('sermoes_alterados', len(novos)), ('trocas', len(itens))])


def contagem(textos, novos):
    """«palavras» do catálogo antes e depois, por sermão mudado"""
    return O((c, O([('antes', palavras(textos[c])), ('depois', palavras(b))])) for c, b in novos.items())


def registro(itens, novos, head, textos):
    return O([
        ('_leia', [
            'Tarefa 3-04: correção do texto francês de v80, epígrafe, «conse-quetur» → «consequetur» (hífen de corte de linha), '
            'depois da publicação dos sermões no site. Gerado por ferramentas/homilias/vianney/correcao_hifen_v80.py aplicar.',
            'Um só caso, achado na prévia do site (tarefa 3-03) e autorizado pelo responsável. v80 é inédito da edição de 1893: '
            'não há imagem de 1883 («pagina_1883_pdf» e «leitura_1883» nulos). «antes», «texto» e «depois» localizam o caso, '
            'uma vez só, no texto da 2-19.',
            '«variantes_1893»: a forma anterior, da camada de 1893 recebida, preservada como variante.',
            'A Etapa 1 não é reaberta: a V19 e a 1C3-04 mantiveram o hífen por falta de imagem; o responsável autorizou a '
            'correção deste caso só («motivo_fora_da_etapa1»).',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «3-04», depois da «2-19»): «itens» tem a troca '
            'com posicao_antes e posicao_depois; desfeita, volta o texto da 2-19.',
        ]),
        ('tarefa', '3-04'),
        ('fase', 'aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', AUTORIZACAO),
        ('resumo', resumo(itens, novos)),
        ('palavras', contagem(textos, novos)),
        ('decisoes', DECISOES),
        ('variantes_1893', VARIANTES),
        ('itens', itens),
    ])


def simular():
    textos = textos_anteriores()
    erros = checar(textos)
    for e in erros:
        print('ERRO', e)
    if erros:
        raise SystemExit(1)
    itens, novos = montar(textos)
    for c, b in novos.items():
        assert camadas_1883.refazer_itens(textos[c], itens, c) == b, c
        assert camadas_1883.desfazer_itens(b, itens, c) == textos[c], c
    print('simulação: %d caso; %d troca em %d sermão; refazer e desfazer conferem' % (len(DECISOES), len(itens), len(novos)))
    for x in itens:
        print('  %s %s: «%s» → «%s» na posição %d' % (x['id'], x['decisao'], x['antes'], x['depois'], x['posicao_antes']))
    return itens, novos


def aplicar():
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'), object_pairs_hook=O)
    if any(c['id'] == CAMADA for c in ind['camadas']):
        print('ERRO a camada %s já existe' % CAMADA)
        return False
    if ind['camadas'][-1]['id'] != ANTERIOR:
        print('ERRO a última camada não é a %s' % ANTERIOR)
        return False
    itens, novos = simular()
    textos = textos_anteriores()
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(itens, novos, head, textos), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '3-04: correção de v80, epígrafe («conse-quetur» → «consequetur», hífen de corte de linha), achada na prévia do site')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        if s['codigo'] in novos:
            # inédito: sem revisao_1883 (V1); a correção posterior fica em «correcoes_posteriores»
            regs = s.setdefault('correcoes_posteriores', [])
            if NOME_REG not in regs:
                regs.append(NOME_REG)
            s['palavras'] = palavras(novos[s['codigo']])
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('aplicado: %d sermão' % len(novos))
    return True


def conferir():
    erros = []
    r = json.load(open(REG, encoding='utf-8'), object_pairs_hook=O)
    ind = json.load(open(camadas_1883.INDICE, encoding='utf-8'))
    ids = [c['id'] for c in ind['camadas']]
    if CAMADA not in ids or ids.index(CAMADA) != ids.index(ANTERIOR) + 1:
        print('ERRO camada %s ausente do índice ou fora do lugar (logo depois da %s)' % (CAMADA, ANTERIOR))
        return False
    if json.loads(json.dumps(DECISOES)) != json.loads(json.dumps(r['decisoes'])):
        erros.append('decisão do registro diferente da autorizada')
    if json.loads(json.dumps(VARIANTES)) != json.loads(json.dumps(r['variantes_1893'])):
        erros.append('variante de 1893 do registro diferente da registrada na ferramenta')
    antes = textos_anteriores()
    erros += ['%s: as camadas não se desfazem' % c for c, t in antes.items() if t is None]
    if not erros:
        erros += checar(antes)
    if erros:
        for e in erros:
            print('ERRO', e)
        return False
    itens, novos = montar(antes)
    cat = {s['codigo']: s for s in catalogo()['sermoes']}
    if json.loads(json.dumps(itens)) != json.loads(json.dumps(r['itens'])):
        erros.append('troca do registro diferente da recalculada')
    if json.loads(json.dumps(resumo(itens, novos))) != json.loads(json.dumps(r['resumo'])):
        erros.append('resumo do registro diferente do recalculado')
    if json.loads(json.dumps(contagem(antes, novos))) != json.loads(json.dumps(r['palavras'])):
        erros.append('contagem de palavras do registro diferente da recalculada')
    for c in todos():
        depois = camadas_1883.depois_de(c, CAMADA)
        if depois is None:
            erros.append('%s: as camadas não se desfazem' % c)
            continue
        regs = (cat[c].get('revisao_1883') or {}).get('registros', []) + cat[c].get('correcoes_posteriores', [])
        if c in novos:
            if novos[c] != depois:
                erros.append('%s: o texto da camada não é o da decisão aplicada ao texto da %s' % (c, ANTERIOR))
            if NOME_REG not in regs:
                erros.append('%s: registro ausente do catálogo' % c)
        elif depois != antes[c] or NOME_REG in regs:
            erros.append('%s: sermão sem decisão de mudança mudou nesta camada' % c)
        if cat[c]['palavras'] != palavras(ler(c)):
            erros.append('%s: «palavras» do catálogo (%d) diferente do texto (%d)' % (c, cat[c]['palavras'], palavras(ler(c))))
    for d in DECISOES:
        depois = camadas_1883.depois_de(d['sermao'], CAMADA)
        if lugar(depois, d, d['novo']) is None:
            erros.append('%s: «%s» não está no texto, no lugar' % (d['id'], d['novo']))
        if d['texto'] in depois:
            erros.append('%s: a forma anterior «%s» continua no texto' % (d['id'], d['texto']))
    if any('conse-quetur' in camadas_1883.depois_de(c, CAMADA) for c in todos()):
        erros.append('«conse-quetur» continua no corpus depois da 3-04')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('3-04: %d caso; %d troca em %d sermão (v80 «conse-quetur» → «consequetur»); forma anterior em «variantes_1893» | erros: %d' % (
        k['casos'], k['trocas'], k['sermoes_alterados'], len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'simular':
        simular()
    elif cmd == 'aplicar':
        sys.exit(0 if aplicar() else 1)
    elif cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    else:
        print(__doc__)
        sys.exit(2)
