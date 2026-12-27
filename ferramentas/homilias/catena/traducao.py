#!/usr/bin/env python3
"""Catena Aurea, Etapa 2 (tradução portuguesa): verificação de cada capítulo traduzido contra o texto latino de
trabalho da Etapa 1 (marcos/latim/mcNN.txt, joao/latim/joNN.txt). Critérios em marcos/TRADUCAO.md e joao/TRADUCAO.md.

O livro sai do código do capítulo: «mc» é Marcos (marcos/), «jo» é João (joao/). Os caminhos abaixo dão os de Marcos;
os de João são os mesmos, dentro de joao/. Sem código, «conferir» confere o livro de CATENA_LIVRO (marcos, se não for
dado). Todos os códigos de uma chamada são do mesmo livro.

Compara marcos/portugues/mcNN.txt (ou o rascunho marcos/oficina/rascunhos/mcNN.txt) com o latim e separa:
  erros  — o que não pode acontecer: cabeçalho de metadados errado; sequência de blocos diferente; cabeçalho de
           seção (@secao) mudado; autor que não é a forma portuguesa fixada do autor latino (D3, TRADUCAO.md);
           indicação de obra que some ou aparece; número de linhas diferente num bloco; parênteses em número
           diferente; aspas de Parma («») que não viraram “” no mesmo número, ou «» que sobraram; palavra grega mudada;
           tradução ou latim mudados depois da conferência registrada (marcos/revisao-traducao/mcNN.json); erro de
           impressão de Parma (D5) do capítulo sem registro na conferência;
  avisos — o que pede nova leitura do trecho: proporção de palavras fora do comum, número de frases diferente,
           algarismos diferentes, palavra latina que sobrou, fórmula fixa que falta (FORMULAS) ou que não abre o bloco
           (INICIOS: «Ou então,», «Segue-se:»). Cada aviso tem de ter o
           exame registrado na conferência; um aviso sem exame é erro.

Rascunho parcial: um rascunho pode trazer, no cabeçalho, «@parcial secoes 1-K»; então só se comparam os blocos do
latim até o fim da seção K (o piloto da tarefa 2-01 é assim). Em marcos/portugues/ não pode haver capítulo parcial.

Uso (na raiz do repositório):
  medir mcNN [mcNN ...]           medidas e avisos de cada capítulo de marcos/portugues/
  medir-rascunho mcNN [mcNN ...]  o mesmo para o rascunho em marcos/oficina/rascunhos/
  verificar-espec mcNN ESPEC.json confere a especificação da conferência: cada trecho citado nas dúvidas («latim» e
                                  «traducao», com os cortes marcados por « … ») está nos dois textos; cada mudança está
                                  aplicada; os exames cobrem exatamente os avisos; cada erro de impressão de Parma (D5)
                                  do trecho traduzido está registrado. Lê o rascunho, se existir, senão portugues/
  registrar mcNN ESPEC.json TAREFA AAAA-MM-DD
                                  grava marcos/revisao-traducao/mcNN.json para marcos/portugues/mcNN.txt a partir da
                                  especificação; recusa se houver erro ou problema na especificação
  verificar-diario mcNN           confere, letra por letra, cada trecho citado nos campos «LA:» e «PT:» das linhas de
                                  decisão da seção «## mcNN» do diário do tradutor (marcos/oficina/diario-do-tradutor.md)
  aplicar-revisao mcNN CORRECOES.json ESPEC.json
                                  aplica as correções do revisor ao rascunho e à especificação de uma vez (ver
                                  aplicar_revisao); nada é gravado se uma correção não se aplica ou se a especificação
                                  deixa de passar, salvo os exames, que são informados
  conferir [mcNN ...]             confere os capítulos de marcos/portugues/ (todos, se nenhum for dado); erros: 0
"""
import csv
import hashlib
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
LIVROS = {'mc': ('marcos', 'Marcos'), 'jo': ('joao', 'João')}
PREFIXO = {v[0]: k for k, v in LIVROS.items()}


def usar_livro(pasta):
    """Aponta os caminhos para o livro (marcos ou joao)."""
    global NOME_DO_LIVRO, M, LA, PT, RT, RASCUNHOS, ERROS_PARMA, DIARIO_DO_TRADUTOR
    NOME_DO_LIVRO = LIVROS[PREFIXO[pasta]][1]
    M = os.path.join(RAIZ, 'dados', 'homilias', 'catena-aurea', pasta)
    LA = os.path.join(M, 'latim')
    PT = os.path.join(M, 'portugues')
    RT = os.path.join(M, 'revisao-traducao')
    RASCUNHOS = os.path.join(M, 'oficina', 'rascunhos')
    ERROS_PARMA = os.path.join(M, 'revisao', 'erros-de-parma.tsv')
    DIARIO_DO_TRADUTOR = os.path.join(M, 'oficina', 'diario-do-tradutor.md')


def livro_dos_codigos(cods):
    """A pasta do livro dos códigos dados («mc01» → marcos); recusa códigos de livros diferentes ou sem livro."""
    pastas = set()
    for c in cods:
        if c[:2] not in LIVROS or not re.fullmatch(r'\d\d', c[2:]):
            raise SystemExit('código de capítulo desconhecido: %r (mcNN ou joNN)' % c)
        pastas.add(LIVROS[c[:2]][0])
    if len(pastas) > 1:
        raise SystemExit('códigos de livros diferentes numa só chamada: %s' % ', '.join(cods))
    return pastas.pop() if pastas else os.environ.get('CATENA_LIVRO', 'marcos')


usar_livro('marcos')

# D3: os nomes dos autores como a Catena os dá, na forma portuguesa (TRADUCAO.md, «Autores»)
AUTORES = {
    'Ambrosius': 'Ambrósio', 'Augustinus': 'Agostinho', 'Beda': 'Beda', 'Chrysostomus': 'Crisóstomo',
    'Cyrillus': 'Cirilo', 'Eusebius': 'Eusébio', 'Glossa': 'Glosa', 'Gregorius': 'Gregório',
    'Alcuinus': 'Alcuíno', 'Basilius': 'Basílio', 'Didymus': 'Dídimo', 'Haymo': 'Haimo',
    'Gregorius Nissenus': 'Gregório de Nissa', 'Hieronymus': 'Jerônimo', 'Hilarius': 'Hilário',
    'Leo Papa': 'Leão Papa', 'Origenes': 'Orígenes', 'Remigius': 'Remígio', 'Severianus': 'Severiano',
    'Theophylactus': 'Teofilato', 'Titus': 'Tito',
}
PARTES = {'Epistola dedicatoria': 'Carta dedicatória', 'Praefatio': 'Prefácio'}
TEXTO = ('parte', 'epigrafe', 'evangelho', 'trecho', 'ligacao')  # blocos que trazem texto a traduzir

PALAVRA = re.compile(r"[\wÀ-ÖØ-öø-ÿ’'-]+")
# fim de frase: ponto, exclamação ou interrogação seguidos de maiúscula, aspas ou fim do bloco (o ponto das
# abreviaturas latinas, «Matth. 10», «lib. 2», não conta)
FRASE = re.compile(r'[.!?]+(?:[”»)\]])*(?=\s+[^a-zà-ÿ0-9\s]|\s*$)')
GREGO = re.compile(r'[\u0370-\u03ff\u1f00-\u1fff]+')
# palavras latinas que não existem em português (sinal de frase não traduzida)
LATINAS = re.compile(r'\b(et|est|enim|autem|quod|quia|sed|non|qui|quae|quam|ejus|eorum|vel|nam|ergo|igitur|ut|sicut|'
                     r'cum|ab|ex|sunt|dicit|inquit|scilicet|idest|unde|vero|etiam|hoc|haec|ille|illa|ipse|'
                     r'dum|tamen|atque|ac)\b')
RAZAO = (0.95, 1.70)
MINIMO_RAZAO = 15  # blocos com menos palavras latinas não entram no aviso de proporção
# fórmulas fixas (TRADUCAO.md, «Fórmulas»): o latim dá a fórmula tantas vezes, a tradução traz a forma fixada pelo
# menos outras tantas
FORMULAS = (
    ('«Sequitur» → «Segue-se»', re.compile(r'\bsequitur\b', re.I), re.compile(r'\bsegue-se\b|\bse segue\b', re.I)),
    ('«Amen dico» → «Em verdade … digo»', re.compile(r'\bamen dico\b', re.I), re.compile(r'\bem verdade\b', re.I)),
    ('«Vel aliter» → «Ou de outro modo»', re.compile(r'\bvel aliter\b', re.I), re.compile(r'\bou de outro modo\b', re.I)),
    ('«unde sequitur» → «por isso se segue»', re.compile(r'\bunde sequitur\b', re.I), re.compile(r'\bpor isso se segue\b', re.I)),
)
# fórmulas do começo do bloco (lição 2 do fecho da Etapa 2 de Marcos, oficina/revisao.md): quando o latim abre o
# trecho ou a ligação com a fórmula, a tradução abre com a forma fixada, com a sua pontuação («Ou então,» com a vírgula)
INICIOS = (
    ('«Vel» → «Ou então,»', re.compile(r'^Vel\b(?!\s+aliter)'), re.compile(r'^Ou então,')),
    ('«Sequitur:» → «Segue-se:»', re.compile(r'^Sequitur\s*:'), re.compile(r'^Segue-se:')),
)


def ler(caminho):
    with open(caminho, encoding='utf-8') as f:
        return f.read()


def sha(texto):
    return hashlib.sha256(texto.encode('utf-8')).hexdigest()


def analisar(texto):
    """Cabeçalho (linhas @chave valor antes da primeira linha em branco) e blocos (@tipo [arg] + linhas de texto)."""
    meta, blocos, atual = {}, [], None
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas) and linhas[i].strip():
        m = re.match(r'@(\S+)\s*(.*)$', linhas[i])
        if not m:
            raise ValueError('linha de cabeçalho sem @: %r' % linhas[i])
        meta[m.group(1)] = m.group(2)
        i += 1
    for l in linhas[i:]:
        m = re.match(r'@(\S+)\s*(.*)$', l)
        if m:
            atual = {'tipo': m.group(1), 'arg': m.group(2).strip(), 'linhas': []}
            blocos.append(atual)
        elif l.strip():
            if atual is None:
                raise ValueError('texto fora de bloco: %r' % l[:60])
            atual['linhas'].append(l)
    return meta, blocos


def rotular(blocos):
    """Rótulo estável de cada bloco: «secao 3», «secao 3 evangelho», «secao 3 trecho 5», «secao 3 ligacao 2»,
    «parte 1», «parte 2 epigrafe», «parte 2 trecho 4»."""
    rotulos, base, conta = [], '', {}
    nparte = 0
    for b in blocos:
        if b['tipo'] == 'secao':
            base, conta = 'secao %s' % b['arg'].split('|')[0].strip(), {}
            rotulos.append(base)
        elif b['tipo'] == 'parte':
            nparte += 1
            base, conta = 'parte %d' % nparte, {}
            rotulos.append(base)
        elif b['tipo'] in ('evangelho', 'epigrafe'):
            rotulos.append('%s %s' % (base, b['tipo']))
        else:
            conta[b['tipo']] = conta.get(b['tipo'], 0) + 1
            rotulos.append('%s %s %d' % (base, b['tipo'], conta[b['tipo']]))
    return rotulos


def autor_e_indicacao(arg):
    partes = [p.strip() for p in arg.split('|', 1)]
    return partes[0], (partes[1] if len(partes) > 1 else '')


def secoes_parciais(meta):
    m = re.fullmatch(r'secoes 1-(\d+)', (meta.get('parcial') or '').strip())
    return int(m.group(1)) if m else None


def blocos_do_latim(bla, ate):
    """Os blocos do latim até o fim da seção «ate» (todos, se ate for None)."""
    if ate is None:
        return bla
    for i, b in enumerate(bla):
        if b['tipo'] == 'secao' and int(b['arg'].split('|')[0]) == ate + 1:
            return bla[:i]
    return bla


def erros_de_parma(cap):
    """Linhas da tabela D5 do capítulo (número inteiro do capítulo)."""
    with open(ERROS_PARMA, encoding='utf-8') as f:
        linhas = [l for l in f if not l.startswith('#')]
    return [r for r in csv.DictReader(linhas, delimiter='\t') if int(r['capitulo']) == cap]


def bloco_do_erro(erro, bla, rot):
    """Rótulo do bloco latino onde está a forma de Parma de um erro D5 (o contexto desempata)."""
    junta = lambda t: re.sub(r'\s+', ' ', t)
    cands = [(r, junta(' '.join(b['linhas']))) for r, b in zip(rot, bla) if erro['parma'] in junta(' '.join(b['linhas']))]
    if len(cands) > 1:
        ctx = set(PALAVRA.findall(erro['contexto']))
        cands.sort(key=lambda c: -len(ctx & set(PALAVRA.findall(c[1]))))
    return cands[0][0] if cands else None


def medir(cod, pasta=None):
    """Erros, avisos e medidas de um capítulo; cada aviso tem uma chave estável («bloco: tipo»)."""
    pasta = pasta or PT  # a pasta do livro escolhido por usar_livro, lida na hora (não na definição da função)
    la_txt, pt_txt = ler(os.path.join(LA, cod + '.txt')), ler(os.path.join(pasta, cod + '.txt'))
    mla, bla = analisar(la_txt)
    mpt, bpt = analisar(pt_txt)
    erros, avisos, medidas = [], {}, []
    if mpt.get('capitulo') != mla.get('capitulo'):
        erros.append('@capitulo %r (o latim tem %r)' % (mpt.get('capitulo'), mla.get('capitulo')))
    if mpt.get('lingua') != 'pt-BR':
        erros.append('@lingua %r (esperado pt-BR)' % mpt.get('lingua'))
    if not (mpt.get('original') or '').startswith('latim/%s.txt' % cod):
        erros.append('@original não aponta para latim/%s.txt' % cod)
    for k in ('traducao', 'conferencia'):
        if not mpt.get(k):
            erros.append('@%s ausente' % k)
    ate = secoes_parciais(mpt)
    if 'parcial' in mpt and (ate is None or pasta == PT):
        erros.append('@parcial %r: só vale num rascunho, na forma «secoes 1-K»' % mpt['parcial'])
    bla = blocos_do_latim(bla, ate)
    rot = rotular(bla)
    if [b['tipo'] for b in bla] != [b['tipo'] for b in bpt]:
        erros.append('sequência de blocos diferente (latim %d blocos, tradução %d)' % (len(bla), len(bpt)))
        return erros, avisos, medidas
    for r, f, p in zip(rot, bla, bpt):
        if f['tipo'] == 'secao' and f['arg'] != p['arg']:
            erros.append('%s: o cabeçalho da seção mudou' % r)
        if f['tipo'] == 'parte':
            tf, ref = autor_e_indicacao(f['arg'])
            tp, refp = autor_e_indicacao(p['arg'])
            if PARTES.get(tf) != tp or ref != refp:
                erros.append('%s: cabeçalho %r (esperado %r)' % (r, p['arg'], '%s | %s' % (PARTES.get(tf), ref)))
        if f['tipo'] == 'trecho':
            af, inf = autor_e_indicacao(f['arg'])
            ap, inp = autor_e_indicacao(p['arg'])
            if AUTORES.get(af) != ap:
                erros.append('%s: autor %r (a forma fixada de %r é %r)' % (r, ap, af, AUTORES.get(af)))
            if bool(inf) != bool(inp):
                erros.append('%s: indicação de obra %s' % (r, 'que falta' if inf else 'que o latim não tem'))
            if inp.startswith('(') or (inp.endswith('.') and not re.search(r'\b(?:etc|cap|liv|hom|serm|últ)\.$', inp)):
                erros.append('%s: a indicação vai sem parênteses de fora e sem ponto final (TRADUCAO.md): %r' % (r, inp))
        if f['tipo'] not in TEXTO and p['linhas']:
            erros.append('%s: texto num bloco que não tem texto' % r)
        if f['tipo'] not in TEXTO:
            continue
        if len(f['linhas']) != len(p['linhas']):
            erros.append('%s: %d linha(s) no latim, %d na tradução' % (r, len(f['linhas']), len(p['linhas'])))
        tf, tp = '\n'.join(f['linhas']), '\n'.join(p['linhas'])
        if (tf.count('('), tf.count(')')) != (tp.count('('), tp.count(')')):
            erros.append('%s: parênteses diferentes (%d/%d no latim, %d/%d na tradução)'
                         % (r, tf.count('('), tf.count(')'), tp.count('('), tp.count(')')))
        if (tf.count('«'), tf.count('»')) != (tp.count('“'), tp.count('”')) or '«' in tp or '»' in tp:
            erros.append('%s: aspas (latim «%d »%d; tradução “%d ”%d, «%d »%d)'
                         % (r, tf.count('«'), tf.count('»'), tp.count('“'), tp.count('”'), tp.count('«'), tp.count('»')))
        if GREGO.findall(tf) != GREGO.findall(tp):
            erros.append('%s: grego diferente (%s / %s)' % (r, GREGO.findall(tf), GREGO.findall(tp)))
        pf, pp = len(PALAVRA.findall(tf)), len(PALAVRA.findall(tp))
        ff, fp = len(FRASE.findall(tf)), len(FRASE.findall(tp))
        medidas.append({'bloco': r, 'palavras': [pf, pp], 'razao': round(pp / pf, 2) if pf else None, 'frases': [ff, fp]})
        if pf >= MINIMO_RAZAO and not RAZAO[0] <= pp / pf <= RAZAO[1]:
            avisos['%s: razao' % r] = 'palavras %d no latim, %d na tradução (razão %.2f)' % (pf, pp, pp / pf)
        if abs(ff - fp) > 1:
            avisos['%s: frases' % r] = 'frases %d no latim, %d na tradução' % (ff, fp)
        if re.findall(r'\d+', tf) != re.findall(r'\d+', tp):
            avisos['%s: algarismos' % r] = 'algarismos %s no latim, %s na tradução' % (re.findall(r'\d+', tf), re.findall(r'\d+', tp))
        sobra = sorted(set(w.lower() for w in LATINAS.findall(tp)))
        if sobra:
            avisos['%s: latim' % r] = 'palavras latinas na tradução: %s' % ', '.join(sobra)
        fx = ['%s (%d no latim, %d na tradução)' % (nome, len(a.findall(tf)), len(b.findall(tp)))
              for nome, a, b in FORMULAS if len(b.findall(tp)) < len(a.findall(tf))]
        fx += ['%s (no começo do bloco)' % nome for nome, a, b in INICIOS if a.match(tf.strip()) and not b.match(tp.strip())]
        if fx:
            avisos['%s: fórmula' % r] = '; '.join(fx)
    return erros, avisos, medidas


def pasta_de(cod):
    return RASCUNHOS if os.path.exists(os.path.join(RASCUNHOS, cod + '.txt')) else PT


def verificar_espec(cod, espec, pasta=None):
    """Problemas da especificação de conferência (lista vazia: pronta para o registro)."""
    pasta = pasta or pasta_de(cod)
    junta = lambda t: re.sub(r'\s+', ' ', t)
    la, pt = junta(ler(os.path.join(LA, cod + '.txt'))), junta(ler(os.path.join(pasta, cod + '.txt')))
    probs = []
    for i, d in enumerate(espec.get('duvidas', []), 1):
        for k in ('bloco', 'latim', 'traducao', 'nota'):
            if not d.get(k):
                probs.append('dúvida %d: falta «%s»' % (i, k))
        for campo, texto in (('latim', la), ('traducao', pt)):
            for trecho in re.split(r'\s*…\s*', d.get(campo, '')):
                trecho = trecho.strip()
                if trecho and trecho not in texto:
                    probs.append('dúvida %d (%s), %s: não está no texto: «%s»' % (i, d.get('bloco'), campo, trecho[:80]))
    for m in espec.get('mudancas', []):
        if junta(m['depois']) not in pt or junta(m['antes']) in pt:
            probs.append('mudança não aplicada (%s): «%s»' % (m.get('bloco'), m['depois'][:60]))
    erros, avisos, _ = medir(cod, pasta)
    probs += ['erro da ferramenta: %s' % e for e in erros]
    if set(espec.get('exames', {})) != set(avisos):
        probs.append('exames %s ≠ avisos %s' % (sorted(set(espec.get('exames', {})) - set(avisos)),
                                                 sorted(set(avisos) - set(espec.get('exames', {})))))
    mpt, bpt = analisar(ler(os.path.join(pasta, cod + '.txt')))
    _, todos = analisar(ler(os.path.join(LA, cod + '.txt')))
    rot = set(rotular(blocos_do_latim(todos, secoes_parciais(mpt))))
    registrados = {e.get('chave'): e for e in espec.get('erros_de_parma', [])}
    for e in erros_de_parma(int(cod[2:])):
        # o erro se procura no capítulo inteiro: num rascunho parcial, a forma de Parma de um erro de uma seção
        # ainda não traduzida («es», «ei», «2») pode aparecer também, como parte de outra palavra, num bloco já
        # traduzido; o contexto escolhe o bloco certo, e o erro só se cobra se esse bloco estiver no trecho traduzido
        bloco = bloco_do_erro(e, todos, rotular(todos))
        if bloco is None or bloco not in rot:
            continue  # fora do trecho traduzido (rascunho parcial)
        r = registrados.get(e['chave'])
        if not r:
            probs.append('erro de impressão de Parma sem registro (D5): %s «%s» → «%s» (%s)' % (e['chave'], e['parma'], e['a_traducao_le'], bloco))
            continue
        if r.get('bloco') != bloco or r.get('parma') != e['parma'] or r.get('le') != e['a_traducao_le']:
            probs.append('erro de Parma %s registrado com bloco, forma ou leitura diferentes da tabela (%s, «%s», «%s»)'
                         % (e['chave'], bloco, e['parma'], e['a_traducao_le']))
        if not r.get('traducao') or junta(r['traducao']) not in pt or not r.get('nota'):
            probs.append('erro de Parma %s: falta a tradução (literal, do texto) ou a nota' % e['chave'])
    return probs


def registrar(cod, espec, tarefa, data):
    """Grava marcos/revisao-traducao/<cod>.json a partir da especificação."""
    erros, avisos, medidas = medir(cod)
    probs = verificar_espec(cod, espec, PT)
    if erros or probs:
        raise SystemExit('não registrado: %s' % (erros + probs))
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', data):
        raise SystemExit('data AAAA-MM-DD: %r' % data)
    la, pt = ler(os.path.join(LA, cod + '.txt')), ler(os.path.join(PT, cod + '.txt'))
    _, bla = analisar(la)
    rot = rotular(bla)
    R = {'_leia': ('Conferência da tradução portuguesa de um capítulo de %s da Catena Aurea (Etapa 2): a segunda '
                  'leitura com o latim, bloco a bloco, as dúvidas de tradução, os erros de impressão de Parma (D5) '
                  'lidos pela tabela %s/revisao/erros-de-parma.tsv e o exame de cada aviso da verificação '
                  'automática (ferramentas/homilias/catena/traducao.py). Os sha256 prendem a conferência aos dois '
                  'textos: se um deles mudar, a conferência tem de ser refeita.') % (NOME_DO_LIVRO, os.path.basename(M)),
         'capitulo': cod, 'tarefa': tarefa, 'data': data,
         'original': 'latim/%s.txt' % cod, 'traducao': 'portugues/%s.txt' % cod,
         'sha256_original': sha(la), 'sha256_traducao': sha(pt),
         'blocos_conferidos': [r for r, b in zip(rot, bla) if b['tipo'] in TEXTO],
         'mudancas_na_segunda_leitura': espec.get('mudancas', []),
         'duvidas_de_traducao': espec.get('duvidas', []),
         'erros_de_parma': espec.get('erros_de_parma', []),
         'avisos_examinados': {k: {'aviso': avisos[k], 'exame': espec['exames'][k]} for k in sorted(avisos)},
         'medidas': medidas}
    os.makedirs(RT, exist_ok=True)
    with open(os.path.join(RT, cod + '.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(R, ensure_ascii=False, indent=1) + '\n')
    print('%s: mudanças %d, dúvidas %d, erros de Parma %d, avisos %d'
          % (cod, len(R['mudancas_na_segunda_leitura']), len(R['duvidas_de_traducao']), len(R['erros_de_parma']), len(avisos)))


def conferir(cod):
    erros, avisos, _ = medir(cod)
    reg = os.path.join(RT, cod + '.json')
    if not os.path.exists(reg):
        return erros + ['sem conferência registrada (revisao-traducao/%s.json)' % cod]
    R = json.load(open(reg, encoding='utf-8'))
    if R.get('capitulo') != cod:
        erros.append('conferência de outro capítulo: %r' % R.get('capitulo'))
    if R.get('sha256_original') != sha(ler(os.path.join(LA, cod + '.txt'))):
        erros.append('o latim mudou depois da conferência')
    if R.get('sha256_traducao') != sha(ler(os.path.join(PT, cod + '.txt'))):
        erros.append('a tradução mudou depois da conferência')
    exam = R.get('avisos_examinados', {})
    for k, v in avisos.items():
        if not (exam.get(k) or {}).get('exame'):
            erros.append('aviso sem exame registrado: %s (%s)' % (k, v))
    for k in exam:
        if k not in avisos:
            erros.append('aviso registrado que a ferramenta não dá mais: %s' % k)
    _, bla = analisar(ler(os.path.join(LA, cod + '.txt')))
    rot = rotular(bla)
    if R.get('blocos_conferidos') != [r for r, b in zip(rot, bla) if b['tipo'] in TEXTO]:
        erros.append('a conferência não cobre todos os blocos de texto')
    chaves = {e.get('chave') for e in R.get('erros_de_parma', [])}
    for e in erros_de_parma(int(cod[2:])):
        if e['chave'] not in chaves:
            erros.append('erro de impressão de Parma sem registro (D5): %s' % e['chave'])
    return erros


def verificar_diario(cod):
    """Citações das linhas de decisão do diário do tradutor que não estão nos textos (lista vazia: todas literais).

    Linha de decisão: «- mcNN-…| categoria | LA: «…» | PT: «…» | …». Em cada campo, cada trecho entre « » tem de estar
    no texto (latim de trabalho ou tradução, com os espaços juntados); « … » marca um corte."""
    if not os.path.exists(DIARIO_DO_TRADUTOR):
        return ['não há %s' % os.path.relpath(DIARIO_DO_TRADUTOR, RAIZ)]
    m = re.search(r'^## %s\b.*?(?=^## |\Z)' % cod, ler(DIARIO_DO_TRADUTOR), re.M | re.S)
    if not m:
        return ['o diário não tem a seção «## %s»' % cod]
    junta = lambda t: re.sub(r'\s+', ' ', t)
    textos = {'LA': junta(ler(os.path.join(LA, cod + '.txt'))), 'PT': junta(ler(os.path.join(pasta_de(cod), cod + '.txt')))}
    probs = []
    for linha in m.group(0).split('\n'):
        if not linha.startswith('- %s-' % cod):
            continue
        ident = linha.split('|')[0].strip(' -')
        for campo, texto in textos.items():
            c = re.search(r'\|\s*%s:\s*(.*?)\s*(?:\||$)' % campo, linha)
            if not c:
                continue
            for q in re.findall(r'«([^«»]*)»', c.group(1)):
                for trecho in re.split(r'\s*…\s*', q):
                    trecho = trecho.strip()
                    if trecho and trecho not in texto:
                        probs.append('%s, %s: não está no texto: «%s»' % (ident, campo, trecho[:90]))
    return probs


def _ajusta(fragmento, antigo, p, q, depois):
    """O fragmento citado (dúvida, erro de Parma, mudança) depois de trocar antigo[p:q] por «depois»: se ele não toca a
    troca, fica como está; se a contém ou a corta, passa a cobrir a troca inteira, com o texto novo."""
    for parte_ini in [m.start() for m in re.finditer(re.escape(fragmento), antigo)] if fragmento else []:
        fim = parte_ini + len(fragmento)
        if fim <= p or parte_ini >= q:
            continue
        a, b = min(parte_ini, p), max(fim, q)
        return antigo[a:p] + depois + antigo[q:b]
    return fragmento


def aplicar_revisao(cod, correcoes, caminho_espec):
    """Aplica as correções do revisor ao rascunho (marcos/oficina/rascunhos/mcNN.txt) e à especificação, de uma vez.

    Cada correção é {"id", "bloco", "antes", "depois", "motivo"}: «antes» tem de aparecer uma única vez no bloco (a
    linha @ do bloco, com o autor e a indicação, conta como parte dele) e, depois de todas as trocas, em nenhum outro
    lugar do texto (para a mudança registrada poder ser conferida). Cada correção vira uma mudança da especificação,
    com o motivo «id (revisor): …». As citações da especificação (dúvidas, erros de Parma e mudanças já registradas)
    que tocam o trecho trocado passam a citar o texto novo, estendidas até cobrir a troca inteira. Se alguma correção
    não se aplica, ou se a especificação deixa de passar por outro motivo que não os exames, nada é gravado.
    Devolve (problemas, exames que faltam ou sobram)."""
    caminho = os.path.join(RASCUNHOS, cod + '.txt')
    if not os.path.exists(caminho):
        return ['não há %s' % os.path.relpath(caminho, RAIZ)], []
    original, espec_original = ler(caminho), ler(caminho_espec)
    texto = original
    espec = json.loads(espec_original)
    probs = []
    for c in correcoes:
        linhas = texto.split('\n')
        i = 0
        while i < len(linhas) and linhas[i].strip():
            i += 1
        inicios = [k for k in range(i, len(linhas)) if linhas[k].startswith('@')]
        _, blocos = analisar(texto)
        faixas = {r: (a, b) for r, a, b in zip(rotular(blocos), inicios, inicios[1:] + [len(linhas)])}
        if c.get('bloco') not in faixas:
            probs.append('%s: bloco desconhecido %r' % (c.get('id'), c.get('bloco')))
            continue
        a, b = faixas[c['bloco']]
        trecho = '\n'.join(linhas[a:b])
        if trecho.count(c['antes']) != 1:
            probs.append('%s: «antes» aparece %d vez(es) no bloco %s' % (c['id'], trecho.count(c['antes']), c['bloco']))
            continue
        p = len('\n'.join(linhas[:a])) + (1 if a else 0) + trecho.index(c['antes'])
        q = p + len(c['antes'])
        novo = texto[:p] + c['depois'] + texto[q:]
        if novo.count('\n') != texto.count('\n'):
            probs.append('%s: a correção muda o número de linhas' % c['id'])
            continue
        for d in espec.get('duvidas', []) + espec.get('erros_de_parma', []):
            if d.get('traducao'):
                d['traducao'] = ' … '.join(_ajusta(f, texto, p, q, c['depois']) for f in d['traducao'].split(' … '))
        for m in espec.get('mudancas', []):
            m['depois'] = _ajusta(m['depois'], texto, p, q, c['depois'])
        espec.setdefault('mudancas', []).append({'bloco': c['bloco'], 'antes': c['antes'], 'depois': c['depois'],
                                                 'motivo': '%s (revisor): %s' % (c['id'], c['motivo'])})
        texto = novo
    for c in correcoes:
        if c['antes'] in texto:
            probs.append('%s: «antes» continua no texto em outro lugar; use um trecho mais longo' % c['id'])
    if probs:
        return probs, []
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(texto)
    with open(caminho_espec, 'w', encoding='utf-8') as f:
        json.dump(espec, f, ensure_ascii=False, indent=1)
        f.write('\n')
    resto = verificar_espec(cod, espec)
    exames = [x for x in resto if x.startswith('exames ')]
    outros = [x for x in resto if not x.startswith('exames ')]
    if outros:
        with open(caminho, 'w', encoding='utf-8') as f:
            f.write(original)
        with open(caminho_espec, 'w', encoding='utf-8') as f:
            f.write(espec_original)
        return ['nada gravado: %s' % x for x in outros], exames
    return [], exames


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    um_so = cmd in ('aplicar-revisao', 'verificar-diario', 'verificar-espec', 'registrar')
    if len(sys.argv) > 2 or cmd == 'conferir':
        usar_livro(livro_dos_codigos(sys.argv[2:3] if um_so else sys.argv[2:]))
    if cmd == 'aplicar-revisao' and len(sys.argv) == 5:
        probs, exames = aplicar_revisao(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')), sys.argv[4])
        for p in probs:
            print('PROBLEMA', p)
        for p in exames:
            print('EXAMES', p)
        print('%s: %s' % (sys.argv[2], 'correções aplicadas' if not probs else 'nada gravado'))
        sys.exit(1 if probs else 0)
    if cmd == 'verificar-diario' and len(sys.argv) == 3:
        probs = verificar_diario(sys.argv[2])
        for p in probs:
            print('PROBLEMA', p)
        print('%s: diário com %d citação(ões) que não está(ão) nos textos' % (sys.argv[2], len(probs)))
        sys.exit(1 if probs else 0)
    if cmd == 'verificar-espec' and len(sys.argv) == 4:
        probs = verificar_espec(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')))
        for p in probs:
            print('PROBLEMA', p)
        print('%s: especificação com %d problema(s)' % (sys.argv[2], len(probs)))
        sys.exit(1 if probs else 0)
    if cmd == 'registrar' and len(sys.argv) == 6:
        registrar(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')), sys.argv[4], sys.argv[5])
        return
    cods = sys.argv[2:] or (sorted(f[:-4] for f in os.listdir(PT) if f.endswith('.txt')) if os.path.isdir(PT) else [])
    if cmd in ('medir', 'medir-rascunho'):
        pasta = RASCUNHOS if cmd == 'medir-rascunho' else PT
        for c in cods:
            if not os.path.exists(os.path.join(pasta, c + '.txt')):
                print('ERRO %s: não há %s' % (c, os.path.relpath(os.path.join(pasta, c + '.txt'), RAIZ)))
                continue
            erros, avisos, medidas = medir(c, pasta)
            print('== %s: %d blocos de texto; erros %d; avisos %d' % (c, len(medidas), len(erros), len(avisos)))
            for e in erros:
                print('ERRO', e)
            for k, v in avisos.items():
                print('AVISO', k, '—', v)
    elif cmd == 'conferir':
        total = 0
        for c in cods:
            erros = conferir(c)
            total += len(erros)
            for e in erros:
                print('ERRO %s: %s' % (c, e))
        print('tradução: %d capítulo(s) conferido(s) (%s) | erros: %d' % (len(cods), ', '.join(cods), total))
        sys.exit(1 if total else 0)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    main()
