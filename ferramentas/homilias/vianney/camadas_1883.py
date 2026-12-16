"""Camadas de mudanças nos sermões depois da aplicação da V13 (pontuação de 1883).

As conferências da V13 (pontuacao_1883.py), da auditoria do tomo 4 (auditoria_tomo4.py), da medida da 1C2-13
(medida_1883.py) e das chamadas da 1C2-11 (chamadas_1883.py) refazem ou desfazem trocas pela posição no arquivo.
Toda mudança posterior nos sermões (a linha @conferencia, as tarefas da 1C3) fica num registro próprio, listado em
ordem em revisao-1883/camadas-posteriores.json. Cada item do registro tem «codigo», «posicao_depois» (o começo do
trecho no texto depois daquela camada), «antes» e «depois». Desfazendo as camadas da última para a primeira, volta o
texto aplicado da V13, que essas conferências comparam com os seus registros.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
INDICE = os.path.join(V, 'revisao-1883', 'camadas-posteriores.json')


def camadas():
    """[(id, registro, itens)] na ordem em que foram feitas"""
    if not os.path.exists(INDICE):
        return []
    with open(INDICE, encoding='utf-8') as f:
        ind = json.load(f)
    out = []
    for c in ind['camadas']:
        with open(os.path.join(V, c['registro']), encoding='utf-8') as f:
            out.append((c['id'], c['registro'], json.load(f)['itens']))
    return out


def desfazer_itens(t, itens, cod):
    """desfaz as trocas de um registro num sermão, da última para a primeira; None se uma troca não estiver no lugar"""
    for x in sorted([x for x in itens if x['codigo'] == cod], key=lambda x: -x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['depois'])] != x['depois']:
            return None
        t = t[:p] + x['antes'] + t[p + len(x['depois']):]
    return t


def refazer_itens(t, itens, cod):
    """refaz as trocas de um registro num sermão, da primeira para a última; None se uma troca não estiver no lugar"""
    for x in sorted([x for x in itens if x['codigo'] == cod], key=lambda x: x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['antes'])] != x['antes']:
            return None
        t = t[:p] + x['depois'] + t[p + len(x['antes']):]
    return t


def ler(cod):
    with open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8') as f:
        return f.read()


def depois_de(cod, camada=None, t=None):
    """o texto do sermão logo depois da camada indicada (None: o texto aplicado da V13, antes de todas as camadas
    posteriores), desfazendo as camadas seguintes a partir do texto de agora; None se alguma não se desfizer"""
    t = ler(cod) if t is None else t
    lista = camadas()
    ids = [c[0] for c in lista]
    if camada is not None and camada not in ids:
        raise SystemExit('camada desconhecida: %s' % camada)
    corte = ids.index(camada) + 1 if camada is not None else 0
    for _, _, itens in reversed(lista[corte:]):
        t = desfazer_itens(t, itens, cod)
        if t is None:
            return None
    return t


def depois_da_v13(cod, t=None):
    return depois_de(cod, None, t)
