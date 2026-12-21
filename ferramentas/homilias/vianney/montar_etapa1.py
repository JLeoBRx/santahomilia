#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Etapa 1 de Vianney: monta, a partir da extração da transcrição de 1893 e da
conferência com a edição de 1883, os arquivos do repositório:

  dados/homilias/vianney/catalogo.json       os 85 sermões
  dados/homilias/vianney/frances/vNN.txt     texto francês de cada sermão
  dados/homilias/vianney/frances/v00-*.txt   aprovações e prefácio da edição de 1893
  dados/homilias/vianney/colacao-1883.json   diferenças entre a transcrição e a edição de 1883
  dados/homilias/vianney/COLACAO.md          relatório legível da conferência
  dados/homilias/vianney/sumario.json        sumário (85 sermões)

Uso:
  python3 ferramentas/homilias/vianney/montar_etapa1.py <extraido.json> <colacao.json> <pasta-das-transcricoes-word>

<extraido.json>: saída de extrair_transcricao.py; <colacao.json>: saída de colacionar_1883.py.
O texto é o da transcrição (texto de trabalho): este script não troca palavras.
As leituras de 1883 que divergem ficam listadas em colacao-1883.json para a revisão.
"""
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
V = os.path.join(RAIZ, 'dados', 'homilias', 'vianney')
INEDITOS = {'v14': 'tomo 1', 'v17': 'tomo 1', 'v80': 'tomo 4', 'v81': 'tomo 4', 'v82': 'tomo 4', 'v83': 'tomo 4', 'v84': 'tomo 4', 'v85': 'tomo 4'}
RESSALVA_V1 = 'Sermão inédito da edição de 1893 (não está na de 1883): conferido só com transcrição (decisão V1). Se aparecer uma digitalização da edição de 1893 (ou de 1901, 1908, 1925), conferir e retirar esta ressalva.'


def norm(t):
    t = unicodedata.normalize('NFD', t.lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn').replace('œ', 'oe').replace('æ', 'ae')


def eh_frente(x):
    c = ' '.join(x['cabecalho'])
    return (any(k in c for k in ['TABLE DES MATI', 'PRÉFACE', 'IMPRIMATUR', 'Publiés par les soins'])
            or x['cabecalho'][:1] == ['SERMONS'] or not x['paragrafos'])


def sem_marcas(t):
    return re.sub(r'\[\^[\d.?]+\]', '', t).strip()


def titulo_de(cab):
    linhas = [sem_marcas(l) for l in cab if sem_marcas(l)]
    for l in linhas:
        if re.match(r"(Sur|SUR|Du |Délai|Le péché|Nécessité|Devoirs|L’Abstinence)", l):
            return l
    if any('Ascension' in l for l in linhas):
        return 'Pour le jour de l’Ascension'
    if any('Fête-Dieu' in l for l in linhas):
        return 'Pour le jour de la Fête-Dieu'
    return linhas[-1] if linhas else ''


def ocasiao_de(cab):
    linhas = [sem_marcas(l) for l in cab if sem_marcas(l)]
    if not linhas:
        return ''
    o = linhas[0]
    if o in ('SERMONS INÉDITS',):
        o = linhas[1] if len(linhas) > 1 else o
    if o == 'Pour le jour de':
        o = ' '.join(linhas[:2])
    return o


def reparagrafar(paragrafos, inicios):
    """acrescenta quebras de parágrafo onde começam os parágrafos indicados (4 primeiras palavras,
    sem numeral de seção); as quebras que a transcrição já tem continuam"""
    texto = ' '.join(paragrafos)
    existentes, pos = [], 0
    for p in paragrafos:
        existentes.append(pos)
        pos += len(p) + 1
    toks = [(m.start(), norm(m.group(0))) for m in re.finditer(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+", re.sub(r'\[\^[\d.?]+\]', lambda m: ' ' * len(m.group(0)), texto))]
    palavras = [w for _, w in toks]
    cortes, a_partir = [], 0
    achados = 0
    for ini in inicios:
        alvo = [w for w in ini.split() if w not in ('i', 'ii', 'iii', 'iv', 'v')][:4]
        if len(alvo) < 3:
            continue
        for k in range(a_partir, len(palavras) - len(alvo) + 1):
            if palavras[k:k + len(alvo)] == alvo:
                ini_par = toks[k][0]
                # recua até o numeral de seção que abre o parágrafo ("I. –", "II –"), se houver
                antes = texto[max(0, ini_par - 8):ini_par]
                m = re.search(r'(?:^|\s)([IVX]+\.?\s*[–-]?\s*)$', antes)
                if m:
                    ini_par -= len(m.group(1))
                cortes.append(ini_par)
                achados += 1
                a_partir = k + 1
                break
    cortes = sorted(set([0] + existentes + cortes))
    partes = [texto[cortes[i]:(cortes[i + 1] if i + 1 < len(cortes) else len(texto))].strip() for i in range(len(cortes))]
    return [p for p in partes if p], achados, len(inicios)


def renumerar_notas(item):
    """[^pag.n] -> [^1], [^2]... na ordem em que aparecem; notas sem chamada ficam no fim"""
    corpo = '\n'.join(item['cabecalho'] + item['epigrafe'] + item['paragrafos'])
    ordem = []
    for k in re.findall(r'\[\^([\d.]+)\]', corpo):
        if k not in ordem:
            ordem.append(k)
    mapa = {k: str(i) for i, k in enumerate([k for k in ordem if k in item['notas']], 1)}
    sem_nota = [k for k in ordem if k not in item['notas']]
    def troca(t):
        return re.sub(r'\[\^([\d.]+)\]', lambda m: '[^%s]' % mapa[m.group(1)] if m.group(1) in mapa else '[^?]', t)
    notas = [(mapa[k], item['notas'][k]) for k in ordem if k in mapa]
    sem_chamada = [item['notas'][k] for k in item['notas'] if k not in mapa]
    return troca, notas, sem_chamada, sem_nota


def bloco(nome, linhas):
    return ['', '@' + nome] + [l for l in linhas if l.strip()]


def main():
    extraido = json.load(open(sys.argv[1], encoding='utf-8'))
    colacao = {c['codigo']: c for c in json.load(open(sys.argv[2], encoding='utf-8'))}
    pasta_word = sys.argv[3]
    restaur = json.load(open(os.path.join(V, 'paragrafacao-restaurada.json'), encoding='utf-8'))['sermoes']
    sermoes = [x for x in extraido if not eh_frente(x)]
    frente = [x for x in extraido if eh_frente(x)]
    assert len(sermoes) == 85, len(sermoes)
    os.makedirs(os.path.join(V, 'frances'), exist_ok=True)
    # não reescreve textos já revistos pela edição de 1883 (revisao_1883.py): a revisão se perderia
    revistos = [f for f in os.listdir(os.path.join(V, 'frances'))
                if '@conferencia revisto' in open(os.path.join(V, 'frances', f), encoding='utf-8').read(2000)]
    if revistos and '--sobrescrever-revistos' not in sys.argv:
        sys.exit('frances/ tem %d textos já revistos por 1883 (%s...); use --sobrescrever-revistos só para refazer tudo e reaplicar as decisões' % (len(revistos), ', '.join(sorted(revistos)[:3])))
    catalogo, problemas = [], []
    ordem_tomo = Counter()
    for i, x in enumerate(sermoes, 1):
        cod = 'v%02d' % i
        ordem_tomo[x['tomo']] += 1
        paragrafos = x['paragrafos']
        restaurado = None
        if cod in restaur:
            corpo = [p for p in paragrafos if not p.startswith('@@')]
            novos, achados, pedidos = reparagrafar(corpo, restaur[cod]['inicios'])
            paragrafos = novos
            restaurado = {'fonte_da_divisao': restaur[cod]['pagina'], 'inicios_achados': achados, 'inicios_pedidos': pedidos}
        troca, notas, sem_chamada, sem_nota = renumerar_notas(dict(x, paragrafos=paragrafos))
        if sem_chamada or sem_nota:
            problemas.append({'codigo': cod, 'notas_sem_chamada': len(sem_chamada), 'chamadas_sem_nota': len(sem_nota)})
        ined = cod in INEDITOS
        c = colacao.get(cod)
        linhas = ['@sermao ' + cod, '@tomo %d' % x['tomo'], '@ordem-no-tomo %d' % ordem_tomo[x['tomo']],
                  '@edicao-de-referencia ' + ('1893 (sermão inédito; não está na edição de 1883)' if ined else '1883'),
                  '@texto-de-trabalho transcrição digitada da edição de 1893 (uso interno)',
                  '@conferencia ' + ('só com transcrição (decisão V1)' if ined else 'com a edição de 1883: diferenças em colacao-1883.json (revisão pendente)')]
        if ined:
            linhas.append('@ressalva ' + RESSALVA_V1)
        if restaurado:
            linhas.append('@paragrafos divisão em parágrafos restaurada (a transcrição não a marca neste sermão); ver paragrafacao-restaurada.json')
        linhas += bloco('cabecalho', [troca(l) for l in x['cabecalho']])
        if x['epigrafe']:
            linhas += bloco('epigrafe', [troca(l) for l in x['epigrafe']])
        n = 0
        for p in paragrafos:
            if p.startswith('@@SECAO '):
                linhas += ['', '@secao', troca(p[8:])]
                continue
            n += 1
            linhas += ['', '@paragrafo %d' % n, troca(p)]
        for k, t in notas:
            linhas += ['', '@nota %s' % k, t]
        for t in sem_chamada:
            linhas += ['', '@nota-sem-chamada', t]
        open(os.path.join(V, 'frances', cod + '.txt'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
        palavras = len(re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+", ' '.join(paragrafos)))
        item = OrderedDict([
            ('codigo', cod), ('tomo', x['tomo']), ('ordem_no_tomo', ordem_tomo[x['tomo']]),
            ('ocasiao', ocasiao_de(x['cabecalho'])), ('titulo', titulo_de(x['cabecalho'])),
            ('cabecalho', [sem_marcas(l) for l in x['cabecalho'] if sem_marcas(l)]),
            ('inedito', ined), ('edicao_de_referencia', '1893' if ined else '1883'),
            ('paginas_1883_pdf', c['paginas_1883_pdf'] if c else None),
            ('paginas_transcricao', x['paginas_transcricao']),
            ('paragrafos', n), ('notas', len(notas)), ('palavras', palavras),
            ('arquivo', 'homilias/vianney/frances/' + cod),
        ])
        if ined:
            item['ressalva'] = RESSALVA_V1
        if restaurado:
            item['paragrafacao_restaurada'] = restaurado
        if c:
            cont = Counter(it['tipo'] for it in c['itens'])
            item['colacao_1883'] = OrderedDict([('cobertura', c['cobertura']), ('diferencas', sum(cont.values())), ('por_tipo', dict(sorted(cont.items())))])
        catalogo.append(item)
    # páginas iniciais da edição de 1893 (aprovações e prefácio)
    for x in frente:
        cab = ' '.join(x['cabecalho'])
        nome = 'v00-prefacio-1893' if 'PRÉFACE' in cab else 'v00-aprovacoes-1893' if 'IMPRIMATUR' in cab else None
        if not nome:
            continue
        troca, notas, sem_chamada, _ = renumerar_notas(x)
        linhas = ['@texto ' + ('prefácio' if 'prefacio' in nome else 'imprimatur e aprovações') + ' da edição de 1893 (Saint-Antoine, Isère, 4/08/1893)' if 'prefacio' in nome else '@texto imprimatur (8/09/1893) e aprovações da edição de 1893',
                  '@texto-de-trabalho transcrição digitada da edição de 1893 (uso interno)']
        linhas += bloco('cabecalho', [troca(l) for l in x['cabecalho']])
        for n, p in enumerate(x['paragrafos'], 1):
            linhas += ['', '@paragrafo %d' % n, troca(p)]
        for k, t in notas:
            linhas += ['', '@nota %s' % k, t]
        open(os.path.join(V, 'frances', nome + '.txt'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
    cat = OrderedDict([
        ('_leia', ['Catálogo dos 85 sermões de São João Maria Vianney (Etapa 1). Gerado por ferramentas/homilias/vianney/montar_etapa1.py; não editar à mão.',
                   'Ordem e numeração (v01–v85): as da edição de 1893, igual à de 1883 com os 8 inéditos de 1893 nos seus lugares (v14 e v17 no tomo 1; v80–v85 no fim do tomo 4).',
                   'paginas_1883_pdf: páginas do sermão no PDF da digitalização de 1883 (Bibliothèque Saint Libère), achadas pela conferência; paginas_transcricao: páginas na transcrição de trabalho (uso interno).',
                   'colacao_1883: resumo da conferência palavra por palavra com a edição de 1883 (lista completa em colacao-1883.json).']),
        ('sermoes', catalogo), ('problemas_de_notas', problemas)])
    json.dump(cat, open(os.path.join(V, 'catalogo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # diferenças com 1883
    dif = OrderedDict([('_leia', ['Diferenças entre o texto de trabalho (transcrição de 1893) e a edição de 1883 (OCR da digitalização), por sermão. Geradas por colacionar_1883.py; o ruído do OCR já foi descontado.',
                                  'tipos: variante (palavras diferentes, até 5); variante-pequena (1 palavra só na transcrição); trecho-divergente (6+ palavras diferentes); falta-na-transcricao (6+ palavras só em 1883); falta-em-1883 (6+ palavras só na transcrição).',
                                  'Nada foi corrigido: é a lista para a revisão (aplicar a leitura de 1883, que é a edição de referência, conferindo a imagem da página).']),
                       ('sermoes', [OrderedDict([('codigo', k), ('paginas_1883_pdf', colacao[k]['paginas_1883_pdf']), ('palavras', colacao[k]['palavras']), ('cobertura', colacao[k]['cobertura']), ('itens', colacao[k]['itens'])]) for k in sorted(colacao)])])
    json.dump(dif, open(os.path.join(V, 'colacao-1883.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # relatório legível
    total = Counter(it['tipo'] for c in colacao.values() for it in c['itens'])
    L = ['# Vianney — conferência do texto de trabalho com a edição de 1883', '',
         '> Gerado por `ferramentas/homilias/vianney/montar_etapa1.py`. Não editar à mão.', '',
         'O texto de trabalho é a transcrição digitada da edição de 1893 (uso interno). A edição de referência é a de 1883 (digitalização da Bibliothèque Saint Libère, com OCR) para os 77 sermões dela; os 8 inéditos de 1893 ficam conferidos só com transcrição (decisão V1).', '',
         '## Método', '',
         '1. Cada sermão foi localizado nas páginas da edição de 1883 pela abertura do texto.',
         '2. As palavras foram alinhadas (sem acento e sem caixa), descontando o cabeçalho das páginas e as notas de rodapé de 1883.',
         '3. O ruído do OCR foi descontado: letras trocadas (de/do, et/cl, l’on/Ton), palavras coladas ou partidas, palavras que não existem no vocabulário dos 85 sermões.',
         '4. O que sobrou é diferença a conferir na imagem da página de 1883.', '',
         '## Resultado', '',
         '| Tipo | Quantidade | O que é |', '|---|---|---|',
         '| variante | %d | até 5 palavras diferentes nos dois lados |' % total['variante'],
         '| variante-pequena | %d | 1 palavra só na transcrição (pode ser palavra que o OCR perdeu) |' % total['variante-pequena'],
         '| trecho-divergente | %d | 6 ou mais palavras diferentes (muitas vezes nota de rodapé ou cabeçalho que o OCR misturou) |' % total['trecho-divergente'],
         '| falta-na-transcricao | %d | 6 ou mais palavras só em 1883 |' % total['falta-na-transcricao'],
         '| falta-em-1883 | %d | 6 ou mais palavras só na transcrição |' % total['falta-em-1883'], '',
         'Muitas variantes são diferenças reais de redação entre 1883 e o texto de trabalho (por exemplo, “Hélas” × “Oh”, “était” × “est”, “afin qu’elle ait” × “pour avoir”). Sem uma digitalização de 1893 não dá para saber se vêm da edição de 1893 ou da transcrição; por isso, a regra é a da edição de referência: vale a leitura de 1883, conferida na imagem da página.', '',
         '## Por sermão', '', '| Sermão | Título | Páginas (PDF 1883) | Palavras | Cobertura | Diferenças |', '|---|---|---|---|---|---|']
    tit = {c['codigo']: c['titulo'] for c in catalogo}
    for k in sorted(colacao):
        c = colacao[k]
        L.append('| %s | %s | %d–%d | %d | %.1f%% | %d |' % (k, tit[k].replace('|', '/'), c['paginas_1883_pdf'][0], c['paginas_1883_pdf'][1], c['palavras'], c['cobertura'], len(c['itens'])))
    L += ['', '## Inéditos de 1893 (sem conferência com 1883)', '']
    for c in catalogo:
        if c['inedito']:
            L.append('- **%s** · %s · %s' % (c['codigo'], c['ocasiao'], c['titulo']))
    L += ['', '## Notas de rodapé com problema na transcrição', '']
    for p in problemas:
        L.append('- %s: %d nota(s) sem chamada, %d chamada(s) sem nota' % (p['codigo'], p['notas_sem_chamada'], p['chamadas_sem_nota']))
    open(os.path.join(V, 'COLACAO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    # sumário: os 75 itens antigos que casam ficam como estavam; os que faltavam entram
    antigo = json.load(open(os.path.join(V, 'sumario.json'), encoding='utf-8'))
    import pymupdf
    word = {}
    for t in (1, 2, 3, 4):
        f = [n for n in os.listdir(pasta_word) if n.startswith('sermons du saint cure d ars') and n.replace(' ', '').endswith('%d.pdf' % t)][0]
        doc = pymupdf.open(os.path.join(pasta_word, f))
        word[t] = [norm(doc[p].get_text()) for p in range(len(doc))]
    usados, novos = set(), []
    for c, x in zip(catalogo, sermoes):
        cab = norm(' '.join(x['cabecalho']))
        palavras_cab = ' '.join(re.findall(r'[a-z]+', cab))
        k = next((k for k, s in enumerate(antigo['sermoes']) if k not in usados and s['tomo'] == c['tomo'] and s['titulo']
                  and ' '.join(re.findall(r'[a-z]+', norm(s['titulo']))) in palavras_cab), None)
        if k is not None:
            usados.add(k)
            s = dict(antigo['sermoes'][k])
        else:
            abertura = ' '.join(re.findall(r'[a-z]+', norm(' '.join(p for p in x['paragrafos'] if not p.startswith('@@'))))[:8])
            pag = next((p + 1 for p, txt in enumerate(word[c['tomo']]) if abertura and abertura in ' '.join(re.findall(r'[a-z]+', txt))), None)
            s = {'tomo': c['tomo'], 'ocasiao': c['ocasiao'].replace('’', "'").upper(), 'titulo': c['titulo'], 'pagina': pag}
        s['codigo'] = c['codigo']
        novos.append(s)
    novo = OrderedDict([('_leia', ['Sumário dos 85 sermões, com a ocasião e o título como nas transcrições e a página nas transcrições em Word (Homilia dos Santos/…/São João Maria Vianney (1786–1859)/sermons du saint cure d ars tome 1–4.pdf).',
                                   'Corrigido na Etapa 1 (30/11/2026): a versão anterior, tirada dos índices dessas transcrições, tinha só 75 sermões; faltavam os que não têm título “Sur …” no índice (Jeudi saint, Ascension, Fête-Dieu e outros). O catálogo completo, com a edição de referência e a conferência, está em catalogo.json.',
                                   'Erros de reconhecimento de ligaduras do PDF (“SancLfication”, “ChréLen”) foram corrigidos só neste sumário; os PDFs não foram alterados.']),
                        ('fonte', antigo.get('fonte')), ('sermoes', novos)])
    json.dump(novo, open(os.path.join(V, 'sumario.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('catálogo: %d sermões | frances/: %d arquivos | sumário: %d (%d do sumário anterior, %d novos) | problemas de notas: %d' % (
        len(catalogo), len(os.listdir(os.path.join(V, 'frances'))), len(novos), len(usados), len(novos) - len(usados), len(problemas)))


if __name__ == '__main__':
    main()
