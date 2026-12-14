"""Tarefa 1C2-06 do tomo 4: as epígrafes saem do @cabecalho e ganham um bloco @epigrafe próprio, como nos tomos 1 a 3.

Lê dados/homilias/vianney/revisao-1883/epigrafes-tomo4.json (decisões V15, para as 16 epígrafes de 1883, e V19,
para as 5 dos inéditos; v85 não tem epígrafe).

  python3 epigrafes_1883.py conferir
      confere o registro com o texto de trabalho, sem gravar nada:
      - as linhas de forma_recebida são o fim do @cabecalho de cada sermão;
      - entre forma_recebida e depois (sem maiúsculas, com as linhas juntas) só mudam os trechos de
        mudancas_de_1883 (nos inéditos, nada: só maiúsculas e linhas);
      - nas epígrafes de 1883, as maiúsculas de depois são as da leitura de 1883, fora os números romanos
        (em maiúsculas, padrão dos tomos 1 a 3) e a referência de v71 (V12, tarefa 1C2-07).
  python3 epigrafes_1883.py simular <origem> <destino>
      faz as mesmas conferências e grava em <destino> os sermões de <origem> com o bloco @epigrafe.
      Não grava na pasta frances/ do repositório.
  python3 epigrafes_1883.py aplicar
      aplicação da 1C2-06 (autorizada em 14/12/2026): faz as mesmas conferências na pasta frances/ do repositório
      e, só se todas passarem, grava os 21 sermões com o bloco @epigrafe. Se as 21 epígrafes já estiverem
      aplicadas tal como no registro, não grava nada (idempotente).
  python3 epigrafes_1883.py aplicado [origem]
      confere que as epígrafes de <origem> (padrão: frances/) estão aplicadas como no registro: bloco @epigrafe
      logo depois do @cabecalho, igual a decisao.depois, e o @cabecalho sem as linhas de forma_recebida.
      As trocas registradas depois da 1C2-06 num bloco @epigrafe (registro-tomo4-d.json, 1C2-07: a referência
      de v71 pela V12) entram no esperado.
"""
import difflib
import json
import os
import re
import sys
import unicodedata

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
REGISTRO = os.path.join(V, 'revisao-1883', 'epigrafes-tomo4.json')
PALAVRA = re.compile(r"[^\W\d_]+|\d+")
ROMANO = re.compile(r'^[IVXLC]+$')


def juntar(linhas):
    """as linhas de uma epígrafe numa só; depois de hífen no fim da linha, sem espaço"""
    s = ''
    for linha in linhas:
        s += ('' if not s or s.endswith('-') else ' ') + linha
    return s


def base(p):
    p = p.lower().replace('æ', 'ae').replace('œ', 'oe')
    return ''.join(c for c in unicodedata.normalize('NFD', p) if unicodedata.category(c) != 'Mn')


def partes_do(texto):
    return texto.split('\n\n')


def conferir_item(it, texto):
    """-> lista de problemas (vazia se tudo confere)"""
    erros = []
    cod = it['sermao']
    partes = partes_do(texto)
    k = [i for i, p in enumerate(partes) if p.startswith('@cabecalho\n')]
    if len(k) != 1:
        return ['%s: @cabecalho não achado' % cod]
    cab = partes[k[0]].split('\n')[1:]
    n = len(it['forma_recebida'])
    if cab[-n:] != it['forma_recebida'] or len(cab) <= n:
        erros.append('%s: forma_recebida não é o fim do @cabecalho' % cod)
    if '\n@epigrafe\n' in '\n' + texto:
        erros.append('%s: já tem bloco @epigrafe' % cod)
    depois = it['decisao']['depois']
    if len(depois) != 3:
        erros.append('%s: o bloco deve ter 3 linhas (latim, francês, referência)' % cod)
    # só mudam as maiúsculas, as linhas e os trechos de mudancas_de_1883
    s = juntar(it['forma_recebida']).lower()
    for m in it['mudancas_de_1883']:
        de, para = m['de'].lower(), m['para'].lower()
        if s.count(de) != 1:
            erros.append('%s: «%s» deve aparecer uma vez na forma recebida (%d)' % (cod, m['de'], s.count(de)))
            continue
        s = s.replace(de, para)
    if s != juntar(depois).lower():
        a, b = s, juntar(depois).lower()
        i = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
        erros.append('%s: diferença não registrada: …%s… / …%s…' % (cod, a[max(0, i - 25):i + 25], b[max(0, i - 25):i + 25]))
    # números romanos da referência em maiúsculas (padrão dos tomos 1 a 3), fora v71 (V12, 1C2-07)
    if cod != 'v71' and len(depois) == 3:
        for x in PALAVRA.findall(depois[2]):
            if re.match(r'^[ivxlc]+$', x):
                erros.append('%s: número romano «%s» em minúsculas na referência' % (cod, x))
    # maiúsculas: as de 1883, fora os números romanos (e a referência de v71, que é da 1C2-07)
    ev = it.get('evidencia_1883')
    if ev:
        for n_linha, (l83, ld) in enumerate(zip(ev['leitura'], depois)):
            if cod == 'v71' and n_linha == 2:
                continue
            p83, pd = PALAVRA.findall(l83), PALAVRA.findall(ld)
            sm = difflib.SequenceMatcher(None, [base(x) for x in p83], [base(x) for x in pd], autojunk=False)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op != 'equal':
                    continue
                for x, y in zip(p83[i1:i2], pd[j1:j2]):
                    if ROMANO.match(y) and x.upper() == y:
                        continue
                    if (x[:1].isupper(), x[1:].isupper() and len(x) > 1) != (y[:1].isupper(), y[1:].isupper() and len(y) > 1):
                        erros.append('%s: maiúscula de «%s» difere de 1883 («%s»)' % (cod, y, x))
    return erros


def transformar(it, texto):
    partes = partes_do(texto)
    k = [i for i, p in enumerate(partes) if p.startswith('@cabecalho\n')][0]
    linhas = partes[k].split('\n')
    n = len(it['forma_recebida'])
    partes[k] = '\n'.join(linhas[:-n])
    partes.insert(k + 1, '\n'.join(['@epigrafe'] + it['decisao']['depois']))
    return '\n\n'.join(partes)


def registro():
    return json.load(open(REGISTRO, encoding='utf-8'))


def conferir(origem):
    reg = registro()
    erros = []
    for it in reg['itens']:
        texto = open(os.path.join(origem, it['sermao'] + '.txt'), encoding='utf-8').read()
        erros += conferir_item(it, texto)
    for s in reg['sem_epigrafe']:
        texto = open(os.path.join(origem, s['sermao'] + '.txt'), encoding='utf-8').read()
        if '\n@epigrafe\n' in texto:
            erros.append('%s: não devia ter bloco @epigrafe' % s['sermao'])
    return reg, erros


def simular(origem, destino):
    if os.path.realpath(destino) == os.path.realpath(os.path.join(V, 'frances')):
        sys.exit('simular não grava na pasta frances/ do repositório (a aplicação depende de outra autorização)')
    reg, erros = conferir(origem)
    if erros:
        sys.exit('\n'.join(erros))
    os.makedirs(destino, exist_ok=True)
    for it in reg['itens']:
        texto = open(os.path.join(origem, it['sermao'] + '.txt'), encoding='utf-8').read()
        open(os.path.join(destino, it['sermao'] + '.txt'), 'w', encoding='utf-8').write(transformar(it, texto))
    print('epígrafes simuladas: %d (em %s)' % (len(reg['itens']), destino))


# trocas registradas depois da 1C2-06 que podem tocar um bloco @epigrafe
REVISOES_POSTERIORES = ['registro-tomo4-d.json']


def esperado(it):
    """decisao.depois com as trocas posteriores registradas para o bloco @epigrafe do sermão"""
    linhas = list(it['decisao']['depois'])
    for nome in REVISOES_POSTERIORES:
        arq = os.path.join(V, 'revisao-1883', nome)
        if not os.path.exists(arq):
            continue
        for r in json.load(open(arq, encoding='utf-8'))['itens']:
            if r['codigo'] == it['sermao'] and r['bloco'] == '@epigrafe' and r['antes'] != r['depois']:
                achadas = [i for i, l in enumerate(linhas) if r['antes'] in l]
                assert len(achadas) == 1, '%s: %s fora da epígrafe registrada' % (it['sermao'], r['id'])
                linhas[achadas[0]] = linhas[achadas[0]].replace(r['antes'], r['depois'])
    return linhas


def conferir_aplicado(origem):
    """-> lista de problemas: as epígrafes de <origem> estão como o registro manda depois da aplicação
    (com as trocas posteriores registradas, ver esperado())"""
    reg = registro()
    erros = []
    for it in reg['itens']:
        cod = it['sermao']
        partes = partes_do(open(os.path.join(origem, cod + '.txt'), encoding='utf-8').read())
        k = [i for i, p in enumerate(partes) if p.startswith('@cabecalho\n')]
        e = [i for i, p in enumerate(partes) if p.startswith('@epigrafe\n')]
        if len(k) != 1 or len(e) != 1 or e[0] != k[0] + 1:
            erros.append('%s: bloco @epigrafe ausente, repetido ou fora do lugar' % cod)
            continue
        if partes[e[0]].split('\n')[1:] != esperado(it):
            erros.append('%s: bloco @epigrafe diferente de decisao.depois (com as trocas posteriores registradas)' % cod)
        cab = partes[k[0]].split('\n')[1:]
        if cab[-len(it['forma_recebida']):] == it['forma_recebida']:
            erros.append('%s: o @cabecalho ainda termina com forma_recebida' % cod)
    for s in reg['sem_epigrafe']:
        if '\n@epigrafe\n' in open(os.path.join(origem, s['sermao'] + '.txt'), encoding='utf-8').read():
            erros.append('%s: não devia ter bloco @epigrafe' % s['sermao'])
    return erros


def aplicar():
    frances = os.path.join(V, 'frances')
    if not conferir_aplicado(frances):
        print('epígrafes já aplicadas: nada a gravar')
        return
    reg, erros = conferir(frances)
    if erros:
        sys.exit('nada gravado:\n' + '\n'.join(erros))
    novos = {}
    for it in reg['itens']:
        texto = open(os.path.join(frances, it['sermao'] + '.txt'), encoding='utf-8').read()
        novos[it['sermao']] = transformar(it, texto)
    for cod, texto in novos.items():
        open(os.path.join(frances, cod + '.txt'), 'w', encoding='utf-8').write(texto)
    erros = conferir_aplicado(frances)
    if erros:
        sys.exit('\n'.join(erros))
    print('epígrafes aplicadas: %d (em %s)' % (len(novos), frances))


if __name__ == '__main__':
    if sys.argv[1] == 'conferir':
        reg, erros = conferir(sys.argv[2] if len(sys.argv) > 2 else os.path.join(V, 'frances'))
        print('\n'.join(erros) if erros else 'confere: %d epígrafes' % len(reg['itens']))
        sys.exit(1 if erros else 0)
    elif sys.argv[1] == 'simular':
        simular(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'aplicar':
        aplicar()
    elif sys.argv[1] == 'aplicado':
        erros = conferir_aplicado(sys.argv[2] if len(sys.argv) > 2 else os.path.join(V, 'frances'))
        print('\n'.join(erros) if erros else 'aplicado: confere')
        sys.exit(1 if erros else 0)
