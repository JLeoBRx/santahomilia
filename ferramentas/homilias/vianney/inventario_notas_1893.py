"""Tarefa 1C3-01: inventário das notas exclusivas de 1893 (as notas marcadas «@nota N 1893»
ou «@nota-sem-chamada 1893» nos 85 sermões; decisão V10).

Não muda nenhum sermão. Classifica cada nota pelo que ela é, registra as marcas de redação
(«le Saint», «le Vénérable», «(Note du Saint)») e as decisões já tomadas que a alcançam.

Tipos (TIPOS): fonte, glosa, informacao, comentario, texto_atribuido. A classificação é
automática só para «fonte» (indicação de fonte curta, REF); as outras notas foram lidas uma a
uma e o tipo está em LIDAS. Uma nota fora de REF e fora de LIDAS é erro (nenhuma fica sem
leitura); uma nota de REF pode ser reclassificada em LIDAS depois de lida.

    python3 ferramentas/homilias/vianney/inventario_notas_1893.py levantar   # grava o registro
    python3 ferramentas/homilias/vianney/inventario_notas_1893.py conferir   # confere com os sermões
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict as O

sys.path.insert(0, os.path.dirname(__file__))
from notas_origem import separar  # noqa: E402
import camadas_1883  # noqa: E402
from origem_notas import TERMOS  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
REG = os.path.join(V, 'revisao-1883', 'inventario-notas-1893.json')
DATA = '2026-12-16'
# o inventário identifica as notas pelo número que tinham quando foi feito (1C3-01): os sermões são lidos no ponto da
# última camada posterior que existia então; as camadas seguintes (1C3-02 em diante) podem renumerar notas
CAMADA_DO_INVENTARIO = 'V13-doc'

TIPOS = O([
    ('fonte', 'Indica a fonte ou transcreve o texto citado no sermão (Escritura, Padres, vidas de santos, '
              'autores), com ou sem o texto latino ou a tradução, sem juízo dos editores.'),
    ('glosa', 'Esclarece o sentido de uma palavra ou expressão do sermão (paráfrase curta).'),
    ('informacao', 'Informação histórica, litúrgica, geográfica ou doutrinal que explica algo do sermão '
                   '(pessoa, lugar, festa, costume, disciplina, indulgência), às vezes com a fonte.'),
    ('comentario', 'Comentário editorial sobre o próprio sermão: correção de atribuição ou de relato, '
                   'observação sobre as fontes do autor, remissão a outra nota, página ou sermão, '
                   'apresentação do sermão (inédito, incompleto) ou juízo dos editores.'),
    ('texto_atribuido', 'Passagem com aparência de texto do próprio autor (marcada «(Note du Saint)» ou '
                        'redigida como fala do pregador). Origem textual possível, mas a correspondência '
                        'com 1883 não foi demonstrada (nos inéditos não há 1883 a comparar).'),
])

LIVROS = (r"(?:MATTH|MATT|MARC|LUC|JOAN|ACT|ROM|COR|GAL|EPH|PHIL|PHILIPP|COL|THESS|TIM|TIT|HEB|HEBR|JAC|PETR|PET|"
          r"JUD|APOC|GEN|EXOD|EX|LEV|NUM|DEUT|JOS|JUDIC|RUTH|REG|PARAL|ESDR|NEH|TOB|JUDITH|ESTH|JOB|PS|PROV|"
          r"ECCLE|ECCLES|ECCL|CANT|SAP|ECCLI|ECCLIS|IS|ISAI|JER|LAM|THREN|BAR|EZECH|EZ|DAN|OS|JOEL|AM|ABD|JON|"
          r"MICH|NAH|HAB|SOPH|AGG|ZACH|MAL|MACH|MACHAB)")
REF = re.compile(r"^(?:(?:I{1,3}|IV|1|2|3)\.?\s*)?" + LIVROS + r"\b\.?|"
                 r"^(?:Ibid|IBID|Id\.|Vie\b|Vies\b|RIBADEN|Ribaden|Voir\b|Conf\.|Sess\.|Serm\.|S\.\s|"
                 r"Saint\s+[A-Z][a-zé]+,|L’Echelle|L’Échelle|Hist\.|Concil|Conc\.|Catéch|Cf\.|Bréviaire|Brev\.|"
                 r"Imitation|Imit\.|Introduction|Rodriguez|Godescard|Butler|Surius|Pensées)", re.I)
REF_MAX = 120

# Notas lidas uma a uma: tipo (as que REF não reconhece, e as de REF reclassificadas depois de lidas).
_L = """
fonte: v05-3 v06-19 v13-3 v14-6 v14-13 v14-21 v15-10 v15-11 v17-12 v20-2 v21-1 v29-21 v30-2 v30-12 v32-11 v34-2
 v34-8 v35-10 v37-4 v37-5 v37-11 v38-3 v39-1 v40-1 v40-11 v41-1 v41-2 v41-16 v41-17 v41-20 v42-16 v43-10 v43-15
 v45-12 v46-1 v46-19 v46-20 v46-23 v46-27 v46-28 v47-1 v47-7 v47-9 v49-18 v51-13 v52-2 v52-4 v52-6 v52-7 v52-8
 v52-11 v52-15 v54-20 v55-2 v55-12 v55-13 v55-15 v56-3 v57-6 v57-14 v57-29 v58-2 v58-8 v58-10 v58-12 v58-13
 v58-19 v60-1 v60-2 v60-5 v60-12 v60-18 v61-3 v61-7 v61-13 v61-19 v61-22 v61-27 v61-28 v62-3 v62-4 v62-8 v63-1
 v63-3 v63-17 v63-21 v63-22 v63-24 v64-12 v64-13 v65-2 v65-7 v67-4 v69-3 v70-3 v70-18 v71-4 v72-7 v73-2 v73-11
 v75-16 v76-9 v79-14 v80-7 v80-8 v82-16 v83-9 v84-3 v85-7
glosa: v09-4 v30-13 v30-15 v30-19 v33-13 v80-6 v80-13 v81-2 v83-12 v84-7 v84-8 v84-10 v84-12 v85-5
informacao: v05-1 v07-5 v07-6 v11-1 v11-2 v14-20 v15-15 v15-16 v17-3 v17-18 v21-9 v27-9 v29-22 v29-23 v30-6 v30-7
 v30-8 v40-9 v46-8 v46-10 v46-17 v46-30 v49-19 v50-9 v51-1 v52-27 v54-21 v57-13 v61-20 v61-29 v66-1 v68-7 v69-7
 v72-16 v73-16 v79-7 v79-13 v82-5 v84-4 v84-11 v85-2 v85-3 v85-6 v85-8 v85-9 v85-10 v85-11 v85-12 v85-14 v85-17
 v85-18 v85-19 v85-20
comentario: v06-2 v11-5 v13-14 v14-1 v14-8 v14-26 v15-9 v17-1 v17-4 v17-16 v17-20 v19-8 v20-1 v26-2 v26-3 v27-1
 v27-5 v36-6 v41-10 v41-11 v42-14 v42-17 v45-16 v46-11 v49-7 v49-17 v51-10 v51-12 v52-36 v53-10 v55-14 v58-7
 v58-9 v60-9 v61-11 v61-12 v61-26 v62-10 v64-10 v65-1 v65-4 v68-11 v69-9 v70-2 v70-13 v71-3 v73-1 v74-5 v75-1
 v75-3 v77-3 v78-4 v79-11 v80-1 v82-4 v82-6 v83-2 v83-3 v83-7 v83-14 v85-1 v85-13 v85-15 v85-16
texto_atribuido: v27-6 v80-11 v80-14 v80-15 v80-16 v81-5 v81-10 v83-1 v83-4 v83-6 v84-9 v84-13
"""
LIDAS = {}
for _linha in re.split(r'\n(?=\w+:)', _L.strip()):
    _tipo, _ids = _linha.split(':', 1)
    for _i in _ids.split():
        assert _i not in LIDAS, _i
        LIDAS[_i] = _tipo.strip()

OBSERVACOES = {
    'v06-2': 'Remete a «la note de la page 89»: paginação de uma edição impressa (não a de 1883 nem a do projeto); '
             'a nota visada não foi identificada.',
    'v13-14': 'Remete a «la note placée au commencement du sermon» (a nota 1 de v13, de 1883).',
    'v14-8': 'Descreve o manuscrito: palavras «placés en marge». Fonte da informação não verificável pelo projeto.',
    'v21-9': 'Nota reduzida pela decisão V10 (exceção): o comentário retirado está guardado com o motivo em '
             'revisao-1883/notas-tomo1.json («alteracoes», «nota de 1893: trecho retirado»).',
    'v27-6': 'Única nota «(Note du Saint)» de 1893 num sermão que está em 1883; nas notas de 1883 a forma é '
             '«(Note du Vénérable.)». O conteúdo não aparece no corpo de v27. Correspondência com 1883 não demonstrada.',
    'v51-10': 'Remete à «Préface» da edição dos editores.',
    'v80-1': 'Apresentação dos editores: os inéditos «au tome premier» (v14, v17) e os do fim da obra.',
    'v85-14': 'Cita Leão XIII (papa de 1878 a 1903), compatível com 1893.',
}

LE_SAINT = re.compile(r"\b(?:le|du|Le)\s+Saint\b(?!-| Esprit| Sacrement| Père| Siège| Office| Sépulcre| Concile)")
VENERAVEL = re.compile(r"V[ée]n[ée]rable")
NOTE_DU_SAINT = re.compile(r"Note du Saint")
INEDITOS = ('v14', 'v17', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85')
TOMO4 = ['v%02d' % i for i in range(64, 86)]


def catalogo():
    return json.load(open(os.path.join(V, 'catalogo.json'), encoding='utf-8'))['sermoes']


def texto_no_inventario(c):
    t = camadas_1883.depois_de(c, CAMADA_DO_INVENTARIO)
    assert t is not None, '%s: as camadas posteriores ao inventário não se desfazem' % c
    return t


def notas_1893(agora=False):
    """as notas de 1893 no ponto do inventário (ou, com agora=True, no texto de agora)"""
    out = []
    for s in catalogo():
        c = s['codigo']
        t = open(os.path.join(V, 'frances', c + '.txt'), encoding='utf-8').read() if agora else texto_no_inventario(c)
        _, notas = separar(t)
        for n in notas:
            if n['origem'] == '1893':
                ident = '%s-%s' % (c, n['num'] if n['num'] is not None else 'sem-chamada')
                out.append(O([('id', ident), ('sermao', c), ('tomo', s['tomo']), ('inedito', c in INEDITOS),
                              ('nota', n['num']), ('texto', n['texto'])]))
    return out


def classificar(n):
    if n['id'] in LIDAS:
        return LIDAS[n['id']], 'lida'
    if len(n['texto']) <= REF_MAX and REF.match(n['texto']):
        return 'fonte', 'automática (indicação de fonte curta)'
    return None, None


def marcas(t):
    m = []
    if NOTE_DU_SAINT.search(t):
        m.append('note_du_saint')
    if LE_SAINT.search(t):
        m.append('le_saint')
    if VENERAVEL.search(t):
        m.append('le_venerable')
    return m


def decisoes(n):
    d = ['V10: preservada como nota de rodapé de 1893, sem fusão com o texto de 1883']
    if n['id'] == 'v21-9':
        d.append('V10 (exceção): comentário retirado em 2026-12-11; fica a frase que identifica o milagre')
    if n['id'] == 'v04-4':
        d.append('V23: a referência do corpo «(Dan. IV, 24).» é de 1883; esta nota fica como variante da camada '
                 'recebida; o parêntese solto em «aumône [^4]).» é da 1C3-06')
    if n['sermao'] in TOMO4:
        d.append('1C2-12: origem 1893 decidida com prova positiva na transcrição (revisao-1883/origem-notas-tomo4.json)')
    if n['nota'] is None:
        d.append('1C3-02: nota sem chamada, examinada nessa tarefa')
    return d


def montar():
    notas = notas_1893()
    erros = []
    for n in notas:
        tipo, como = classificar(n)
        if tipo is None:
            erros.append('%s: nota sem leitura e fora das indicações de fonte' % n['id'])
            continue
        n['tipo'] = tipo
        n['classificacao'] = como
        n['marcas'] = marcas(n['texto'])
        n['decisoes'] = decisoes(n)
        if n['id'] in OBSERVACOES:
            n['observacao'] = OBSERVACOES[n['id']]
    ids = {n['id'] for n in notas}
    for i in LIDAS:
        if i not in ids:
            erros.append('%s: em LIDAS, mas não é nota de 1893 nos sermões' % i)
    return notas, erros


def alheios(notas):
    """Busca de comentários alheios à obra (como o retirado de v21): termos de TERMOS e notas com mais
    de 300 caracteres, nos tomos 1 a 3 e nos inéditos v14 e v17 (o tomo 4 e v80–v85 foram buscados na 1C2-12)."""
    achadas = []
    for n in notas:
        if n['sermao'] in TOMO4:
            continue
        termos = sorted({m.group(0).lower() for m in TERMOS.finditer(n['texto'])})
        if termos or len(n['texto']) > 300:
            por = []
            if termos:
                por.append('termos: ' + ', '.join(termos))
            if len(n['texto']) > 300:
                por.append('mais de 300 caracteres (%d)' % len(n['texto']))
            achadas.append(O([('id', n['id']), ('por', '; '.join(por))]))
    return achadas


LEITURAS_ALHEIOS = {
    'v07-6': 'Outro exemplo bíblico do castigo no lugar do crime (Acab e Jezabel), com o texto; ligado à obra.',
    'v11-2': 'Explicação doutrinal dos editores (eternidade das penas), com as fontes; ligada à obra.',
    'v17-4': 'Correção dos editores ao relato de Nabucodonosor (Daniel); ligada à obra.',
    'v17-16': 'Correção dos editores ao relato de São Pedro em Jope (Atos IX); ligada à obra.',
    'v17-20': 'A vida de São João Esmoler conta de outro modo alguns detalhes do exemplo; ligada à obra.',
    'v26-3': 'Correção dos editores ao relato de Jonas em Nínive; ligada à obra.',
    'v27-5': 'Explicação exegética dos jejuns de Zacarias (os jejuns dos judeus em quatro meses), com a fonte; '
             'histórica, sem polêmica; ligada à obra.',
    'v50-9': 'Completa o exemplo de Santo Arsênio com o texto da fonte; ligada à obra.',
    'v58-9': 'Correção de atribuição (o texto é de Jó, não de Isaías); ligada à obra.',
    'v61-29': 'Completa o exemplo com o relato de Santo Agostinho (De Civitate Dei); ligada à obra.',
}


def registro_novo():
    notas, erros = montar()
    if erros:
        return None, erros
    por_tipo = Counter(n['tipo'] for n in notas)
    por_tomo = O()
    for t in (1, 2, 3, 4):
        c = Counter(n['tipo'] for n in notas if n['tomo'] == t)
        por_tomo[str(t)] = O([(k, c.get(k, 0)) for k in TIPOS] + [('total', sum(c.values()))])
    le_saint = [n['id'] for n in notas if 'le_saint' in n['marcas']]
    venerab = [n['id'] for n in notas if 'le_venerable' in n['marcas']]
    achadas = alheios(notas)
    for a in achadas:
        a['leitura'] = LEITURAS_ALHEIOS.get(a['id'], 'SEM LEITURA')
    head = subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    r = O([
        ('_leia', [
            'Tarefa 1C3-01: inventário das notas exclusivas de 1893 nos 85 sermões (as marcadas «1893»; decisão V10). '
            'Gerado por ferramentas/homilias/vianney/inventario_notas_1893.py levantar.',
            'Nenhum sermão foi mudado nesta tarefa: é um inventário. Nada foi retirado por ausência em 1883 e nenhuma '
            'correspondência com nota de 1883 foi atribuída.',
            'O texto das notas de 1893 vem da transcrição de trabalho (fonte interna «transcricao-1893») e não foi '
            'conferido com a impressão de 1893 (limitação de V1 e V10).',
            'Tipos em «tipos»; cada nota em «notas» com tipo, modo de classificação, marcas de redação e decisões que a alcançam.',
        ]),
        ('tarefa', '1C3-01'),
        ('data', DATA),
        ('ponto_de_partida', head),
        ('tipos', TIPOS),
        ('metodo', O([
            ('fonte_automatica', 'Indicação de fonte curta (até %d caracteres) que começa por livro da Escritura, '
                                 '«Ibid.», «Vie des…», Ribadeneira, «Voir», «Serm.» e semelhantes (REF na ferramenta). '
                                 'As que trazem mais que a fonte (frase dos editores depois da referência, remissão a '
                                 'nota ou página) foram achadas por busca e reclassificadas.' % REF_MAX),
            ('lidas', 'Todas as outras notas foram lidas uma a uma e classificadas à mão (%d, lista LIDAS).' % len(LIDAS)),
            ('marcas', 'Busca de «le/du Saint» (Vianney), «Vénérable» e «(Note du Saint)» no texto de cada nota.'),
        ])),
        ('resumo', O([
            ('notas', len(notas)),
            ('por_tipo', O((k, por_tipo.get(k, 0)) for k in TIPOS)),
            ('por_tomo', por_tomo),
            ('ineditos', sum(1 for n in notas if n['inedito'])),
            ('sem_chamada', [n['id'] for n in notas if n['nota'] is None]),
        ])),
        ('ressalva_le_saint', O([
            ('regra', 'Ressalva de redação da 1C2-12 (revisao-1883/origem-notas-tomo4.json, «redacao_da_transcricao») '
                      'estendida aos tomos 1 a 3 (descrição da 1C3-01): nas notas de 1893 que chamam Vianney de '
                      '«le Saint» / «du Saint», o termo pode não ser o da impressão de 1893. A origem continua 1893; '
                      'nada é corrigido, porque não há texto de 1893 para conferir.'),
            ('tomos_1_a_3', [i for i in le_saint if not any(i.startswith(c + '-') for c in TOMO4)]),
            ('tomo_4_e_v80_v85', [i for i in le_saint if any(i.startswith(c + '-') for c in TOMO4)]),
            ('fato_observado', 'Nas notas de 1893 dos tomos 2 e 3, %d ainda dizem «le Vénérable» (%s). A camada recebida '
                               'tem, portanto, as duas formas; isso não prova de quem é a troca (transcrição ou reedição '
                               'posterior a 1925), e nada é decidido com base nisso.' % (len(venerab), ', '.join(venerab))),
        ])),
        ('comentarios_alheios_a_obra', O([
            ('metodo', 'Mesma busca da 1C2-12 (termos de polêmica religiosa, política ou étnica, TERMOS em '
                       'origem_notas.py, e notas com mais de 300 caracteres) nos tomos 1 a 3 e em v14 e v17; além '
                       'disso, todas as notas que não são simples indicação de fonte foram lidas uma a uma, nos quatro tomos.'),
            ('notas_achadas', achadas),
            ('resultado', 'Nenhuma nota de 1893, além da de v21 já tratada pela V10, tem comentário alheio à obra; '
                          'nada é proposto para retirada.'),
        ])),
        ('v21', O([
            ('decisao', 'V10 (11/12/2026), exceção: retirar o comentário polêmico da nota de v21 sobre o «Miracle des Billettes».'),
            ('estado', 'aplicada antes desta tarefa; a nota atual é «Ce célèbre prodige est connu sous le nom de Miracle '
                       'des Billettes.»; o texto completo recebido, o trecho retirado e o motivo estão em '
                       'revisao-1883/notas-tomo1.json («alteracoes»). Nenhuma nova mudança.'),
        ])),
        ('notas', notas),
    ])
    return r, []


def levantar():
    r, erros = registro_novo()
    for e in erros:
        print('ERRO', e)
    if erros:
        return False
    sem = [a['id'] for a in r['comentarios_alheios_a_obra']['notas_achadas'] if a['leitura'] == 'SEM LEITURA']
    for i in sem:
        print('ERRO %s: achada pela busca e sem leitura' % i)
    if sem:
        return False
    with open(REG, 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('gravado: %d notas; %s' % (r['resumo']['notas'], dict(r['resumo']['por_tipo'])))
    return True


def conferir():
    reg = json.load(open(REG, encoding='utf-8'))
    try:
        novo, erros = registro_novo()
    except AssertionError as e:
        novo, erros = None, [str(e)]
    if novo is not None:
        atuais = Counter((n['sermao'], n['texto']) for n in novo['notas'])
        gravadas = Counter((n['sermao'], n['texto']) for n in reg['notas'])
        if atuais != gravadas:
            erros.append('as notas de 1893 dos sermões não são as do inventário (sermão e texto): %d a mais, %d a menos'
                         % (sum((atuais - gravadas).values()), sum((gravadas - atuais).values())))
        # e as de agora continuam as mesmas: as camadas seguintes não acrescentam, tiram nem mudam nota de 1893, fora as
        # trocas registradas da V22 (1C3-05, nota 6 de v82), cada uma numa nota do inventário
        hoje = Counter((n['sermao'], n['texto']) for n in notas_1893(agora=True))
        import algarismos_1c3
        esperadas = Counter(gravadas)
        for c, a, b in algarismos_1c3.notas_1893_trocadas_registradas():
            if esperadas[(c, a)] < 1 or a == b:
                erros.append('%s: troca registrada da 1C3-05 numa nota que não está no inventário' % c)
            esperadas[(c, a)] -= 1
            esperadas[(c, b)] += 1
        esperadas = +esperadas
        if hoje != esperadas:
            erros.append('as notas de 1893 de agora não são as do inventário com as trocas registradas da V22 (sermão e '
                         'texto): %d a mais, %d a menos' % (sum((hoje - esperadas).values()), sum((esperadas - hoje).values())))
        tipo_novo = {(n['sermao'], n['texto']): n['tipo'] for n in novo['notas']}
        for n in reg['notas']:
            k = (n['sermao'], n['texto'])
            if k in tipo_novo and tipo_novo[k] != n['tipo']:
                erros.append('%s: tipo %s no inventário, %s pela ferramenta' % (n['id'], n['tipo'], tipo_novo[k]))
            if n['tipo'] not in TIPOS:
                erros.append('%s: tipo desconhecido %r' % (n['id'], n['tipo']))
            if n['marcas'] != marcas(n['texto']):
                erros.append('%s: marcas diferentes das do texto' % n['id'])
    c = Counter(n['tipo'] for n in reg['notas'])
    if dict(c) != {k: v for k, v in reg['resumo']['por_tipo'].items() if v} or len(reg['notas']) != reg['resumo']['notas']:
        erros.append('resumo: contagens diferentes das notas')
    for a in reg['comentarios_alheios_a_obra']['notas_achadas']:
        if a['leitura'] == 'SEM LEITURA':
            erros.append('%s: achada pela busca e sem leitura' % a['id'])
    for e in erros:
        print('ERRO', e)
    print('inventário: %d notas (%s) | erros: %d' % (len(reg['notas']), ', '.join('%s %d' % kv for kv in c.items()), len(erros)))
    return not erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'levantar':
        sys.exit(0 if levantar() else 1)
    if cmd == 'conferir':
        sys.exit(0 if conferir() else 1)
    print(__doc__)
    sys.exit(2)
