"""Catena Aurea, Marcos, Etapa 1 (tarefa 1-01): as fontes do texto latino de trabalho.

Quatro leituras da mesma obra, todas de edições de domínio público no archive.org:

- parma-archive: o OCR do archive.org de Parma (Fiaccadori), tomo 11 (`sanctithomaeaqui11thom`), a edição de base (D4);
- parma-tesseract: um OCR novo das imagens de Parma, feito aqui com o Tesseract (latim), página por página;
- vives: o OCR do archive.org de Vivès, tomo 16 (`doctorisangelici16thom`);
- turim: o OCR do archive.org de Turim, Marietti, 1902, volume 1 (`catenaaureainqua0000stho`).

Dos três OCRs do archive.org guarda-se só a parte de Marcos (da epístola dedicatória ao fim do capítulo 16), sem
mudança, em dados/homilias/catena-aurea/marcos/fontes/, com as linhas e o sha256 em fontes.json. Do OCR novo
guarda-se o texto de cada imagem (fontes/parma-tesseract/lNNN.txt); as coordenadas das palavras (TSV) ficam no
cache, porque servem só para recortar as imagens na conferência das dúvidas.

Uso:
  python3 fontes_marcos.py baixar        # os três OCRs do archive.org (parte de Marcos) e a Vulgata (só no cache)
  python3 fontes_marcos.py tesseract     # o OCR novo das imagens de Parma (351 a 460, em Marcos)
  python3 fontes_marcos.py vulgata       # registra a Vulgata do livro (em João, também a Vulgata inteira)
  python3 fontes_marcos.py conferir      # confere os arquivos guardados com fontes.json
O cache fica em $CATENA_CACHE ou, sem ela, numa pasta catena-aurea dentro da pasta temporária do sistema.

Os mesmos comandos servem a João (fontes_joao.py), com os dados de livros.py: duas leituras do archive.org (Parma,
tomo 12, e Vivès, tomo 17), a parte de João (do título «Super Joannis Evangelium» ao fim do capítulo 21) e o OCR
novo das imagens de João em Parma; o cache das imagens de João fica numa subpasta joao.
"""
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request

from livros import LIVRO, NOME

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
M = os.path.join(RAIZ, 'dados', 'homilias', 'catena-aurea', LIVRO['pasta'])
F = os.path.join(M, 'fontes')
CACHE = os.environ.get('CATENA_CACHE') or os.path.join(tempfile.gettempdir(), 'catena-aurea')
CACHE_DO_LIVRO = os.path.join(CACHE, LIVRO['pasta_do_cache'])
REGISTRO = os.path.join(F, 'fontes.json')

ARCHIVE = LIVRO['archive']
IMAGENS = LIVRO['imagens']
DESLOCAMENTO_PARMA = LIVRO['deslocamento']


def sha(texto):
    return hashlib.sha256(texto.encode('utf-8')).hexdigest()


def baixar_ocr(ident):
    os.makedirs(CACHE, exist_ok=True)
    arq = os.path.join(CACHE, ident + '_djvu.txt')
    if not os.path.exists(arq):
        url = f'https://archive.org/stream/{ident}/{ident}_djvu.txt'
        s = baixar_url(url).decode('utf-8', 'replace')
        m = re.search(r'<pre[^>]*>(.*?)</pre>', s, re.S)
        if not m:
            raise SystemExit(f'sem o texto do OCR em {url}')
        with open(arq, 'w', encoding='utf-8') as f:
            f.write(html.unescape(m.group(1)))
    with open(arq, encoding='utf-8') as f:
        return f.read()


def baixar_url(url, destino=None, tentativas=7):
    """o conteúdo da URL (ou gravado em destino); a conexão às vezes cai no meio da transferência: tenta de novo"""
    import time
    for k in range(tentativas):
        try:
            if destino:
                urllib.request.urlretrieve(url, destino)
                return None
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except OSError:
            if k == tentativas - 1:
                raise
            time.sleep(min(2 ** (k + 1), 60))


def limites(chave, linhas):
    """(primeira, última) linha (base 0, inclusive) da parte do livro. Marcos: da epístola dedicatória a Aníbal até o
    fim do capítulo 16; João: do título «Super Joannis Evangelium» até o fim do capítulo 21; nos dois, antes do que
    vem depois no volume (explicit, índice)."""
    n = len(linhas)
    saud = [i for i, l in enumerate(linhas) if i > n * 0.5 and re.search(LIVRO['inicio_no_ocr'], l)]
    if not saud:
        raise SystemExit(f'{chave}: começo de {LIVRO["nome"]} não encontrado')
    ini = saud[0]
    for j in range(ini, max(ini - 40, 0), -1):
        if LIVRO['titulo_antes_do_inicio'] and re.search(LIVRO['titulo_antes_do_inicio'], linhas[j]):
            ini = j
            break
    fim = n - 1
    for j in range(ini, n):
        if re.search(LIVRO['fim_no_ocr'], linhas[j]):
            fim = j - 1
            break
    return ini, fim


def baixar():
    os.makedirs(F, exist_ok=True)
    reg = ler_registro()
    for chave, a in ARCHIVE.items():
        texto = baixar_ocr(a['id'])
        linhas = texto.split('\n')
        ini, fim = limites(chave, linhas)
        parte = '\n'.join(linhas[ini:fim + 1]) + '\n'
        with open(os.path.join(F, chave + '.txt'), 'w', encoding='utf-8') as f:
            f.write(parte)
        reg['archive'][chave] = {
            'edicao': a['edicao'], 'identificador': a['id'],
            'origem': f"https://archive.org/stream/{a['id']}/{a['id']}_djvu.txt",
            'linhas_no_ocr_completo': [ini + 1, fim + 1], 'sha256_do_ocr_completo': sha(texto),
            'arquivo': f'fontes/{chave}.txt', 'sha256_do_arquivo': sha(parte),
            'palavras': len(re.findall(r'[A-Za-z]{2,}', parte))}
        print(f'{chave}: linhas {ini + 1}–{fim + 1}, {reg["archive"][chave]["palavras"]} palavras')
    gravar_registro(reg)


def tesseract():
    pasta = os.path.join(F, 'parma-tesseract')
    os.makedirs(pasta, exist_ok=True)
    tsv = os.path.join(CACHE_DO_LIVRO, 'parma-tsv')
    os.makedirs(tsv, exist_ok=True)
    reg = ler_registro()
    versao = subprocess.run(['tesseract', '--version'], capture_output=True, text=True).stdout.split('\n')[0]
    for n in IMAGENS:
        base = os.path.join(tsv, f'l{n}')
        if not os.path.exists(base + '.tsv'):
            img = base + '.jpg'
            url = f"https://iiif.archive.org/iiif/{ARCHIVE['parma-archive']['id']}${n}/full/full/0/default.jpg"
            baixar_url(url, img)
            subprocess.run(['tesseract', img, base, '-l', 'lat', '--psm', '3', 'txt', 'tsv'], capture_output=True)
            os.remove(img)
        with open(base + '.txt', encoding='utf-8') as f:
            t = f.read()
        with open(os.path.join(pasta, f'l{n}.txt'), 'w', encoding='utf-8') as f:
            f.write(t)
        reg['tesseract'][str(n)] = {'pagina_impressa': n - DESLOCAMENTO_PARMA, 'sha256': sha(t)}
    reg['tesseract_info'] = {
        'programa': versao, 'idioma': 'lat', 'modo': '--psm 3',
        'imagens': f'{IMAGENS.start}–{IMAGENS.stop - 1}',
        'origem': f"https://iiif.archive.org/iiif/{ARCHIVE['parma-archive']['id']}$N/full/full/0/default.jpg",
        'deslocamento': f'imagem n = página impressa n − {DESLOCAMENTO_PARMA}'}
    gravar_registro(reg)
    print(len(reg['tesseract']), 'imagens')


def ler_registro():
    if os.path.exists(REGISTRO):
        with open(REGISTRO, encoding='utf-8') as f:
            return json.load(f)
    comando = 'fontes_marcos.py' if NOME == 'marcos' else f'fontes_{NOME}.py (com fontes_marcos.py)'
    return {'_leia': f'Procedência das fontes do texto latino de trabalho de {LIVRO["nome"]} (Etapa 1). Gerado por '
                     f'ferramentas/homilias/catena/{comando}; não editar à mão.',
            'archive': {}, 'tesseract': {}}


def gravar_registro(reg):
    with open(REGISTRO, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
        f.write('\n')


def registrar_vulgata():
    import leitura as L
    bruto, _ = L.vulgata()
    reg = ler_registro()
    reg['vulgata'] = {'origem': L.VULGATA_URL, 'texto': f'Vulgata Clementina, {LIVRO["nome"]} (Clementine Vulgate Project)',
                      'uso': 'léxico da colação e começo das seções do Evangelho; não entra no texto da Catena',
                      'guardada': 'só no cache, não no repositório', 'sha256': sha(bruto)}
    if LIVRO['outras_edicoes'] == ('vives',):
        # João: a Vulgata inteira entra no léxico da colação (Turim não tem João)
        inteira, _ = L.vulgata_inteira()
        reg['vulgata_inteira'] = {
            'origem': 'https://raw.githubusercontent.com/BibleGet-I-O/Clementine-Vulgate/master/src/utf8/',
            'livros': ' '.join(L.LIVROS_DA_VULGATA),
            'texto': 'Vulgata Clementina, os 73 livros (Clementine Vulgate Project)',
            'uso': 'léxico da colação de João (formas latinas sem erros de OCR); não entra no texto da Catena',
            'guardada': 'só no cache, não no repositório', 'sha256': sha(inteira)}
    gravar_registro(reg)


def conferir():
    reg = ler_registro()
    erros = 0
    if 'vulgata' in reg:
        import leitura as L
        if sha(L.vulgata()[0]) != reg['vulgata']['sha256']:
            print('diferente: a Vulgata do cache'); erros += 1
    if 'vulgata_inteira' in reg:
        import leitura as L
        if sha(L.vulgata_inteira()[0]) != reg['vulgata_inteira']['sha256']:
            print('diferente: a Vulgata inteira do cache'); erros += 1
    for chave, a in reg['archive'].items():
        with open(os.path.join(M, a['arquivo']), encoding='utf-8') as f:
            if sha(f.read()) != a['sha256_do_arquivo']:
                print('diferente:', a['arquivo']); erros += 1
    for n, t in reg['tesseract'].items():
        with open(os.path.join(F, 'parma-tesseract', f'l{n}.txt'), encoding='utf-8') as f:
            if sha(f.read()) != t['sha256']:
                print('diferente: imagem', n); erros += 1
    print('erros:', erros)
    return erros


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'baixar':
        baixar()
        registrar_vulgata()
    elif cmd == 'tesseract':
        tesseract()
    elif cmd == 'vulgata':
        registrar_vulgata()
    elif cmd == 'conferir':
        sys.exit(1 if conferir() else 0)
    else:
        print(__doc__)
