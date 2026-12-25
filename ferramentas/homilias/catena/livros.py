"""Catena Aurea, Etapa 1: os dados de cada livro para as ferramentas do texto latino de trabalho.

As ferramentas (fontes_marcos.py, leitura.py, colacao_marcos.py, estrutura_marcos.py) foram feitas para Marcos, o
piloto, e servem também a João (decisão D7), com os dados abaixo. O livro vem da variável de ambiente CATENA_LIVRO:
sem ela, Marcos, e as ferramentas fazem exatamente o que faziam. Para João, os comandos fontes_joao.py e
colacao_joao.py a põem antes de chamar as ferramentas.

Em João não há Turim: o volume 2 da edição de 1902 (Lucas e João) não está no archive.org. As leituras são três (o
OCR do archive.org de Parma, o OCR novo das imagens de Parma e o OCR de Vivès), e a colação muda nisto: como as duas
leituras de Parma são da mesma edição, a concordância delas contra Vivès não basta quando Vivès traz outra palavra
latina; a posição vai para a imagem de Parma (joao/INVENTARIO-ETAPA0.md, seção 8).
"""
import os

LIVROS = {
    'marcos': {
        'nome': 'Marcos',
        'pasta': 'marcos',
        'sigla': 'Mc',
        'prefixo': 'mc',
        'capitulos': 16,
        'vulgata': 'Mc.lat',
        'archive': {
            'parma-archive': {'id': 'sanctithomaeaqui11thom', 'edicao': 'Parma, Fiaccadori, tomo 11 (série de 1852–1873)'},
            'vives': {'id': 'doctorisangelici16thom', 'edicao': 'Paris, Vivès, 1871, tomo 16'},
            'turim': {'id': 'catenaaureainqua0000stho', 'edicao': 'Turim, Marietti, 1902, volume 1'},
        },
        # as outras edições (fora Parma) que votam e conferem a divisão
        'outras_edicoes': ('vives', 'turim'),
        # o léxico: as formas frequentes nos dois grupos de volumes (edições e OCRs diferentes)
        'lexico': (('doctorisangelici16thom',), ('catenaaureainqua0000stho',)),
        # Imagens de Parma com Marcos: 352 (prefácio, p. 336) a 455 (Mc 16, p. 439); com margem dos dois lados.
        'imagens': range(351, 461),
        # imagem n = página impressa n - 16 (conferido nas imagens 300, 356, 357, 362 e 368)
        'deslocamento': 16,
        # a primeira imagem que entra na colação (sem ela, todas as imagens do OCR novo)
        'primeira_imagem': None,
        # a última imagem de Marcos: o capítulo 16 acaba com «Amen.»; as seguintes não são de Marcos
        'ultima_imagem': 457,
        # o começo da parte do livro nos OCRs do archive.org: a saudação a Aníbal, na segunda metade do volume, e o
        # título da epístola dedicatória pouco antes; o fim, antes do explicit ou do índice
        'inicio_no_ocr': r'Hannibald',
        'titulo_antes_do_inicio': r'EPISTOLA\s+DEDICATORIA',
        'fim_no_ocr': r'EXPLICIT\s+VOLUMEN|^\s*INDEX\s*$',
        # linhas de título que não são de capítulo (o título do Evangelho)
        'titulo_do_livro': ('EVANGEL', 'MARC'),
        'pasta_do_cache': '',
        # a linha que começa acima desta fração da altura da imagem é sempre cabeçalho (título corrente, número da
        # página), mesmo sem o texto do título corrente; entre ela e 5,8% da altura, só a que traz o título corrente
        'cabecalho_ate': 0.048,
        'autores_a_mais': [],
    },
    'joao': {
        'nome': 'João',
        'pasta': 'joao',
        'sigla': 'Jo',
        'prefixo': 'jo',
        'capitulos': 21,
        'vulgata': 'Jo.lat',
        'archive': {
            'parma-archive': {'id': 'sanctithomaeaqui12thom', 'edicao': 'Parma, Fiaccadori, tomo 12 (série de 1852–1873)'},
            'vives': {'id': 'doctorisangelici17thom', 'edicao': 'Paris, Vivès, 1871, tomo 17'},
        },
        'outras_edicoes': ('vives',),
        # Vivès (os tomos de Marcos e de João) e Turim (o volume 1, de Mateus e Marcos): o volume de Turim não tem João,
        # mas é outra impressão e outro OCR, e um erro de leitura de Vivès não se repete nele; colacao_marcos.py junta
        # as formas frequentes em Vivès e no OCR novo de Parma e a Vulgata inteira
        'lexico': (('doctorisangelici16thom', 'doctorisangelici17thom'), ('catenaaureainqua0000stho',)),
        # Imagens de Parma com João: 269 (título e prefácio, p. 257) até perto da 476; com margem dos dois lados.
        'imagens': range(268, 480),
        # imagem n = página impressa n - 12 (conferido na Etapa 0 nas aberturas dos 21 capítulos)
        'deslocamento': 12,
        # a imagem 268 é o verso em branco depois do fim de Lucas; João começa na 269
        'primeira_imagem': 269,
        # a última imagem de João: o capítulo 21 acaba com «Amen.» e o explicit do volume; depois vêm as dissertações
        'ultima_imagem': 476,
        'inicio_no_ocr': r'SUPER\s+JOANNIS\s+EVANGELIUM',
        'titulo_antes_do_inicio': None,
        'fim_no_ocr': r'EXPLICIT\s+VOLUMEN|FINIS\s+VOLUMINIS|^\s*INDEX\s*$',
        'titulo_do_livro': ('EVANGEL', 'JOANN'),
        'pasta_do_cache': 'joao',
        # em João (tomo 12) o cabeçalho fica entre 1,9% e 3,5% da altura, e a primeira linha de texto de cada coluna
        # começa já a 3,7%: com o limite de Marcos (4,8%), ela se perdia em quase todas as páginas
        'cabecalho_ate': 0.036,
        'autores_a_mais': [],
    },
}

NOME = os.environ.get('CATENA_LIVRO') or 'marcos'
if NOME not in LIVROS:
    raise SystemExit(f'CATENA_LIVRO: livro desconhecido «{NOME}» (há: {", ".join(LIVROS)})')
LIVRO = LIVROS[NOME]
