"""Tarefa 2-19: correção do texto francês de v04, §22, «!OO jours» → «100 jours», a leitura de 1883.

Um só caso, achado na revisão da tradução do v04 (tarefa 2-18, ciclo 9 da oficina) e autorizado pelo responsável em
23/12/2026 («Corrigir para 100»), depois do encerramento da Etapa 1. A imagem de 1883 (p. 102 do PDF do tomo 1) traz
«100 jours»: o «1» dessa fonte parece um «!», e «OO» são zeros. A forma anterior, da camada de 1893 recebida, fica
registrada como variante. Nenhum registro da Etapa 1 tratava desse ponto: a V13 conferiu a pontuação, e a 1C3-05 os
algarismos no lugar de letras, não sinais e letras no lugar de algarismos. Nada mais muda: as notas, as chamadas, os
parágrafos e os outros sermões ficam como estão.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-08.

    python3 ferramentas/homilias/vianney/correcao_pos_etapa1.py simular    # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/correcao_pos_etapa1.py aplicar    # grava v04, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/correcao_pos_etapa1.py conferir   # confere sermões, registro e camada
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
NOME_REG = 'revisao-1883/correcao-pos-etapa1.json'
REG = os.path.join(V, NOME_REG)
CAMADA = '2-19'
ANTERIOR = '1C3-08'
DATA = '2026-12-23'
AUTORIZACAO = ('«Corrigir para 100» (responsável, 23/12/2026), em resposta à pergunta «Corrijo «!OO jours» para '
               '«100 jours» no francês do v04 §22?», depois do relatório do fechamento do ciclo 9 da oficina (tarefa 2-18).')
# o caso autorizado, com a leitura vista na imagem de 1883 («|» marca o fim da linha impressa)
DECISOES = [O([
    ('id', 'C01'),
    ('sermao', 'v04'),
    ('tomo', 1),
    ('decisao', '2-19: correção pontual achada na revisão da tradução, depois do encerramento da Etapa 1'),
    ('bloco', '@paragrafo 22'),
    ('antes', 'en disant celles, de la sainte Vierge, il y a '),
    ('texto', '!OO jours'),
    ('depois', '[^7], ainsi que tant d’autres.'),
    ('novo', '100 jours'),
    ('forma_anterior', '!OO'),
    ('forma_adotada', '100'),
    ('pagina_1883_pdf', '102'),
    ('leitura_1883', '100 jours'),
    ('evidencia', 'A imagem da p. 102 do PDF do tomo 1 mostra, no parágrafo das indulgências das ladainhas, «200 jours» '
                  'para as do santo Nome de Jésus e «100 jours» para as da santa Virgem. O texto tinha «!OO jours»: o «1» '
                  'dessa fonte, lido «!», e a letra «O» por zero. Muda só o número; palavras, vírgulas e a chamada da nota '
                  '7 ficam. A nota 7 dá 300 dias, como a nota 6 dá 300 para os 200 do texto, e fica como está.'),
    ('motivo_fora_da_etapa1', 'Nenhuma tarefa da Etapa 1 tratava desse tipo de troca: a V13 conferiu a pontuação com o OCR '
                              '1, que também lê «400», e não registrou o «!» desse número; a 1C3-05 tratou dos algarismos '
                              'no lugar de letras, não do contrário. O caso foi achado na revisão da tradução do v04 (G-19 '
                              'e R-v04-29 da tarefa 2-18), com a imagem de 1883.'),
])]
VARIANTES = [O([
    ('sermao', 'v04'),
    ('bloco', '@paragrafo 22'),
    ('forma_recebida', 'il y a !OO jours'),
    ('forma_adotada', 'il y a 100 jours'),
    ('leitura_1883', 'il y a 100 jours (p. 102 do PDF do tomo 1)'),
    ('origem_da_forma_recebida', 'camada de 1893 recebida (o texto de trabalho, transcrição da edição de 1893); como não há '
                                 'digitalização da edição de 1893 (V1), não se afirma que ela imprima assim'),
    ('decisao', 'C01'),
])]


def textos_anteriores():
    """o texto de cada sermão logo depois da 1C3-06 (antes desta camada)"""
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
        if d['tomo'] != cat[c]['tomo'] or cat[c]['inedito']:
            erros.append('%s: tomo errado ou inédito' % d['id'])
        if lugar(textos[c], d) is None:
            erros.append('%s: trecho não achado uma vez no texto da %s' % (d['id'], ANTERIOR))
        if d['texto'].replace(d['forma_anterior'], d['forma_adotada']) != d['novo'] or d['texto'].count(d['forma_anterior']) != 1:
            erros.append('%s: a troca não é só «%s» → «%s»' % (d['id'], d['forma_anterior'], d['forma_adotada']))
        p = lugar(textos[c], d)
        if p is not None:
            ini = textos[c].rfind('\n@', 0, p) + 1
            if not textos[c].startswith(d['bloco'] + '\n', ini):
                erros.append('%s: o caso não está no %s' % (d['id'], d['bloco']))
    # «!OO» só em v04, uma vez, no corpus inteiro
    onde = [(c, t.count('!OO')) for c, t in textos.items() if '!OO' in t]
    if onde != [('v04', 1)]:
        erros.append('«!OO» no corpus: %s (esperado só v04, uma vez)' % onde)
    return erros


def resumo(itens, novos):
    return O([('casos', len(DECISOES)), ('vistos_na_imagem', sum(1 for d in DECISOES if d['pagina_1883_pdf'])),
              ('sermoes_alterados', len(novos)), ('trocas', len(itens))])


def contagem(textos, novos):
    """«palavras» do catálogo antes e depois, por sermão mudado (o relatório da Etapa 1 conta as de antes)"""
    return O((c, O([('antes', palavras(textos[c])), ('depois', palavras(b))])) for c, b in novos.items())


def registro(itens, novos, head, textos):
    return O([
        ('_leia', [
            'Tarefa 2-19: correção do texto francês de v04, §22, «!OO jours» → «100 jours», depois do encerramento da '
            'Etapa 1. Gerado por ferramentas/homilias/vianney/correcao_pos_etapa1.py aplicar.',
            'Um só caso, achado na revisão da tradução do v04 (tarefa 2-18) e autorizado pelo responsável, visto na imagem '
            'de 1883. «antes», «texto» e «depois» localizam o caso, uma vez só, no texto da 1C3-08.',
            '«variantes_1893»: a forma anterior, da camada de 1893 recebida, preservada como variante (como o «antes» dos '
            'registros de revisão: a leitura do texto de trabalho, quando trocada, fica como variante).',
            'A Etapa 1 não é reaberta: o caso não estava em nenhuma das suas tarefas («motivo_fora_da_etapa1»).',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «2-19», depois da «1C3-08»): «itens» tem a '
            'troca com posicao_antes e posicao_depois; desfeita, volta o texto da 1C3-08.',
            '«palavras»: a contagem do catálogo antes e depois da troca; o relatório consolidado da Etapa 1 '
            '(etapa1-consolidado.json) fica como estava no encerramento, com a contagem de antes.',
        ]),
        ('tarefa', '2-19'),
        ('fase', 'conferência na imagem e aplicação'),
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
                             ('tarefa', '2-19: correção de v04, §22 («!OO jours» → «100 jours», leitura de 1883), achada na revisão da tradução')]))
    with open(camadas_1883.INDICE, 'w', encoding='utf-8') as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)
        f.write('\n')
    cp = os.path.join(V, 'catalogo.json')
    cat = catalogo()
    for s in cat['sermoes']:
        if s['codigo'] in novos:
            if NOME_REG not in s['revisao_1883']['registros']:
                s['revisao_1883']['registros'].append(NOME_REG)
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
        regs = (cat[c].get('revisao_1883') or {}).get('registros', [])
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
    if any('!OO' in camadas_1883.depois_de(c, CAMADA) for c in todos()):
        erros.append('«!OO» continua no corpus depois da 2-19')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('2-19: %d caso; %d troca em %d sermão (v04 «!OO jours» → «100 jours»); forma anterior em «variantes_1893» | erros: %d' % (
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
