"""1C2-11 — chamadas de nota do tomo 4 (v64–v79) conferidas com a edição de 1883.

O registro da conferência é revisao-1883/chamadas-tomo4.json: as 32 chamadas impressas
em 1883 (cada uma vista na imagem), as notas sem chamada, os vestígios procurados no
texto de trabalho e as decisões propostas. Nesta fase nada é aplicado aos sermões.

    python3 ferramentas/homilias/vianney/chamadas_1883.py conferir
    python3 ferramentas/homilias/vianney/chamadas_1883.py simular PASTA
    python3 ferramentas/homilias/vianney/chamadas_1883.py aplicar

conferir  confere o registro com frances/ (sem as trocas da V13, pontuação aplicada depois da 1C2-11 e
          conferida em pontuacao_1883.py): cada chamada de 1883 no ponto descrito
          («trecho_no_texto» uma só vez no corpo do sermão), cada nota sem chamada com o
          texto registrado, cada decisão ainda aplicável (o trecho «antes» uma só vez) e as
          contagens do resumo; sai com erro se algo não bater.
simular   aplica as decisões a cópias dos sermões em PASTA (os arquivos de frances/ não
          mudam), renumera as notas na ordem das chamadas e verifica o resultado: fora das
          chamadas e dos algarismos que eram vestígio delas, o corpo fica igual; as notas
          ficam com o mesmo texto; nenhuma nota sem chamada nos sermões decididos; chamadas
          e notas numeradas de 1 a n. Grava PASTA/simulacao-chamadas.json.
aplicar   faz o mesmo que simular, com as mesmas verificações, nos arquivos de frances/
          (autorização própria do responsável) e grava revisao-1883/registro-chamadas-tomo4.json
          (cada troca com o trecho antes e depois, já com o número final da chamada, e a
          renumeração das notas de cada sermão). Depois de aplicada, «aplicar» não muda nada
          e «conferir» confere o estado aplicado.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notas_origem import separar, juntar  # noqa: E402
import camadas_1883  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
REG = os.path.join(V, 'revisao-1883', 'chamadas-tomo4.json')
APLIC = os.path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json')
CHAMADA = re.compile(r'\[\^[^\]]+\]')
NOVA = 'NOVA'


def ler(cod):
    with open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8') as f:
        return f.read()


def ler_sem_v13(cod):
    """o sermão revisto pela 1C2, sem as trocas da V13 (pontuação aplicada depois, revisao-1883/pontuacao-aplicacao-tomo4.json),
    desfeitas pela posição registrada; a V13 confere-se em pontuacao_1883.py conferir (só pontuação, chamadas iguais)"""
    t = ler(cod)
    f = os.path.join(V, 'revisao-1883', 'pontuacao-aplicacao-tomo4.json')
    if not os.path.exists(f):
        return t
    t = camadas_1883.depois_da_v13(cod, t)  # sem as camadas posteriores à V13
    if t is None:
        raise SystemExit('%s: as camadas posteriores à V13 não se desfazem' % cod)
    with open(f, encoding='utf-8') as g:
        its = [x for x in json.load(g)['itens'] if x['codigo'] == cod]
    for x in sorted(its, key=lambda x: -x['posicao_depois']):
        p = x['posicao_depois']
        if t[p:p + len(x['depois'])] != x['depois']:
            raise SystemExit('%s: as trocas da V13 não se desfazem (%s)' % (cod, x['id']))
        t = t[:p] + x['antes'] + t[p + len(x['depois']):]
    return t


def registro():
    with open(REG, encoding='utf-8') as f:
        return json.load(f)


def conferir():
    r = registro()
    ap = aplicado()
    erros = []
    corpos = {}

    def corpo(s):
        if s not in corpos:
            corpos[s] = separar(ler_sem_v13(s))
        return corpos[s]

    def sem_num(s, x):
        # depois da aplicação, nos sermões renumerados o número da chamada não conta
        return re.sub(r'\[\^\d+\]', '[^#]', x) if ap and s in ap['renumeracao'] else x

    def atual(s, trecho):
        # o trecho registrado na conferência, com as trocas aplicadas depois
        for a in (ap['alteracoes'] if ap else []):
            if a['sermao'] == s and a['antes'] in trecho:
                trecho = trecho.replace(a['antes'], a['depois'])
        return trecho

    for c in r['chamadas_1883']:
        b, _ = corpo(c['sermao'])
        n = sem_num(c['sermao'], b).count(sem_num(c['sermao'], atual(c['sermao'], c['trecho_no_texto'])))
        if n != 1:
            erros.append('%s: «%s» aparece %d vezes' % (c['id'], c['trecho_no_texto'], n))
    for ns in r['notas_sem_chamada']:
        b, notas = corpo(ns['sermao'])
        if ap:
            # aplicada: a nota tem número e chamada; o vestígio saiu
            if sum(1 for x in notas if x['texto'] == ns['texto'] and x['num'] is not None) != 1:
                erros.append('%s: a nota não está numerada uma vez' % ns['id'])
            if ns['vestigio']['trecho'] in b:
                erros.append('%s: o vestígio «%s» continua no corpo' % (ns['id'], ns['vestigio']['trecho']))
            continue
        soltas = [x for x in notas if x['num'] is None]
        if len(soltas) != 1 or soltas[0]['texto'] != ns['texto']:
            erros.append('%s: a nota sem chamada não é a registrada' % ns['id'])
        if b.count(ns['vestigio']['trecho']) != 1:
            erros.append('%s: vestígio «%s» não aparece uma vez' % (ns['id'], ns['vestigio']['trecho']))
    if ap:
        erros += conferir_aplicacao(ap, ler_sem_v13)
    else:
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
    print('%schamadas de 1883: %d; notas sem chamada: %d; decisões: %d (%d alteram o texto) | erros: %d' % (
        'aplicada; ' if ap else '', len(r['chamadas_1883']), len(r['notas_sem_chamada']), len(r['decisoes']), len(alteram), len(erros)))
    return not erros


def montar():
    """Aplica as decisões em memória; devolve {sermão: texto novo}, o resumo, as trocas e os erros."""
    r = registro()
    por_sermao = {}
    for d in r['decisoes']:
        if d.get('trocas'):
            por_sermao.setdefault(d['sermao'], []).append(d)
    erros = []
    resumo = {}
    textos = {}
    trocas = []
    for s in sorted(por_sermao):
        t = ler(s)
        corpo, notas = separar(t)
        antigo = corpo
        vestigios = []
        feitas = []
        for d in por_sermao[s]:
            for antes, depois in d['trocas']:
                assert corpo.count(antes) == 1, (d['id'], antes)
                corpo = corpo.replace(antes, depois)
                feitas.append((d, antes, depois))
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
        novo_num = {k: str(i) for i, k in enumerate(ordem, 1)}
        mapa = {('sem chamada' if k == NOVA else k): v for k, v in novo_num.items()}
        novo = juntar(corpo, notas)
        textos[s] = novo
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
        for d, antes, depois in feitas:
            final = CHAMADA.sub(lambda m: '[^%s]' % novo_num[m.group(0)[2:-1]], depois)
            if c2.count(final) != 1:
                erros.append('%s: «%s» não está uma vez no resultado' % (d['id'], final))
            trocas.append((d, antes, final))
    return textos, resumo, trocas, erros


def simular(pasta):
    textos, resumo, _, erros = montar()
    os.makedirs(pasta, exist_ok=True)
    for s, novo in textos.items():
        with open(os.path.join(pasta, s + '.txt'), 'w', encoding='utf-8') as f:
            f.write(novo)
    with open(os.path.join(pasta, 'simulacao-chamadas.json'), 'w', encoding='utf-8') as f:
        json.dump({'sermoes': resumo, 'erros': erros}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    for e in erros:
        print('ERRO', e)
    print('sermões simulados: %s | erros: %d' % (', '.join(sorted(resumo)), len(erros)))
    return not erros


def aplicado():
    if not os.path.exists(APLIC):
        return None
    with open(APLIC, encoding='utf-8') as f:
        return json.load(f)


def aplicar():
    if aplicado():
        erros = conferir_aplicacao(aplicado())
        print('1C2-11 já aplicada; nada muda | erros: %d' % len(erros))
        return not erros
    textos, resumo, trocas, erros = montar()
    for e in erros:
        print('ERRO', e)
    if erros:
        print('nada aplicado')
        return False
    for s, novo in textos.items():
        with open(os.path.join(V, 'frances', s + '.txt'), 'w', encoding='utf-8') as f:
            f.write(novo)
    reg = {
        '_leia': 'Aplicação da 1C2-11 (chamadas de nota do tomo 4), por autorização própria do responsável, '
                 'com as decisões de chamadas-tomo4.json que alteram o texto. Cada troca tem o trecho do corpo antes '
                 '(com os números de chamada de então) e depois (com o número final). As notas não mudam de texto; '
                 'só a numeração, na ordem das chamadas (renumeracao: número antigo ou «sem chamada» -> número novo).',
        'tomo': 4,
        'tarefa': '1C2-11',
        'fase': 'aplicação',
        'data': '2026-12-14',
        'ponto_de_partida': 'bbc82c5',
        'alteracoes': [
            {'id': d['id'], 'sermao': d['sermao'], 'bloco': d['bloco'], 'tipo': d['tipo'], 'antes': antes, 'depois': final}
            for d, antes, final in trocas
        ],
        'renumeracao': {s: v['renumeracao'] for s, v in resumo.items()},
        'chamadas_decididas': {s: v.get('chamadas', {}) for s, v in resumo.items()},
        'notas_numeradas': {s: [v['notas_numeradas_antes'], v['notas_numeradas_depois']] for s, v in resumo.items()},
    }
    with open(APLIC, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('aplicada: %s (%d trocas) | erros: 0' % (', '.join(sorted(textos)), len(trocas)))
    return True


def conferir_aplicacao(ap, ler=ler):
    """Depois da aplicação: cada trecho «depois» uma vez no corpo, nenhum «antes» restante, nenhuma nota sem chamada."""
    erros = []
    for a in ap['alteracoes']:
        b, _ = separar(ler(a['sermao']))
        if b.count(a['depois']) != 1:
            erros.append('%s: «%s» não está uma vez no corpo' % (a['id'], a['depois']))
        if a['antes'] != a['depois'] and a['antes'] in b and a['antes'] not in a['depois']:
            erros.append('%s: «%s» continua no corpo' % (a['id'], a['antes']))
    for s in ap['renumeracao']:
        b, notas = separar(ler(s))
        if any(x['num'] is None for x in notas):
            erros.append('%s: nota sem chamada' % s)
        nums = [m.group(0)[2:-1] for m in CHAMADA.finditer(b)]
        if nums != [str(i) for i in range(1, len(nums) + 1)] or [x['num'] for x in notas] != nums:
            erros.append('%s: chamadas e notas não numeradas de 1 a n' % s)
    for e in erros:
        print('ERRO', e)
    return erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    if cmd == 'simular' and len(sys.argv) == 3:
        sys.exit(0 if simular(sys.argv[2]) else 1)
    if cmd == 'aplicar':
        sys.exit(0 if aplicar() else 1)
    print(__doc__)
    sys.exit(2)
