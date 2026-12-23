#!/usr/bin/env python3
"""Etapa 2 (tradução portuguesa): verificação de cada sermão traduzido contra o francês revisto pela edição de 1883.

Compara portugues/vNN.txt com frances/vNN.txt e separa:
  erros  — o que não pode acontecer: estrutura diferente (cabeçalho, epígrafe, parágrafos, notas e a origem de cada
           nota), chamadas de nota fora de lugar, parênteses em número diferente (os de 1883, V11, ficam), «M.F.» ou
           espaçamento francês que sobrou, latim da epígrafe mudado, cabeçalho de metadados errado, tradução ou
           original mudados depois da conferência registrada (revisao-traducao/vNN.json);
  avisos — o que pede uma segunda leitura do trecho: proporção de palavras fora do comum, número de frases
           diferente, «M.F.» sem o «meus irmãos» correspondente, algarismos diferentes, palavra francesa que sobrou,
           abreviatura bíblica francesa nas notas, fórmula fixa que falta ou forma excluída (FORMULAS). Cada aviso tem de estar registrado na conferência, com o exame
           feito («avisos_examinados»); um aviso não registrado é erro.
Uso (na raiz do repositório):
  medir vNN [vNN ...]   mostra as medidas e os avisos de cada sermão (para a conferência)
  medir-rascunho vNN [vNN ...]
                        o mesmo para o rascunho em oficina/rascunhos/vNN.txt (tradução ainda em revisão, fora de
                        portugues/; ver oficina/INSTRUCOES-SONNET.md)
  registrar vNN ESPEC.json TAREFA AAAA-MM-DD
                        grava revisao-traducao/vNN.json para portugues/vNN.txt a partir de uma especificação com as
                        mudanças da segunda leitura, as dúvidas de tradução e o exame de cada aviso («mudancas»,
                        «duvidas», «exames»); recusa se houver erro, se um aviso ficar sem exame ou se uma mudança não
                        estiver no texto
  verificar-espec vNN ESPEC.json
                        confere a especificação antes do registro: cada trecho citado nas dúvidas («frances» e
                        «traducao», com os cortes marcados por « … ») está mesmo nos dois textos; cada mudança está
                        aplicada; os exames cobrem exatamente os avisos. Lê o rascunho de oficina/rascunhos/ se ele
                        existir, senão portugues/
  verificar-diario vNN  confere o diário de trabalho da oficina (oficina/diariologSonnet.md, seção «## vNN»): cada trecho
                        citado nos campos «FR:» e «PT:» das linhas de decisão («- vNN-…») está, letra por letra, no
                        francês e no rascunho (ou em portugues/, se não houver rascunho)
  aplicar-revisao vNN CORRECOES.json ESPEC.json
                        aplica as correções do revisor (lista de {"id", "bloco", "antes", "depois", "motivo"}) ao
                        rascunho e à especificação de uma vez: cada «antes» tem de aparecer uma só vez no bloco; cada
                        correção vira mudança da especificação («id (revisor): motivo»); as dúvidas do bloco passam a
                        citar o texto novo; nada é gravado se uma correção falhar ou desfizer mudança já registrada;
                        no fim, lista os exames de aviso que faltam ou sobram (fluxo da oficina desde o ciclo 4)
  conferir [vNN ...]    confere os sermões traduzidos (todos os de portugues/, se nenhum for dado); erros: 0 é o esperado
"""
import hashlib
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
FR = os.path.join(V, 'frances')
PT = os.path.join(V, 'portugues')
RT = os.path.join(V, 'revisao-traducao')
RASCUNHOS = os.path.join(V, 'oficina', 'rascunhos')

PALAVRA = re.compile(r"[\wÀ-ÖØ-öø-ÿŒœ’'-]+")
FRASE = re.compile(r'[.!?…]+(?:[”"»)\]]|\[\^\d+\])*(?=\s|$)')
CHAMADA = re.compile(r'\[\^(\d+)\]')
MF = re.compile(r'\bM\.\s?F\.')
IRMAOS = re.compile(r'\bmeus irmãos\b', re.I)
ESPACO_FR = re.compile(r'\s[!?;:](?!\S)|“\s|\s”|«\s|\s»')
# palavras francesas que não existem em português (ou quase nunca aparecem num texto português)
FRANCESAS = re.compile(r'\b(les|des|est|nous|vous|dans|avec|sont|cette|leur|leurs|être|été|aussi|très|où|qu’|c’est|n’est|toujours|celui|ceux|ainsi|donc|chez|mêmes?)\b', re.I)
LIVRO_FR = re.compile(r'\b(Matth|MATTH|Joan|JOAN|Luc|LUC|Marc|MARC|Cor|COR|Rom|ROM|Ps|PS|Prov|PROV|Eccli|ECCLI|Apoc|APOC|Hebr|HEBR|Jac|JAC|Petr|PETR|Gal|GAL|Ephes|EPHES|Philip|PHILIP|Coloss|COLOSS|Thess|THESS|Tim|TIM|Is|IS|Jer|JER|Ezech|EZECH|Dan|DAN|Gen|GEN|Exod|EXOD|Levit|LEVIT|Num|NUM|Deut|DEUT|Reg|REG|Sap|SAP|Eccl|ECCL|Tob|TOB|Act|ACT|Osee|OSEE)\.\s*,?\s*[IVXLC]+\b')
RAZAO = (0.85, 1.40)
# Fórmulas fixas (INSTRUCOES-SONNET.md, 6.3; TRADUCAO.md; DIARIO-DA-TRADUCAO.md): em cada bloco, o francês dá a fórmula
# tantas vezes, e a tradução tem de trazer a forma fixada pelo menos outras tantas. As variantes aceitas são as que os
# sermões aprovados já usam (v09 «grave pecado mortal», v23 «pecado mortal grave», v17 e v28 «se conta», v27 «Como!»)
# e a que nomeia quem conta (v30 «Conta o Papa Pio II»).
FORMULAS = (
    ('«Hélas» → «Ai,»', re.compile(r'\bhélas\b', re.I), re.compile(r'\bai,', re.I)),
    ('«Eh bien» → «Pois bem,»', re.compile(r'\beh bien\b', re.I), re.compile(r'\bpois bem,', re.I)),
    ('«Eh quoi» → «Como,»', re.compile(r'\beh quoi\b', re.I), re.compile(r'\bcomo[,!]', re.I)),
    ('«gros péché» → «pecado grave»', re.compile(r'\bgros(?:ses)? péchés?', re.I), re.compile(r'\bpecados? (?:mortal |mortais |mais )?graves?\b|\bgraves? pecados?', re.I)),
    ('«cabaret» → «taberna»', re.compile(r'\bcabarets?\b', re.I), re.compile(r'\btabernas?\b', re.I)),
    ('«curé» → «pároco»', re.compile(r'\bcurés?\b(?! d’Ars)', re.I), re.compile(r'\bpárocos?\b', re.I)),
    ('«Il est rapporté» → «Conta-se»', re.compile(r'\bil est rapporté\b', re.I), re.compile(r'\bconta(?:-se)?\b|\bse conta\b', re.I)),
    ('«dans la vue de» → «com a intenção de» ou «em vista de»', re.compile(r'\bdans la (?:seule )?vue de\b', re.I), re.compile(r'\bintenção de\b|\bem vista de\b', re.I)),
)
# formas que a tradução não usa (6.3): a exclamação depois de «Ai» e de «Pois bem», «com a vista de», «por graça»,
# «taverna», «soldo», «Refere-se», «Eh quê», «grande pecado mortal»
FORMAS_EXCLUIDAS = re.compile(r'\b[Aa]i!|\b[Pp]ois bem!|\bcom a (?:só |única )?vista d|\bpor graça\b|\btavernas?\b|\bsoldos?\b|\bRefere-se\b|\bEh!? quê\b|\bgrandes? pecados? mortais\b', re.I)
# o v07 (tarefa 2-03) foi aprovado antes de a regra de «en grâce» ser fixada no v11; o seu «por graça» (§1, §20) fica,
# porque decisão aprovada não se reabre
FORMULAS_ANTERIORES = {('v07', 'paragrafo 1'), ('v07', 'paragrafo 20')}


def formulas(cod, f, tf, tp):
    """Fórmulas fixas que faltam no bloco e formas excluídas que aparecem; lista vazia se o bloco está em ordem."""
    if f['tipo'] not in ('paragrafo', 'nota') or (cod, chave(f)) in FORMULAS_ANTERIORES:
        return []
    faltam = []
    for nome, a, b in FORMULAS:
        nf, np_ = len(a.findall(tf)), len(b.findall(tp))
        if nf > np_:
            faltam.append('%s (%d no francês, %d na tradução)' % (nome, nf, np_))
    faltam += ['forma excluída %r' % m.group(0) for m in FORMAS_EXCLUIDAS.finditer(tp)]
    return faltam


def ler(caminho):
    with open(caminho, encoding='utf-8') as f:
        return f.read()


def sha(texto):
    return hashlib.sha256(texto.encode('utf-8')).hexdigest()


def analisar(texto):
    """Cabeçalho de metadados (linhas @chave valor antes do primeiro bloco) e blocos (@tipo [arg] + linhas)."""
    meta, blocos, atual = {}, [], None
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas) and linhas[i].strip():
        m = re.match(r'@(\S+)\s*(.*)$', linhas[i])
        if not m:
            raise ValueError('linha de metadados sem @: %r' % linhas[i])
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


def chave(b):
    return '%s %s' % (b['tipo'], b['arg']) if b['arg'] else b['tipo']


def latim_da_epigrafe(f, p):
    """Índices das linhas latinas da epígrafe: a primeira e, logo em seguida, as que reproduzem letra por letra
    o começo da linha francesa correspondente (a edição às vezes continua o latim numa segunda linha e emenda
    nela o começo da tradução francesa, como em v06). A última linha (a referência) nunca é latim."""
    if f['tipo'] != 'epigrafe' or len(f['linhas']) < 3:
        return set()
    lat = {0}
    for i in range(1, len(f['linhas']) - 1):
        a, b = p['linhas'][i].strip(), f['linhas'][i].strip()
        if i - 1 in lat and a and (a == b or b.startswith(a + ' ')):
            lat.add(i)
    return lat


def medir(cod, pasta_pt=PT):
    """Erros e avisos de um sermão; cada aviso tem uma chave estável («bloco: tipo»)."""
    fr_txt, pt_txt = ler(os.path.join(FR, cod + '.txt')), ler(os.path.join(pasta_pt, cod + '.txt'))
    mfr, bfr = analisar(fr_txt)
    mpt, bpt = analisar(pt_txt)
    erros, avisos, medidas = [], {}, []
    # metadados
    for k, v in (('sermao', cod), ('tomo', mfr.get('tomo')), ('ordem-no-tomo', mfr.get('ordem-no-tomo')), ('lingua', 'pt-BR')):
        if mpt.get(k) != v:
            erros.append('metadado @%s: %r (esperado %r)' % (k, mpt.get(k), v))
    if not (mpt.get('original') or '').startswith('frances/%s.txt' % cod):
        erros.append('metadado @original não aponta para frances/%s.txt' % cod)
    for k in ('traducao', 'conferencia'):
        if not mpt.get(k):
            erros.append('metadado @%s ausente' % k)
    # blocos: a mesma sequência
    if [chave(b) for b in bfr] != [chave(b) for b in bpt]:
        erros.append('sequência de blocos diferente: %s' % sorted(set(map(chave, bfr)) ^ set(map(chave, bpt))))
        return erros, avisos, medidas
    for f, p in zip(bfr, bpt):
        k = chave(f)
        tf, tp = '\n'.join(f['linhas']), '\n'.join(p['linhas'])
        if f['tipo'] in ('cabecalho', 'epigrafe') and len(f['linhas']) != len(p['linhas']):
            erros.append('%s: %d linhas no francês, %d na tradução' % (k, len(f['linhas']), len(p['linhas'])))
        if f['tipo'] == 'epigrafe' and len(f['linhas']) >= 3:
            if f['linhas'][0] != p['linhas'][0]:
                erros.append('%s: o latim (primeira linha) mudou' % k)
            if not re.fullmatch(r'\(.+\)(?:\[\^\d+\])*', p['linhas'][-1].strip()):  # a chamada de nota depois da referência (v20) é permitida
                erros.append('%s: a referência (última linha) não está entre parênteses' % k)
        if CHAMADA.findall(tf) != CHAMADA.findall(tp):
            erros.append('%s: chamadas de nota diferentes (%s / %s)' % (k, CHAMADA.findall(tf), CHAMADA.findall(tp)))
        if (tf.count('('), tf.count(')')) != (tp.count('('), tp.count(')')):
            erros.append('%s: parênteses diferentes (%d/%d no francês, %d/%d na tradução)' % (k, tf.count('('), tf.count(')'), tp.count('('), tp.count(')')))
        # na epígrafe, o latim é copiado como está na edição e fica fora das verificações do português
        lat = latim_da_epigrafe(f, p)
        if lat:
            for i in range(1, len(f['linhas']) - 1):
                if i not in lat and len(os.path.commonprefix([p['linhas'][i].strip(), f['linhas'][i].strip()])) >= 12:
                    erros.append('%s: a linha %d começa como o latim da edição mas não o reproduz letra por letra' % (k, i + 1))
        tp_pt = '\n'.join(l for i, l in enumerate(p['linhas']) if i not in lat)
        if MF.search(tp):
            erros.append('%s: «M.F.» na tradução' % k)
        m = ESPACO_FR.search(tp_pt)
        if m:
            erros.append('%s: espaçamento francês na tradução: %r' % (k, tp_pt[max(0, m.start() - 15):m.end() + 5]))
        if f['tipo'] == 'paragrafo':
            pf, pp = len(PALAVRA.findall(tf)), len(PALAVRA.findall(tp))
            ff, fp = len(FRASE.findall(tf)), len(FRASE.findall(tp))
            nmf, nir = len(MF.findall(tf)), len(IRMAOS.findall(tp))
            medidas.append({'bloco': k, 'palavras': [pf, pp], 'razao': round(pp / pf, 2) if pf else None, 'frases': [ff, fp], 'mf_irmaos': [nmf, nir]})
            if pf and not RAZAO[0] <= pp / pf <= RAZAO[1]:
                avisos['%s: razao' % k] = 'palavras %d no francês, %d na tradução (razão %.2f)' % (pf, pp, pp / pf)
            if abs(ff - fp) > 1:
                avisos['%s: frases' % k] = 'frases %d no francês, %d na tradução' % (ff, fp)
            if nmf != nir:
                avisos['%s: meus irmãos' % k] = '«M.F.» %d no francês, «meus irmãos» %d na tradução' % (nmf, nir)
            if re.findall(r'\d+', tf) != re.findall(r'\d+', tp):
                avisos['%s: algarismos' % k] = 'algarismos %s no francês, %s na tradução' % (re.findall(r'\d+', tf), re.findall(r'\d+', tp))
        fr_rest = sorted(set(w.lower() for w in FRANCESAS.findall(tp_pt)))
        if fr_rest:
            avisos['%s: francês' % k] = 'palavras francesas na tradução: %s' % ', '.join(fr_rest)
        fx = formulas(cod, f, tf, tp_pt)
        if fx:
            avisos['%s: fórmula' % k] = 'fórmulas fixas (6.3): %s' % '; '.join(fx)
        if f['tipo'] == 'nota' and LIVRO_FR.search(tp):
            avisos['%s: abreviatura' % k] = 'abreviatura bíblica francesa: %r' % LIVRO_FR.search(tp).group(0)
    return erros, avisos, medidas


def conferir(cod):
    erros, avisos, _ = medir(cod)
    reg = os.path.join(RT, cod + '.json')
    if not os.path.exists(reg):
        return erros + ['sem registro de conferência (revisao-traducao/%s.json)' % cod]
    R = json.load(open(reg, encoding='utf-8'))
    if R.get('sermao') != cod:
        erros.append('registro de conferência de outro sermão: %r' % R.get('sermao'))
    if R.get('sha256_original') != sha(ler(os.path.join(FR, cod + '.txt'))):
        erros.append('o francês mudou depois da conferência')
    if R.get('sha256_traducao') != sha(ler(os.path.join(PT, cod + '.txt'))):
        erros.append('a tradução mudou depois da conferência')
    exam = R.get('avisos_examinados', {})
    for k, v in avisos.items():
        if k not in exam:
            erros.append('aviso não examinado: %s (%s)' % (k, v))
        elif not exam[k].get('exame'):
            erros.append('aviso sem exame registrado: %s' % k)
    for k in exam:
        if k not in avisos:
            erros.append('aviso registrado que a ferramenta não dá mais: %s' % k)
    _, bfr = analisar(ler(os.path.join(FR, cod + '.txt')))
    npar = sum(1 for b in bfr if b['tipo'] == 'paragrafo')
    if R.get('paragrafos_conferidos') != list(range(1, npar + 1)):
        erros.append('conferência não cobre os %d parágrafos' % npar)
    return erros


def registrar(cod, espec, tarefa, data):
    """Grava revisao-traducao/<cod>.json a partir da especificação (mudanças, dúvidas, exames dos avisos)."""
    erros, avisos, medidas = medir(cod)
    if erros:
        raise SystemExit('erros: %s' % erros)
    if set(espec['exames']) != set(avisos):
        raise SystemExit('exames %s ≠ avisos %s' % (sorted(espec['exames']), sorted(avisos)))
    fr, pt = ler(os.path.join(FR, cod + '.txt')), ler(os.path.join(PT, cod + '.txt'))
    for m in espec['mudancas']:
        if m['depois'] not in pt or m['antes'] in pt:
            raise SystemExit('mudança não aplicada: %s' % m)
    for d in espec['duvidas']:
        if not all(d.get(k) for k in ('bloco', 'frances', 'traducao', 'nota')):
            raise SystemExit('dúvida incompleta: %s' % d)
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', data):
        raise SystemExit('data AAAA-MM-DD: %r' % data)
    _, blocos = analisar(fr)
    modelo = json.load(open(os.path.join(RT, 'v05.json'), encoding='utf-8'))
    R = {'_leia': modelo['_leia'], 'sermao': cod, 'tarefa': tarefa, 'data': data,
         'original': 'frances/%s.txt' % cod, 'traducao': 'portugues/%s.txt' % cod,
         'sha256_original': sha(fr), 'sha256_traducao': sha(pt), 'como': modelo['como'],
         'paragrafos_conferidos': list(range(1, sum(b['tipo'] == 'paragrafo' for b in blocos) + 1)),
         'notas_conferidas': list(range(1, sum(b['tipo'] == 'nota' for b in blocos) + 1)),
         'mudancas_na_segunda_leitura': espec['mudancas'],
         'duvidas_de_traducao': espec['duvidas'],
         'avisos_examinados': {k: {'aviso': avisos[k], 'exame': espec['exames'][k]} for k in sorted(avisos)},
         'medidas': medidas}
    with open(os.path.join(RT, cod + '.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(R, ensure_ascii=False, indent=1) + '\n')
    print('%s: mudanças %d, dúvidas %d, avisos %d' % (cod, len(espec['mudancas']), len(espec['duvidas']), len(avisos)))


def verificar_espec(cod, espec):
    """Problemas da especificação de conferência (lista vazia: pronta para o registro)."""
    pasta = RASCUNHOS if os.path.exists(os.path.join(RASCUNHOS, cod + '.txt')) else PT
    junta = lambda t: re.sub(r'\s+', ' ', t)
    fr, pt = junta(ler(os.path.join(FR, cod + '.txt'))), junta(ler(os.path.join(pasta, cod + '.txt')))
    probs = []
    for i, d in enumerate(espec.get('duvidas', []), 1):
        for k in ('bloco', 'frances', 'traducao', 'nota'):
            if not d.get(k):
                probs.append('dúvida %d: falta «%s»' % (i, k))
        for campo, texto in (('frances', fr), ('traducao', pt)):
            for trecho in re.split(r'\s*…\s*| / ', d.get(campo, '')):
                trecho = trecho.strip()
                if trecho and trecho not in texto:
                    probs.append('dúvida %d (%s), %s: não está no texto: «%s»' % (i, d.get('bloco'), campo, trecho[:80]))
    for m in espec.get('mudancas', []):
        if junta(m['depois']) not in pt or junta(m['antes']) in pt:
            probs.append('mudança não aplicada (%s): «%s»' % (m.get('bloco'), m['depois'][:60]))
    _, avisos, _ = medir(cod, pasta)
    if set(espec.get('exames', {})) != set(avisos):
        probs.append('exames %s ≠ avisos %s' % (sorted(espec.get('exames', {})), sorted(avisos)))
    return probs


def verificar_diario(cod):
    """Citações das linhas de decisão do diário de trabalho que não estão nos textos (lista vazia: todas literais)."""
    diario = ler(os.path.join(V, 'oficina', 'diariologSonnet.md'))
    m = re.search(r'^## %s\b.*?(?=^## |\Z)' % cod, diario, re.M | re.S)
    if not m:
        return ['o diário não tem a seção «## %s»' % cod]
    pasta = RASCUNHOS if os.path.exists(os.path.join(RASCUNHOS, cod + '.txt')) else PT
    junta = lambda t: re.sub(r'\s+', ' ', t)
    textos = {'FR': junta(ler(os.path.join(FR, cod + '.txt'))), 'PT': junta(ler(os.path.join(pasta, cod + '.txt')))}
    probs = []
    for linha in m.group(0).split('\n'):
        if not linha.startswith('- %s-' % cod):
            continue
        ident = linha.split('|')[0].strip(' -')
        for campo, texto in textos.items():
            c = re.search(r'\|\s*%s:\s*(.*?)\s*\|' % campo, linha)
            if not c:
                continue
            for q in re.findall(r'«([^«»]*)»', c.group(1)):
                for trecho in re.split(r'\s*…\s*| / ', q):
                    trecho = trecho.strip()
                    if trecho and trecho not in texto:
                        nota = ' (apóstrofo reto: o texto usa ’)' if "'" in trecho and trecho.replace("'", '’') in texto else ''
                        probs.append('%s, %s: não está no texto: «%s»%s' % (ident, campo, trecho[:90], nota))
    return probs


def aplicar_revisao(cod, correcoes, caminho_espec):
    """Aplica as correções do revisor ao rascunho (oficina/rascunhos/vNN.txt) e à especificação, de uma vez.

    Cada correção é {"id", "bloco", "antes", "depois", "motivo"}; «antes» tem de aparecer uma única vez no bloco. Vira
    mudança da especificação, com o motivo «id (revisor): …», e as dúvidas do mesmo bloco que citam «antes» passam a
    citar «depois». Uma correção que cai inteira dentro do «depois» de uma mudança já registrada acerta esse «depois»
    e fica anotada no motivo dela. Se uma correção não se aplica, ou se o resultado desfaz uma mudança já registrada
    (ou a deixa ambígua, com o «antes» de volta em algum ponto do texto), nada é gravado.
    Devolve (problemas que impediram a gravação, exames que faltam ou sobram depois da gravação)."""
    caminho = os.path.join(RASCUNHOS, cod + '.txt')
    if not os.path.exists(caminho):
        return ['não há %s' % os.path.relpath(caminho, RAIZ)], []
    texto = ler(caminho)
    espec = json.load(open(caminho_espec, encoding='utf-8'))
    junta = lambda t: re.sub(r'\s+', ' ', t)
    probs, novas = [], []
    for c in correcoes:
        falta = [k for k in ('id', 'bloco', 'antes', 'depois', 'motivo') if not c.get(k)]
        if falta:
            probs.append('%s: falta %s' % (c.get('id', '?'), ', '.join(falta)))
            continue
        linhas = texto.split('\n')
        ini = [i for i, l in enumerate(linhas) if l.strip() == '@' + c['bloco']]
        if len(ini) != 1:
            probs.append('%s: o bloco «%s» não está no rascunho' % (c['id'], c['bloco']))
            continue
        fim = next((j for j in range(ini[0] + 1, len(linhas)) if linhas[j].startswith('@')), len(linhas))
        corpo = '\n'.join(linhas[ini[0] + 1:fim])
        n = corpo.count(c['antes'])
        if n != 1:
            probs.append('%s (%s): «%s» aparece %d vez(es) no bloco' % (c['id'], c['bloco'], c['antes'][:60], n))
            continue
        linhas[ini[0] + 1:fim] = corpo.replace(c['antes'], c['depois']).split('\n')
        texto = '\n'.join(linhas)
        # correção dentro de uma mudança já registrada (da segunda leitura ou de correção anterior): o «depois» dela
        # passa a ser o texto corrigido, com a correção anotada no motivo
        for m in espec.get('mudancas', []) + novas:
            if m['bloco'] == c['bloco'] and c['antes'] in m['depois']:
                m['depois'] = m['depois'].replace(c['antes'], c['depois'])
                m['motivo'] += ' [«depois» acertado por %s]' % c['id']
        novas.append({'bloco': c['bloco'], 'antes': c['antes'], 'depois': c['depois'],
                      'motivo': '%s (revisor): %s' % (c['id'], c['motivo'])})
        for d in espec.get('duvidas', []):
            if d.get('bloco') == c['bloco'] and c['antes'] in d.get('traducao', ''):
                d['traducao'] = d['traducao'].replace(c['antes'], c['depois'])
    pt = junta(texto)
    for m in espec.get('mudancas', []) + novas:
        if junta(m['depois']) not in pt or junta(m['antes']) in pt:
            probs.append('mudança desfeita ou ambígua depois das correções (%s): «%s» → «%s»'
                         % (m['bloco'], m['antes'][:50], m['depois'][:50]))
    if probs:
        return probs, []
    espec['mudancas'] = espec.get('mudancas', []) + novas
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(texto)
    with open(caminho_espec, 'w', encoding='utf-8') as f:
        f.write(json.dumps(espec, ensure_ascii=False, indent=1) + '\n')
    _, avisos, _ = medir(cod, RASCUNHOS)
    exames = set(espec.get('exames', {}))
    return [], ['falta o exame de «%s» (%s)' % (k, avisos[k]) for k in sorted(set(avisos) - exames)] + \
               ['sobra o exame de «%s» (o aviso não aparece mais)' % k for k in sorted(exames - set(avisos))]


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'aplicar-revisao':
        if len(sys.argv) != 5:
            print(__doc__)
            sys.exit(2)
        probs, exames = aplicar_revisao(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')), sys.argv[4])
        for p in probs:
            print('PROBLEMA', p)
        for e in exames:
            print('EXAME', e)
        print('%s: %s' % (sys.argv[2], 'nada gravado, %d problema(s)' % len(probs) if probs else
                         'correções aplicadas ao rascunho e à especificação; %d exame(s) a acertar' % len(exames)))
        sys.exit(1 if probs else 0)
    if cmd == 'verificar-diario':
        probs = verificar_diario(sys.argv[2])
        for p in probs:
            print('PROBLEMA', p)
        print('%s: diário com %d citação(ões) que não estão nos textos' % (sys.argv[2], len(probs)))
        sys.exit(1 if probs else 0)
    if cmd == 'verificar-espec':
        probs = verificar_espec(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')))
        for p in probs:
            print('PROBLEMA', p)
        print('%s: especificação com %d problema(s)' % (sys.argv[2], len(probs)))
        sys.exit(1 if probs else 0)
    if cmd == 'registrar':
        if len(sys.argv) != 6:
            print(__doc__)
            sys.exit(2)
        registrar(sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8')), sys.argv[4], sys.argv[5])
        return
    cods = sys.argv[2:] or sorted(f[:-4] for f in os.listdir(PT) if f.endswith('.txt'))
    if cmd in ('medir', 'medir-rascunho'):
        for c in cods:
            pasta = RASCUNHOS if cmd == 'medir-rascunho' else PT
            if not os.path.exists(os.path.join(pasta, c + '.txt')):
                print('ERRO %s: não há %s' % (c, os.path.relpath(os.path.join(pasta, c + '.txt'), RAIZ)))
                continue
            erros, avisos, medidas = medir(c, pasta)
            print('== %s: %d parágrafos; erros %d; avisos %d' % (c, len(medidas), len(erros), len(avisos)))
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
        print('tradução: %d sermões conferidos (%s) | erros: %d' % (len(cods), ', '.join(cods), total))
        sys.exit(1 if total else 0)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    main()
