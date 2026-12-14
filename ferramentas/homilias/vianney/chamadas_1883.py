"""1C2-11 — chamadas de nota do tomo 4 (v64–v79) conferidas com a edição de 1883.

O registro da conferência é revisao-1883/chamadas-tomo4.json: as 32 chamadas impressas
em 1883 (cada uma vista na imagem), as notas sem chamada, os vestígios procurados no
texto de trabalho e as decisões propostas. Nesta fase nada é aplicado aos sermões.

    python3 ferramentas/homilias/vianney/chamadas_1883.py conferir
    python3 ferramentas/homilias/vianney/chamadas_1883.py simular PASTA

conferir  confere o registro com frances/: cada chamada de 1883 no ponto descrito
          («trecho_no_texto» uma só vez no corpo do sermão), cada nota sem chamada com o
          texto registrado, cada decisão ainda aplicável (o trecho «antes» uma só vez) e as
          contagens do resumo; sai com erro se algo não bater.
simular   aplica as decisões a cópias dos sermões em PASTA (os arquivos de frances/ não
          mudam), renumera as notas na ordem das chamadas e verifica o resultado: fora das
          chamadas e dos algarismos que eram vestígio delas, o corpo fica igual; as notas
          ficam com o mesmo texto; nenhuma nota sem chamada nos sermões decididos; chamadas
          e notas numeradas de 1 a n. Grava PASTA/simulacao-chamadas.json.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notas_origem import separar, juntar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
REG = os.path.join(V, 'revisao-1883', 'chamadas-tomo4.json')
CHAMADA = re.compile(r'\[\^[^\]]+\]')
NOVA = 'NOVA'


def ler(cod):
    with open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8') as f:
        return f.read()


def registro():
    with open(REG, encoding='utf-8') as f:
        return json.load(f)


def conferir():
    r = registro()
    erros = []
    corpos = {}

    def corpo(s):
        if s not in corpos:
            corpos[s] = separar(ler(s))
        return corpos[s]

    for c in r['chamadas_1883']:
        b, _ = corpo(c['sermao'])
        n = b.count(c['trecho_no_texto'])
        if n != 1:
            erros.append('%s: «%s» aparece %d vezes' % (c['id'], c['trecho_no_texto'], n))
    for ns in r['notas_sem_chamada']:
        _, notas = corpo(ns['sermao'])
        soltas = [x for x in notas if x['num'] is None]
        if len(soltas) != 1 or soltas[0]['texto'] != ns['texto']:
            erros.append('%s: a nota sem chamada não é a registrada' % ns['id'])
        b, _ = corpo(ns['sermao'])
        if b.count(ns['vestigio']['trecho']) != 1:
            erros.append('%s: vestígio «%s» não aparece uma vez' % (ns['id'], ns['vestigio']['trecho']))
    for d in r['decisoes']:
        b, notas = corpo(d['sermao'])
        for antes, _ in d.get('trocas', []):
            if b.count(antes) != 1:
                erros.append('%s: «%s» aparece %d vezes' % (d['id'], antes, b.count(antes)))
    res = r['resumo']
    k = res['chamadas_1883']
    if len(r['chamadas_1883']) != k['total']:
        erros.append('resumo: %d chamadas de 1883 no registro, %d no resumo' % (len(r['chamadas_1883']), k['total']))
    sit = {}
    for c in r['chamadas_1883']:
        sit[c['situacao_curta']] = sit.get(c['situacao_curta'], 0) + 1
    if sit != k['por_situacao']:
        erros.append('resumo: situações %r != %r' % (sit, k['por_situacao']))
    alteram = [d for d in r['decisoes'] if d.get('trocas')]
    if len(alteram) != res['decisoes']['que_alteram_o_texto']:
        erros.append('resumo: %d decisões que alteram o texto, %d no resumo' % (len(alteram), res['decisoes']['que_alteram_o_texto']))
    for e in erros:
        print('ERRO', e)
    print('chamadas de 1883: %d; notas sem chamada: %d; decisões: %d (%d alteram o texto) | erros: %d' % (
        len(r['chamadas_1883']), len(r['notas_sem_chamada']), len(r['decisoes']), len(alteram), len(erros)))
    return not erros


def simular(pasta):
    r = registro()
    por_sermao = {}
    for d in r['decisoes']:
        if d.get('trocas'):
            por_sermao.setdefault(d['sermao'], []).append(d)
    os.makedirs(pasta, exist_ok=True)
    erros = []
    resumo = {}
    for s in sorted(por_sermao):
        t = ler(s)
        corpo, notas = separar(t)
        antigo = corpo
        vestigios = []
        for d in por_sermao[s]:
            for antes, depois in d['trocas']:
                assert corpo.count(antes) == 1, (d['id'], antes)
                corpo = corpo.replace(antes, depois)
            if d['tipo'] == 'chamada no vestígio':
                soltas = [x for x in notas if x['num'] is None]
                assert len(soltas) == 1, (s, 'notas sem chamada', len(soltas))
                soltas[0]['num'] = NOVA
                vestigios.append(d['vestigio'])
        textos_antes = sorted(x['texto'] for x in notas)
        ordem = []
        for m in CHAMADA.finditer(corpo):
            k = m.group(0)[2:-1]
            if k not in ordem:
                ordem.append(k)
        mapa = {('sem chamada' if k == NOVA else k): str(i) for i, k in enumerate(ordem, 1)}
        novo = juntar(corpo, notas)
        with open(os.path.join(pasta, s + '.txt'), 'w', encoding='utf-8') as f:
            f.write(novo)
        # verificações
        c2, n2 = separar(novo)
        if sorted(x['texto'] for x in n2) != textos_antes:
            erros.append('%s: o texto das notas mudou' % s)
        if any(x['num'] is None for x in n2):
            erros.append('%s: ainda há nota sem chamada' % s)
        nums = [m.group(0)[2:-1] for m in CHAMADA.finditer(c2)]
        if nums != [str(i) for i in range(1, len(nums) + 1)] or [x['num'] for x in n2] != nums:
            erros.append('%s: chamadas e notas não numeradas de 1 a n' % s)
        a = CHAMADA.sub('', antigo)
        for v in vestigios:
            a = a.replace(v['trecho'], v['sem_o_algarismo'])
        if CHAMADA.sub('', c2) != a:
            erros.append('%s: o corpo mudou fora das chamadas e dos vestígios' % s)
        # renumeração: número antigo (ou «sem chamada») -> número novo, pela ordem das chamadas
        resumo[s] = {
            'notas_numeradas_antes': sum(1 for x in separar(t)[1] if x['num'] is not None),
            'notas_numeradas_depois': len(n2),
            'renumeracao': {k: v for k, v in mapa.items() if k != v},
        }
        for d in por_sermao[s]:
            if d.get('nota_texto_inicio'):
                if c2.count(d['depois_no_texto']) != 1:
                    erros.append('%s: «%s» não está uma vez no resultado' % (d['id'], d['depois_no_texto']))
                    continue
                i = c2.find(d['depois_no_texto'])
                num = CHAMADA.search(c2, i).group(0)[2:-1]
                nota = next(x for x in n2 if x['num'] == num)
                if not nota['texto'].startswith(d['nota_texto_inicio']):
                    erros.append('%s: a chamada nova não é a da nota esperada' % d['id'])
                resumo[s].setdefault('chamadas', {})[d['id']] = '[^%s] em «%s»' % (num, d['depois_no_texto'])
    with open(os.path.join(pasta, 'simulacao-chamadas.json'), 'w', encoding='utf-8') as f:
        json.dump({'sermoes': resumo, 'erros': erros}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    for e in erros:
        print('ERRO', e)
    print('sermões simulados: %s | erros: %d' % (', '.join(sorted(resumo)), len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    if cmd == 'simular' and len(sys.argv) == 3:
        sys.exit(0 if simular(sys.argv[2]) else 1)
    print(__doc__)
    sys.exit(2)
