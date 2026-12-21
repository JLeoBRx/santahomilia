"""Cabeçalhos de 1883 no tomo 4 (Etapa 1C2, tarefa 1C2-10; decisão V4).

Lê revisao-1883/cabecalhos-tomo4.json (um item por sermão de 1883, v64–v79: as linhas
impressas em 1883, o cabeçalho recebido, o cabeçalho decidido e o motivo de cada mudança) e:

    python3 ferramentas/homilias/vianney/cabecalhos_1883.py conferir
        confere o arquivo com o texto: cada @cabecalho é o recebido (antes da aplicação)
        ou o decidido (depois); nada mais é olhado ou mudado.

    python3 ferramentas/homilias/vianney/cabecalhos_1883.py simular <pasta>
        grava em <pasta>/frances/ os 16 sermões com o cabeçalho decidido (sem tocar em frances/).

    python3 ferramentas/homilias/vianney/cabecalhos_1883.py aplicar
        troca, em frances/, só o bloco @cabecalho de cada sermão em que o decidido difere do
        recebido; só grava se todos os 16 conferirem; idempotente.

As chamadas de nota que houver numa linha do cabeçalho ficam onde estão.
"""
import json
import os
import re
import sys
from collections import OrderedDict

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
ARQ = os.path.join(V, 'revisao-1883', 'cabecalhos-tomo4.json')
CAB = re.compile(r'(?m)^@cabecalho\n((?:.+\n)+?)\n')


def ler():
    return json.load(open(ARQ, encoding='utf-8'), object_pairs_hook=OrderedDict)


def cabecalho(t):
    ms = list(CAB.finditer(t))
    assert len(ms) == 1, 'um só @cabecalho'
    return ms[0], ms[0].group(1).rstrip('\n').split('\n')


def novo_texto(t, linhas):
    m, _ = cabecalho(t)
    return t[:m.start(1)] + '\n'.join(linhas) + '\n' + t[m.end(1):]


def conferir(base=V):
    erros, estados = [], {}
    for it in ler()['itens']:
        t = open(os.path.join(base, 'frances', it['codigo'] + '.txt'), encoding='utf-8').read()
        _, atual = cabecalho(t)
        if atual == it['cabecalho_depois']:
            estados[it['codigo']] = 'decidido'
        elif atual == it['cabecalho_antes']:
            estados[it['codigo']] = 'recebido'
        else:
            erros.append('%s: cabeçalho não é o recebido nem o decidido: %r' % (it['codigo'], atual))
        if (it['cabecalho_antes'] == it['cabecalho_depois']) != (not it['mudancas']):
            erros.append('%s: mudanças registradas não batem com antes/depois' % it['codigo'])
        chamadas = lambda ls: re.findall(r'\[\^[^\]]+\]', '\n'.join(ls))
        if chamadas(it['cabecalho_antes']) != chamadas(it['cabecalho_depois']):
            erros.append('%s: chamadas de nota mudariam' % it['codigo'])
    return erros, estados


def gravar(destino):
    os.makedirs(os.path.join(destino, 'frances'), exist_ok=True)
    mudados = []
    for it in ler()['itens']:
        t = open(os.path.join(V, 'frances', it['codigo'] + '.txt'), encoding='utf-8').read()
        n = novo_texto(t, it['cabecalho_depois'])
        if n != t:
            mudados.append(it['codigo'])
        open(os.path.join(destino, 'frances', it['codigo'] + '.txt'), 'w', encoding='utf-8').write(n)
    return mudados


if __name__ == '__main__':
    acao = sys.argv[1] if len(sys.argv) > 1 else ''
    if acao == 'conferir':
        erros, est = conferir()
        for e in erros:
            print('ERRO', e)
        print('estado:', dict((k, v) for k, v in est.items()), '| erros:', len(erros))
        sys.exit(1 if erros else 0)
    elif acao == 'simular' and len(sys.argv) == 3:
        assert os.path.abspath(sys.argv[2]) != os.path.abspath(V)
        erros, _ = conferir()
        assert not erros, erros
        print('simulação em', sys.argv[2], '| sermões com cabeçalho mudado:', gravar(sys.argv[2]))
    elif acao == 'aplicar':
        erros, est = conferir()
        assert not erros, 'conferência falhou; nada aplicado: %s' % erros
        if all(v == 'decidido' for v in est.values()):
            print('já aplicado; nada mudou')
        else:
            print('aplicado | sermões com cabeçalho mudado:', gravar(V))
            erros, est = conferir()
            assert not erros and all(v == 'decidido' for v in est.values()), erros
    else:
        print(__doc__)
        sys.exit(2)
