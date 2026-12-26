"""
Catena Aurea, João, Etapa 1 (tarefa 1-04): conferência do texto latino com o Corpus Thomisticum.

Decisão D8 do registro editorial: o Corpus serve só para conferir. Nada dele entra no projeto.
Este programa compara, capítulo por capítulo, as palavras dos trechos de latim/joNN.txt com as do
texto do Corpus. Lista as diferenças, cada uma com a chave da palavra de Parma (lNNN:x:y), para que
cada uma seja vista na imagem de Parma. É a imagem que decide (D4, D5, D6), e a decisão vai para
revisao/decisoes.tsv como qualquer outra.

As páginas do Corpus não ficam no projeto. Cada um as baixa para uma pasta sua, fora do
repositório (https://www.corpusthomisticum.org/cjo00.html, cjo01, cjo02, cjo03, cjo05 e cjo12;
a cjo03 tem os capítulos 3 e 4, a cjo05 os capítulos 5 a 11 e a cjo12 os capítulos 12 a 21). A
saída também fica fora do projeto, em $CATENA_CACHE/corpus-saida/:
  - ctNN.json: as diferenças do capítulo NN;
  - ctNN.txt: as que precisam ir à imagem, em lotes, com o contexto e a decisão já tomada.

Uso:
  CATENA_CACHE=… python3 ferramentas/homilias/catena/conferir_corpus.py PASTA_DAS_PAGINAS CAP [CAP …]

As diferenças são separadas em cinco grupos:
  - ref: referência bíblica que o Corpus não traz ou traz de outro modo;
  - ind: indicação da obra («hom. 50», «tract. 2»), que o Corpus põe noutro lugar;
  - orto: só grafia (ORTO: «coelum»/«caelum», «nunquam»/«numquam»…);
  - ja: palavra que já tem decisão com nota de erro de Parma;
  - ver: o resto, que vai à imagem.
A comparação é a de palavras normalizadas (minúsculas, sem acento, j→i, v→u, æ→ae), sem as indicações
entre parênteses; o texto do Evangelho e as rubricas ficam de fora, salvo o nome do autor.
"""
import contextlib
import difflib
import html
import io
import json
import os
import re
import sys
import unicodedata

os.environ.setdefault('CATENA_LIVRO', 'joao')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colacao_marcos as C  # noqa: E402
import estrutura_marcos as E  # noqa: E402
import leitura as L  # noqa: E402

if E.NOME != 'joao':
    raise SystemExit('a conferência com o Corpus só está preparada para João')

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
JOAO = os.path.join(RAIZ, 'dados', 'homilias', 'catena-aurea', 'joao')
SAIDA = os.path.join(L.CACHE, 'corpus-saida')
TAM_DO_LOTE = 16


def pagina(c):
    """a página do Corpus que traz o capítulo c"""
    if c <= 2:
        return f'cjo{c:02d}'
    return 'cjo03' if c <= 4 else ('cjo05' if c <= 11 else 'cjo12')


def norm(w):
    w = unicodedata.normalize('NFKD', w)
    w = ''.join(ch for ch in w if not unicodedata.combining(ch))
    w = w.lower().replace('j', 'i').replace('v', 'u').replace('æ', 'ae').replace('œ', 'oe')
    return re.sub(r'[^a-z0-9]', '', w)


def palavras_do_corpus(pasta, c):
    """as palavras normalizadas do capítulo c no Corpus, sem os números de parágrafo e os títulos das lições"""
    t = open(os.path.join(pasta, pagina(c) + '.html'), encoding='latin-1').read()
    t = re.sub(r'(?is)<script.*?</script>', ' ', t)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    if c > 0:
        a, b = t.find(f'Caput {c} Lectio 1 '), t.find(f'Caput {c + 1} Lectio 1 ')
        t = t[a:b if b > 0 else len(t)]
    t = re.sub(r'\[\d+\]', ' ', t)
    t = re.sub(r'Catena in Io\., (cap\. \d+ )?l\. \d+', ' ', t)
    t = re.sub(r'Caput \d+ Lectio \d+', ' ', t)
    return [w for w in (norm(x) for x in t.split()) if w]


def palavras_do_projeto(c):
    """[(normalizada, como está)] dos trechos de joNN.txt: o nome do autor e o texto, sem o Evangelho, sem
    as indicações entre parênteses"""
    pw, ev = [], False
    for ln in open(os.path.join(JOAO, 'latim', f'jo{c:02d}.txt'), encoding='utf-8').read().split('\n'):
        if ln.startswith('@evangelho'):
            ev = True
            continue
        if ln.startswith('@'):
            ev = False
            if ln.startswith('@trecho'):
                pw += [(norm(w), w) for w in ln[8:].split('|')[0].split()]
            continue
        if ev or not ln.strip():
            continue
        pw += [(norm(w), w) for w in re.sub(r'\([^()]*\)', ' ', ln).split() if norm(w)]
    return pw


def texto_votado():
    """o texto votado com as decisões atuais e o capítulo de cada chave"""
    del L.NOTAS_TIRADAS[:]
    base, outras, lex, freq = C.preparar()
    texto, _, _, _ = C.votar(base, outras, lex, freq, C.ler_decisoes())
    E.LEX = lex
    with contextlib.redirect_stdout(io.StringIO()):
        _, cap_de = E.gerar_textos(texto, outras)
    return texto, cap_de


IGNORAR_ACRESCIMO = re.compile(r'^(in ioannem|de cons euang|in euang|moralium|lectio \d+|in matth|de trin|de ciu dei|'
                               r'super ioan|in ioan|in marc|in luc|de symbolo)$')


def diferencas(c, pasta, texto, cap_de):
    """as diferenças de palavras entre o capítulo c e o Corpus, com as chaves das palavras de Parma"""
    pw = palavras_do_projeto(c)
    ct = palavras_do_corpus(pasta, c)
    ts = [t for t in texto if t['txt'].strip() and cap_de.get(t.get('chave')) == c]
    # alinha as palavras do arquivo com as do texto votado, para achar a chave de cada uma
    m = difflib.SequenceMatcher(None, [a for a, _ in pw], [norm(t['txt']) for t in ts], autojunk=False)
    mapa = {}
    for op, i1, i2, j1, j2 in m.get_opcodes():
        if op in ('equal', 'replace'):
            for k in range(i2 - i1):
                mapa[i1 + k] = ts[min(j1 + k, j2 - 1) if j2 > j1 else j1]['chave']
    out = []
    sm = difflib.SequenceMatcher(None, [a for a, _ in pw], ct, autojunk=False)
    for n, (op, i1, i2, j1, j2) in enumerate((o for o in sm.get_opcodes() if o[0] != 'equal'), 1):
        p, q = ' '.join(b for _, b in pw[i1:i2]), ' '.join(ct[j1:j2])
        if op == 'insert' and IGNORAR_ACRESCIMO.match(q):
            continue
        chaves = [mapa.get(i) for i in range(i1, i2)] if i2 > i1 else [mapa.get(i1 - 1), mapa.get(i1)]
        ant, dep = ' '.join(b for _, b in pw[max(0, i1 - 4):i1]), ' '.join(b for _, b in pw[i2:i2 + 4])
        out.append(dict(n=n, op=op, p=p, ct=q[:160], chaves=[x for x in chaves if x], ctx=f'{ant} ‹{p}› {dep}'))
    return out


def nz(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z0-9 ]', '', s).strip()


LIVROS = (r'(gen|exod|levit|num|deut|ios|iosue|iudic|ruth|reg|paral|esdr|neh|tob|iudith|esth|iob|psal|psalm|prou|'
          r'prouerb|eccl|eccle|eccli|cant|sap|isa|ierem|hier|ier|thren|bar|baruch|ezech|dan|osee|ioel|amos|abd|ion|mich|'
          r'nah|hab|soph|agg|zach|mal|mach|matth|marc|luc|ioan|ioann|act|rom|cor|corinth|gal|galat|eph|ephes|philip|phil|'
          r'coloss|col|thess|thessal|tim|timoth|tit|philem|hebr|heb|iac|petr|iud|apoc|apocal|infra|supra|cap|ibid|ibidem|'
          r'ut|sup|inf)')
REF = re.compile(r'^(\d+ )?' + LIVROS + r'( \d+)*$')
IND = re.compile(r'^(in|super|de|lib|hom|homil|tract|serm|ser|ep|epist|cap|quaest|q|ad|contra|ex|lectio|sup|enarr|'
                 r'enarrat|conc|ciu|dei|euang|uerb|uerbis|dom|domini|pass|nou|uet|testam|natura|boni|ioannem|ioan|matth|'
                 r'marc|luc|moral|moralium|trin|symb|haeres|gen|litt|ut|ubi|supra|eodem|eadem|cit|\d+|[a-z]{1,3})( |$)')
# grafias que o Corpus escreve de outro modo (pares de grafia, não texto do Corpus)
ORTO = [('adiic', 'adic'), ('quicquid', 'quidquid'), ('illiter', 'illitter'), ('coel', 'cael'), ('quo ad', 'quoad'),
        ('etc', 'et cetera'), ('non nisi', 'nonnisi'), ('idolatr', 'idololatr'), ('caeter', 'ceter'), ('coena', 'cena'),
        ('charit', 'carit'), ('foelic', 'felic'), ('moer', 'maer'), ('obedi', 'oboedi'), ('hiems', 'hiemps'),
        ('nihil', 'nichil'), ('quatuor', 'quattuor'), ('caecit', 'cecit'), ('lachrym', 'lacrim'), ('lacrym', 'lacrim'),
        ('solemn', 'sollemn'), ('author', 'auctor'), ('foemin', 'femin'), ('sydus', 'sidus'), ('paracl', 'paraclit'),
        ('inclyt', 'inclit'), ('sylu', 'silu'), ('hydr', 'hidr'), ('aethiop', 'ethiop'), ('epistol', 'epistul'),
        ('ae', 'e'), ('michi', 'mihi'), ('tentat', 'temptat'), ('tenta', 'tempta'), ('condemn', 'condempn'),
        ('quum', 'cum'), ('nunquam', 'numquam'), ('unquam', 'umquam'), ('quanquam', 'quamquam'),
        ('tanquam', 'tamquam'), ('nanc', 'nans'), ('ioannes', 'iohannes'), ('ioannem', 'iohannem'),
        ('ioannis', 'iohannis'), ('israel', 'israhel'), ('hierusalem', 'ierusalem'), ('hieru', 'ieru'),
        ('hierem', 'ierem'), ('hieron', 'ieron'), ('hiericho', 'iericho'), ('nazareth', 'nazaret'),
        ('bethlehem', 'bethleem'), ('mosen', 'moysen'), ('moses', 'moyses'), ('mose', 'moyse'), ('relligio', 'religio'),
        ('imo', 'immo'), ('caussa', 'causa'), ('litera', 'littera'), ('literas', 'litteras'), ('sepulchr', 'sepulcr'),
        ('numquam', 'nunquam'), ('questio', 'quaestio')]
JA = re.compile(r'Parma imprime|erro de impressão|assim em Parma|leia-se|o sentido pede|a leitura é')


def so_grafia(p, c):
    p, c = nz(p), nz(c)
    if p.replace(' ', '') == c.replace(' ', ''):
        return True
    for a, b in ORTO:
        if c in (p.replace(a, b), p.replace(b, a)) or p in (c.replace(a, b), c.replace(b, a)):
            return True
        if p.replace(a, b).replace(' ', '') == c.replace(' ', ''):
            return True
    return False


def classificar(itens, dec):
    grupos = {'ref': [], 'ind': [], 'orto': [], 'ja': [], 'ver': []}
    for x in itens:
        p, c, op = nz(x['p']), nz(x['ct']), x['op']
        if op == 'delete' and (REF.match(p) or re.fullmatch(r'\d+', p)):
            g = 'ref'
        elif op == 'replace' and REF.match(p) and len(c.split()) <= 1 and not so_grafia(p, c):
            g = 'ref'
        elif op == 'insert' and IND.match(c) and len(c.split()) >= 2:
            g = 'ind'
        elif op in ('replace', 'delete') and re.search(r'\b(hom|homil|tract|serm|lib|cap|epist|quaest|conc|ciu|ep)\b',
                                                       p + ' ' + c) and re.search(r'\d', p + c):
            g = 'ind'
        elif op == 'replace' and so_grafia(x['p'], x['ct']):
            g = 'orto'
        elif any(k in dec and JA.search(dec[k][1]) for k in x['chaves']):
            g = 'ja'
        else:
            g = 'ver'
        grupos[g].append(x)
    return grupos


def ler_decisoes():
    dec = {}
    for ln in open(os.path.join(JOAO, 'revisao', 'decisoes.tsv'), encoding='utf-8').read().splitlines():
        c = ln.split('\t')
        if len(c) >= 4 and not ln.startswith('#'):
            dec[c[0]] = (c[1], c[3])
    return dec


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    pasta, caps = sys.argv[1], [int(x) for x in sys.argv[2:]]
    if os.path.abspath(pasta).startswith(RAIZ + os.sep):
        raise SystemExit('as páginas do Corpus não podem ficar dentro do projeto (D8)')
    os.makedirs(SAIDA, exist_ok=True)
    texto, cap_de = texto_votado()
    dec = ler_decisoes()
    for c in caps:
        itens = diferencas(c, pasta, texto, cap_de)
        json.dump(itens, open(os.path.join(SAIDA, f'ct{c:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        g = classificar(itens, dec)
        with open(os.path.join(SAIDA, f'ct{c:02d}.txt'), 'w', encoding='utf-8') as f:
            for i in range(0, len(g['ver']), TAM_DO_LOTE):
                f.write(f'== lote ct{c:02d}_{i // TAM_DO_LOTE:02d}\n')
                for j, x in enumerate(g['ver'][i:i + TAM_DO_LOTE], 1):
                    ja = ' ; '.join(f'{k}:{dec[k][0]}|{dec[k][1][:60]}' for k in x['chaves'][:3] if k in dec and dec[k][1])
                    f.write(f"{j} {x['op']} {x['p']!r} CT: {x['ct'][:40]!r} | {x['ctx'][:110]} {x['chaves'][:3]}"
                            + (f' DEC: {ja}' if ja else '') + '\n')
        print(f'capítulo {c}:', {k: len(v) for k, v in g.items()})


if __name__ == '__main__':
    main()
