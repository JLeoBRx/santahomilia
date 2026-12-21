"""Tarefa 1C3-08: correção final de v70 e encerramento documental da Etapa 1.

Um só caso, autorizado pelo responsável ao aprovar a Etapa 1 (19/12/2026): v70, §1, «Quelle bonté, M F., quelle» →
«Quelle bonté, M. F., quelle», a leitura de 1883 (p. 123 do PDF do tomo 4, vista na imagem). A forma anterior, da camada
de 1893 recebida, fica registrada como variante. O caso ficou fora da V13 porque o OCR 1 (a camada de texto do PDF) não lê
a linha da capitular ornada; a V13 não é reaberta. Nada mais muda: as notas, as chamadas, os parágrafos e os outros
sermões ficam como estão.

A aplicação é uma camada posterior à V13 (camadas_1883.py), depois da 1C3-06.

    python3 ferramentas/homilias/vianney/correcao_final_1c3.py simular    # mostra o que mudaria, sem gravar
    python3 ferramentas/homilias/vianney/correcao_final_1c3.py aplicar    # grava v70, registro, camada, catálogo
    python3 ferramentas/homilias/vianney/correcao_final_1c3.py conferir   # confere sermões, registro e camada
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
NOME_REG = 'revisao-1883/correcao-final-1c3.json'
REG = os.path.join(V, NOME_REG)
CAMADA = '1C3-08'
ANTERIOR = '1C3-06'
DATA = '2026-12-19'
AUTORIZACAO = ('Documento do responsável de 19/12/2026 («1C3-08 — Correção final de v70 e encerramento documental da Etapa 1»): '
               'a Etapa 1 foi avaliada e aprovada, condicionada a esta única correção pontual.')
# o caso autorizado, com a leitura vista na imagem de 1883 («|» marca o fim da linha impressa)
DECISOES = [O([
    ('id', 'C01'),
    ('sermao', 'v70'),
    ('tomo', 4),
    ('decisao', '1C3-08: correção pontual identificada no fechamento da Etapa 1'),
    ('bloco', '@paragrafo 1'),
    ('antes', ''),
    ('texto', 'Quelle bonté, M F., quelle'),
    ('depois', ' tendresse de la part de notre Dieu'),
    ('novo', 'Quelle bonté, M. F., quelle'),
    ('forma_anterior', 'M F.'),
    ('forma_adotada', 'M. F.'),
    ('pagina_1883_pdf', '123'),
    ('leitura_1883', 'Q[capitular ornada]UELLE bonté, M. F., quelle tendresse de la|'),
    ('evidencia', 'A imagem da p. 123 do PDF do tomo 4 mostra a primeira linha do sermão, depois da epígrafe: capitular '
                  'ornada «Q» e «UELLE bonté, M. F., quelle tendresse de la», com ponto depois de «M» e de «F». O texto '
                  'tinha «M F.», sem o ponto da abreviatura «M.». Muda só esse ponto; palavras, vírgulas e espaços ficam.'),
    ('motivo_fora_da_v13', 'O OCR 1 (a camada de texto do PDF, sobre a qual a V13 fez o levantamento de pontuação) não lê a '
                           'linha da capitular ornada: o trecho não teve com que ser comparado e o caso não entrou na V13. '
                           'Foi anotado na 1C2-03 para a V13, registrado na medida da 1C2-13 (v70-001, visto na imagem) e '
                           'listado no relatório consolidado da 1C3-07 como divergência não coberta por decisão.'),
])]
VARIANTES = [O([
    ('sermao', 'v70'),
    ('bloco', '@paragrafo 1'),
    ('forma_recebida', 'Quelle bonté, M F., quelle'),
    ('forma_adotada', 'Quelle bonté, M. F., quelle'),
    ('leitura_1883', 'Quelle bonté, M. F., quelle (p. 123 do PDF do tomo 4)'),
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
        if not re.search(r'^@paragrafo 1\n' + re.escape(d['antes'] + d['texto'] + d['depois']), textos[c], re.M):
            erros.append('%s: o caso não está no começo do %s' % (d['id'], d['bloco']))
    # «M F.» só em v70, uma vez, no corpus inteiro
    onde = [(c, t.count(' M F.')) for c, t in textos.items() if ' M F.' in t]
    if onde != [('v70', 1)]:
        erros.append('«M F.» no corpus: %s (esperado só v70, uma vez)' % onde)
    return erros


def resumo(itens, novos):
    return O([('casos', len(DECISOES)), ('vistos_na_imagem', sum(1 for d in DECISOES if d['pagina_1883_pdf'])),
              ('sermoes_alterados', len(novos)), ('trocas', len(itens))])


def registro(itens, novos, head):
    return O([
        ('_leia', [
            'Tarefa 1C3-08: correção final de v70 e encerramento documental da Etapa 1. Gerado por '
            'ferramentas/homilias/vianney/correcao_final_1c3.py aplicar.',
            'Um só caso, autorizado pelo responsável ao aprovar a Etapa 1, visto na imagem de 1883 («leitura_1883»: «|» marca '
            'o fim da linha impressa). «antes», «texto» e «depois» localizam o caso, uma vez só, no texto da 1C3-06.',
            '«variantes_1893»: a forma anterior, da camada de 1893 recebida, preservada como variante (como o «antes» dos '
            'registros de revisão: a leitura do texto de trabalho, quando trocada, fica como variante).',
            'A V13 não é reaberta: o caso ficou fora dela porque o OCR 1 não lê a linha da capitular («motivo_fora_da_v13»).',
            'Camada posterior à V13 (revisao-1883/camadas-posteriores.json, id «1C3-08», depois da «1C3-06»): «itens» tem a '
            'troca com posicao_antes e posicao_depois; desfeita, volta o texto da 1C3-06.',
        ]),
        ('tarefa', '1C3-08'),
        ('fase', 'conferência na imagem e aplicação'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('autorizacao', AUTORIZACAO),
        ('resumo', resumo(itens, novos)),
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
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for c, b in novos.items():
        with open(os.path.join(V, 'frances', c + '.txt'), 'w', encoding='utf-8') as f:
            f.write(b)
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(registro(itens, novos, head), f, ensure_ascii=False, indent=1)
        f.write('\n')
    ind['camadas'].append(O([('id', CAMADA), ('registro', NOME_REG), ('data', DATA),
                             ('tarefa', '1C3-08: correção final de v70 («M F.» → «M. F.», leitura de 1883)')]))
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
    if any(' M F.' in camadas_1883.depois_de(c, CAMADA) for c in todos()):
        erros.append('«M F.» continua no corpus depois da 1C3-08')
    for e in erros:
        print('ERRO', e)
    k = r['resumo']
    print('1C3-08: %d caso; %d troca em %d sermão (v70 «M F.» → «M. F.»); forma anterior em «variantes_1893» | erros: %d' % (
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
