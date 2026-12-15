"""1C2-12 — origem documental das notas do tomo 4 (v64–v85), pela decisão V10.

O registro é revisao-1883/origem-notas-tomo4.json: cada nota de v64–v85 com a origem
proposta (1883, 1893, projeto ou inconclusiva) e a evidência. A origem é a proveniência
documental da nota, não a redação que ela tem hoje: uma nota de 1883 é de 1883 porque está
impressa em 1883 (página e imagem documentadas na 1C2-09), e não porque a sua redação veio de
1883 pela V3.

    python3 ferramentas/homilias/vianney/origem_notas.py levantar PDF_DA_TRANSCRICAO_TOMO_4
    python3 ferramentas/homilias/vianney/origem_notas.py conferir
    python3 ferramentas/homilias/vianney/origem_notas.py simular PASTA

levantar  monta o registro a partir de frances/ (estado atual), de notas-tomo4.json e
          registro-notas-tomo4.json (1C2-09: as 34 notas de 1883, com página e imagem), do
          texto recebido na importação (commit 30f6881) e da transcrição de 1893 (fonte
          interna «transcricao-1893», fora deste repositório; o caminho do PDF é argumento).
          Critérios:
            1883  a nota está no inventário das notas de 1883 da 1C2-09 (o texto atual é o que
                  a 1C2-09 aplicou ou manteve).
            1893  a nota não está em 1883 (inventário completo da 1C2-09 para v64–v79; sermão
                  ausente de 1883 para v80–v85, V1) e há prova positiva de que está na edição de
                  1893 pela transcrição: o texto é o recebido na importação (extraído da
                  transcrição) e aparece como rodapé numerado da transcrição dentro das páginas do
                  sermão (um rodapé para cada nota de texto igual). A ausência em 1883, sozinha,
                  não basta.
            projeto  a nota foi criada pelo projeto (decisão registrada).
            inconclusiva  nenhum dos casos acima se prova.
conferir  confere o registro com frances/: as notas de cada sermão são as do registro (número
          e texto, na ordem), nenhuma fica de fora e as contagens do resumo batem; antes da
          aplicação, nenhum arquivo tem marca de origem. Não lê a transcrição.
simular   põe as marcas de origem («@nota N 1883», «@nota N 1893», «@nota N projeto») em
          cópias dos sermões em PASTA (uma nota inconclusiva ficaria sem marca) e verifica que
          só as linhas «@nota» mudam. Os arquivos de frances/ não mudam.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import OrderedDict as O

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notas_origem import separar, juntar  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
REG = os.path.join(V, 'revisao-1883', 'origem-notas-tomo4.json')
SERMOES = ['v%d' % i for i in range(64, 86)]
ORIGENS = ('1883', '1893', 'projeto', 'inconclusiva')
IMPORTACAO = '30f6881'
# «Saint» por Vianney (não «Saint-Esprit», «Saint-Sacrement», nem «Saint Malachie» etc.)
SANTO = re.compile(r'\b(?:[Ll]e|du) Saint\b(?![-‑]| [A-ZÉ][a-zé])')


def ler(cod, rev=None):
    if rev:
        return subprocess.run(['git', '-C', RAIZ, 'show', '%s:dados/homilias/vianney/frances/%s.txt' % (rev, cod)],
                              capture_output=True, text=True, check=True).stdout
    with open(os.path.join(V, 'frances', cod + '.txt'), encoding='utf-8') as f:
        return f.read()


def jler(nome):
    with open(os.path.join(V, nome), encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def nz(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(ch for ch in s if not unicodedata.combining(ch)).replace('œ', 'oe').replace('æ', 'ae')
    return re.sub(r'[^a-z0-9]', '', s)


class Transcricao:
    def __init__(self, pdf):
        import fitz  # PyMuPDF
        d = fitz.open(pdf)
        self.paginas = [d[i].get_text() for i in range(d.page_count)]
        self.doc, self.off = '', []
        for p in self.paginas:
            self.off.append(len(self.doc))
            self.doc += nz(p)

    def pagina(self, pos):
        k = 0
        for i, o in enumerate(self.off):
            if o <= pos:
                k = i
        return k + 1

    def achar(self, texto, faixa):
        """O texto (comparado sem pontuação, espaços, maiúsculas e acentos) na transcrição:
        página, ocorrências no tomo e nas páginas do sermão (a última mais uma)."""
        t = nz(texto)
        if not t:
            return None
        pags, i = [], self.doc.find(t)
        while i >= 0:
            pags.append(self.pagina(i))
            i = self.doc.find(t, i + 1)
        if not pags:
            j = self.doc.find(t[:40])
            return O([('pagina', self.pagina(j)), ('modo', 'só o começo')]) if j >= 0 else None
        dentro = [p for p in pags if faixa[0] <= p <= faixa[1] + 1]
        return O([('pagina', dentro[0] if dentro else pags[0]), ('modo', 'texto inteiro'),
                  ('ocorrencias_no_tomo', len(pags)), ('ocorrencias_nas_paginas_do_sermao', len(dentro))])

    def rodapes(self, texto, faixa):
        """Rodapés numerados da transcrição que começam com o texto da nota, nas páginas do sermão:
        [[página, número do rodapé], ...]"""
        ini = re.sub(r'\s+', ' ', texto).strip()[:18].split(' ')
        pat = re.compile(r'(?m)^\s*(\d{1,2})\s+' + r'\s*'.join(re.escape(w) for w in ini if w))
        r = []
        for p in range(faixa[0], min(faixa[1] + 1, len(self.paginas)) + 1):
            for m in pat.finditer(self.paginas[p - 1]):
                r.append([p, int(m.group(1))])
        return r


def levantar(pdf):
    tr = Transcricao(pdf)
    cat = {s['codigo']: s for s in jler('catalogo.json')['sermoes']}
    N4 = jler('revisao-1883/notas-tomo4.json')
    RN = jler('revisao-1883/registro-notas-tomo4.json')
    alt = {a['id']: a for a in RN['alteracoes']}
    # texto atual de cada nota de 1883 (o aplicado pela 1C2-09, ou o de 1883 já igual)
    de1883 = {}
    for i in N4['notas_1883']:
        a = alt.get(i['id'])
        de1883.setdefault(i['sermao'], []).append((a['depois'] if a else i['texto_1883'], i, a))
    notas, erros = [], []
    for c in SERMOES:
        faixa = cat[c]['paginas_transcricao']
        _, atuais = separar(ler(c))
        _, importadas = separar(ler(c, IMPORTACAO))
        txt_imp = [x['texto'] for x in importadas]
        for n in atuais:
            e = O([('sermao', c), ('nota', n['num'])])
            m = [t for t in de1883.get(c, []) if t[0] == n['texto']]
            if len(m) > 1:
                erros.append('%s %s: texto igual a duas notas de 1883' % (c, n['num']))
            ev = O()
            if m:
                _, i, a = m[0]
                e['origem_proposta'] = '1883'
                ev['nota_1883'] = i['id']
                ev['origem_1883'] = i['origem_1883']
                ev['pagina_1883_pdf'] = i['pagina_1883_pdf']
                ev['pagina_1883_impressa'] = i['pagina_1883_impressa']
                ev['registro'] = 'revisao-1883/notas-tomo4.json (1C2-09: localizada e lida na imagem de 1883)'
                if a is None:
                    ev['redacao_atual'] = 'a de 1883, que já era a do texto de trabalho (1C2-09, mantida)'
                    var = i['texto_atual']
                elif a['tipo'] == 'inclusão':
                    ev['redacao_atual'] = 'a de 1883; nota acrescentada pela 1C2-09 (V3%s)' % (', V20' if c in ('v72', 'v75') else '')
                    var = a.get('variante_1893')
                else:
                    ev['redacao_atual'] = 'a de 1883 (V3); a redação de 1893 fica em registro-notas-tomo4.json («variante_1893»)'
                    var = a['variante_1893']
                if not var:
                    ev['tambem_na_transcricao_de_1893'] = 'não: a transcrição não tem esta nota'
                elif a is not None and a['tipo'] == 'inclusão':
                    ev['tambem_na_transcricao_de_1893'] = O([('como', 'no corpo do sermão, não como nota (variante de 1893, 1C2-09)')])
                    ev['tambem_na_transcricao_de_1893'].update(tr.achar(var, faixa) or {})
                else:
                    loc = tr.achar(var, faixa) or O([('modo', 'não achada')])
                    rd = tr.rodapes(var, faixa)
                    if rd:
                        loc['rodape'] = rd[0]
                    ev['tambem_na_transcricao_de_1893'] = loc
                if 'V5' in (i.get('decisao_proposta') or ''):
                    ev['intervencao_do_projeto_na_redacao'] = i['observacao']
            else:
                ev['ausencia_em_1883'] = ('sermão ausente da edição de 1883 (inédito de 1893; V1)' if cat[c]['inedito']
                                          else 'fora do inventário completo das notas de 1883 deste sermão (1C2-09, notas-tomo4.json)')
                ev['texto_igual_ao_importado'] = n['texto'] in txt_imp
                loc = tr.achar(n['texto'], faixa)
                rd = tr.rodapes(n['texto'], faixa)
                iguais = sum(1 for x in atuais if x['texto'] == n['texto'])
                ev['na_transcricao_de_1893'] = loc or 'não achada'
                ev['rodapes_na_transcricao'] = rd
                ev['paginas_do_sermao_na_transcricao'] = faixa
                if iguais > 1:
                    ev['notas_do_sermao_com_o_mesmo_texto'] = iguais
                prova = (ev['texto_igual_ao_importado'] and bool(loc) and loc['modo'] == 'texto inteiro'
                         and loc['ocorrencias_nas_paginas_do_sermao'] >= 1 and len(rd) >= iguais)
                e['origem_proposta'] = '1893' if prova else 'inconclusiva'
                s = SANTO.search(n['texto'])
                if s:
                    ev['ressalva_de_redacao'] = ('«%s»: a transcrição chama Vianney de «Saint» onde 1883 imprime «Vénérable» '
                                                 '(ver redacao_da_transcricao); a redação de 1893 desta nota não se pode '
                                                 'conferir sem a impressão de 1893' % s.group(0))
            e['evidencia'] = ev
            e['texto'] = n['texto']
            notas.append(e)
    for c, lst in de1883.items():
        for t, i, _ in lst:
            k = sum(1 for e in notas if e['sermao'] == c and e['origem_proposta'] == '1883' and e['texto'] == t)
            if k != 1:
                erros.append('%s: nota de 1883 achada %d vezes' % (i['id'], k))
    # o padrão «Vénérable» (1883) -> «Saint» (transcrição), provado nas notas de 1883 com variante de 1893
    prova = [a['id'] for a in RN['alteracoes']
             if re.search(r'[Vv]énérable', a['depois']) and SANTO.search(a.get('variante_1893') or '')]
    variantes = []
    for a in RN['alteracoes']:
        if a.get('variante_1893'):
            variantes.append(O([('id', a['id']), ('sermao', a['sermao']), ('nota_1883_no_texto', ren11(a['sermao'], a['nota_depois'])),
                                ('onde_estava', 'no corpo do sermão' if a['tipo'] == 'inclusão' else 'na nota'),
                                ('na_transcricao_de_1893', tr.achar(a['variante_1893'], cat[a['sermao']]['paginas_transcricao']) or 'não achada'),
                                ('origem_da_variante', '1893 (transcrição)'),
                                ('variante_1893', a['variante_1893'])]))
    return notas, prova, variantes, erros


def ren11(c, n):
    """número atual de uma nota depois da renumeração da 1C2-11"""
    p = os.path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json')
    if not os.path.exists(p):
        return n
    with open(p, encoding='utf-8') as f:
        return json.load(f)['renumeracao'].get(c, {}).get(n, n)


def contar(notas):
    por = O((k, 0) for k in ORIGENS)
    ps = O()
    for e in notas:
        por[e['origem_proposta']] += 1
        d = ps.setdefault(e['sermao'], O((k, 0) for k in ORIGENS))
        d[e['origem_proposta']] += 1
    return por, ps


def registro():
    with open(REG, encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=O)


def conferir():
    r = registro()
    erros = []
    for c in SERMOES:
        _, atuais = separar(ler(c))
        reg = [e for e in r['notas'] if e['sermao'] == c]
        if [(x['num'], x['texto']) for x in atuais] != [(e['nota'], e['texto']) for e in reg]:
            erros.append('%s: as notas do arquivo não são as do registro (número e texto, na ordem)' % c)
        if not r.get('aplicacao') and any(x['origem'] for x in atuais):
            erros.append('%s: marca de origem no arquivo antes da aplicação' % c)
        if r.get('aplicacao'):
            for x, e in zip(atuais, reg):
                esperado = e['origem_proposta'] if e['origem_proposta'] != 'inconclusiva' else None
                if x['origem'] != esperado:
                    erros.append('%s nota %s: marca %r, esperada %r' % (c, x['num'], x['origem'], esperado))
    por, ps = contar(r['notas'])
    if por != r['resumo']['por_origem'] or ps != r['resumo']['por_sermao']:
        erros.append('resumo: contagens diferentes das do registro')
    for e in erros:
        print('ERRO', e)
    print('%snotas: %d (%s) | erros: %d' % ('aplicada; ' if r.get('aplicacao') else '', len(r['notas']),
                                             ', '.join('%s %d' % kv for kv in por.items()), len(erros)))
    return not erros


def marcado(c, notas_reg):
    corpo, atuais = separar(ler(c))
    reg = {e['nota']: e for e in notas_reg}
    for x in atuais:
        e = reg[x['num']]
        assert e['texto'] == x['texto'], (c, x['num'])
        x['origem'] = e['origem_proposta'] if e['origem_proposta'] in ('1883', '1893', 'projeto') else None
    return juntar(corpo, atuais)


def simular(pasta=None):
    """-> (erros, linhas marcadas, por marca); com PASTA, grava as cópias"""
    r = registro()
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    erros, linhas, por = [], 0, O()
    for c in SERMOES:
        antigo = ler(c)
        novo = marcado(c, [e for e in r['notas'] if e['sermao'] == c])
        if pasta:
            with open(os.path.join(pasta, c + '.txt'), 'w', encoding='utf-8') as f:
                f.write(novo)
        a, b = antigo.split('\n'), novo.split('\n')
        if len(a) != len(b):
            erros.append('%s: número de linhas mudou' % c)
            continue
        for x, y in zip(a, b):
            if x != y:
                linhas += 1
                m = re.fullmatch(re.escape(x) + r' (1883|1893|projeto)', y)
                if not (x.startswith('@nota') and m):
                    erros.append('%s: linha mudada fora da marca: %r -> %r' % (c, x, y))
                else:
                    por[m.group(1)] = por.get(m.group(1), 0) + 1
    return erros, linhas, por


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar' and len(sys.argv) == 3:
        notas, prova, variantes, erros = levantar(sys.argv[2])
        for e in erros:
            print('ERRO', e)
        por, _ = contar(notas)
        print('notas: %d (%s); prova Vénérable→Saint: %d; variantes de 1893: %d | erros: %d' % (
            len(notas), ', '.join('%s %d' % kv for kv in por.items()), len(prova), len(variantes), len(erros)))
        if os.environ.get('SAIDA'):
            with open(os.environ['SAIDA'], 'w', encoding='utf-8') as f:
                json.dump(O([('notas', notas), ('prova', prova), ('variantes', variantes)]), f, ensure_ascii=False, indent=1)
                f.write('\n')
        sys.exit(1 if erros else 0)
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    if cmd == 'simular' and len(sys.argv) == 3:
        erros, linhas, por = simular(sys.argv[2])
        for e in erros:
            print('ERRO', e)
        print('sermões simulados: %d; linhas «@nota» marcadas: %d (%s) | erros: %d' % (
            len(SERMOES), linhas, ', '.join('%s %d' % kv for kv in por.items()), len(erros)))
        sys.exit(1 if erros else 0)
    print(__doc__)
    sys.exit(2)
