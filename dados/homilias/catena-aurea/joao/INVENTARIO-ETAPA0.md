# Catena Aurea sobre João: inventário (Etapa 0)

Feito em 25/12/2026, depois da autorização do responsável («Autorizar João
Etapa 0»), seguindo a decisão D7 (João depois de Marcos, com o mesmo
processo). Nada foi aplicado ao site. As contagens vêm dos OCRs e são
aproximadas; a Etapa 1 as confere com o texto latino estabelecido.

## 1. As testemunhas

| Edição | Identificador no archive.org | Palavras de João no OCR (aprox.) | Situação |
|---|---|---|---|
| Parma, Fiaccadori, tomo 12 (base, D4) | `sanctithomaeaqui12thom` | 220 mil | OCR e imagens acessíveis |
| Paris, Vivès, 1871, tomo 17 | `doctorisangelici17thom` | 224 mil | OCR e imagens acessíveis |
| Turim, Marietti, 1902, volume 2 | — | — | **não está no archive.org** |

- **Turim 1902**, a terceira testemunha de Marcos, não tem o volume 2 (Lucas
  e João) no archive.org, como o estudo preliminar já registrava.
- **Turim 1953**, volume 2 (`bwb_W8-BCV-942_2`), existe no archive.org, mas
  só para empréstimo, e não é de domínio público. Fica fora.
- **Edições antigas** achadas no archive.org, todas digitalizadas de
  bibliotecas:
  - Paris, Michael Sonnius, 1611 (`bub_gb_nnK4DCk2eXkC`, 842 imagens), com o
    texto corrigido por Antonius Senensis. O OCR dela não serve: as palavras
    saem coladas. As imagens poderiam servir de consulta num caso duvidoso,
    mas o texto é o de outra recensão, e não é proposto como testemunha.
  - Veneza, Giunta, 1520 (cinco exemplares); incunábulos de 1482, 1493 e
    1494; uma edição de 1570.
- **Oxford** (inglês) fica só para consulta, como em Marcos (D4).

Em Parma, João começa na página 257 (imagem 269), com o título e o prefácio;
o capítulo 1 começa na página 258 (imagem 270), e o fim fica perto da imagem
476. Depois vêm as dissertações de
Bernardo Maria De Rubeis sobre a Catena, em latim, que tratam também da
autoria dos trechos e podem servir à nota geral (D3). Em Vivès, João vai da
página 381 até o fim do tomo (página 697), seguido de um índice curto.

Cada OCR tem seus erros típicos:

- **Parma**, o mais ruidoso, como em Marcos: troca *n* por *u*, *e* por *c* e
  *t* por *l*, e perde vários títulos de capítulo (os de VI, IX, XII a XV,
  XVII, XIX e XX não saíram).
- **Vivès** troca *li* por *U* («aUquid»), *e* por *c* («cjus») e *u* por *n*
  («qnia»).

## 2. Estrutura

- Igual à de Marcos. Cada capítulo traz o texto do Evangelho dividido em
  **seções numeradas**, seguido do comentário, seção por seção, com o mesmo
  número. Em Parma, o texto do capítulo inteiro vem antes do comentário; em
  Vivès, cada seção do Evangelho (o lema) vem logo antes do seu comentário.
- Cada trecho começa pelo **nome do autor**, quase sempre seguido da
  indicação da obra entre parênteses, acréscimo dos editores.
- João tem um **prefácio**, que começa por Is 6,1 («Vidi Dominum sedentem
  super solium excelsum…»). Não há epístola dedicatória (a de Marcos já
  dedicava a obra).
- Seções: a tabela provisória, em [`secoes.json`](secoes.json), tem
  **195 começos de seção**:

| Cap. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seções | 27 | 6 | 11 | 11 | 10 | 11 | 9 | 14 | 5 | 8 | 9 | 6 | 7 | 9 | 8 | 6 | 7 | 11 | 11 | 3 | 6 |

Como a tabela foi feita:

- **Capítulo 1:** lido no bloco do Evangelho de Parma (p. 258). Tem 27
  seções, e as nove primeiras caem nos versículos 1 a 5 do Prólogo, quase uma
  por meia frase («In principio erat Verbum», «Et Verbum erat apud Deum», «Et
  Deus erat Verbum»…).
- **Demais capítulos:** os começos de seção vieram do alinhamento automático
  com a Vulgata Clementina. Foram usadas as linhas numeradas do bloco do
  Evangelho de Parma, num OCR novo das páginas de abertura dos capítulos
  (Tesseract, latim) e no OCR do archive.org, e os lemas numerados de Vivès.
  Ficou o começo achado em pelo menos duas leituras, ou no OCR novo de Parma.
- **É provisória.** Os números do OCR não são de confiança (o 3 sai 5 ou 9, o
  1 sai 4). Em alguns capítulos faltam seções (o 20, por exemplo, deve ter
  mais de 3; Vivès traz 4 lemas), e em outros sobram começos em versículos vizinhos (Jo 7,39-40,
  Jo 10,38-39). O total certo só sai na Etapa 1, que confere e completa a
  tabela pelo texto estabelecido, como fez com a de Marcos (tarefa 1-04).

## 3. Numeração dos versículos

A Catena segue a Vulgata, e a numeração da Vulgata Clementina difere da atual
(a das leituras do site) em João em dois lugares:

- **Jo 6,51-52** da Vulgata é hoje **Jo 6,51**. Por isso **Jo 6,53-72** da
  Vulgata é hoje **Jo 6,52-71**.
- **Jo 11,56** da Vulgata é hoje **Jo 11,56-57**.

Nos outros capítulos a numeração é a mesma: o número de versículos de cada
capítulo é igual nas duas. Os dois casos foram conferidos no texto do
lecionário do acervo:

- em Jo 6,51-58, o v. 51 vai de «Eu sou o pão vivo descido do céu» até «a
  minha carne dada para a vida do mundo», e o v. 52 é «Os judeus discutiam
  entre si»;
- Jo 11,45-56 acaba em «Será que ele não vem para a festa?», e o que vem
  depois está no v. 56 da Vulgata.

Exemplo: o Evangelho de Corpus Christi do Ano A, lido no site como Jo
6,51-58, corresponde a Jo 6,51-59 na Vulgata.

## 4. Correspondência com as leituras do site

- O índice das leituras (`dados/leituras/indice.json`) tem **100 Evangelhos
  de João diferentes**, em **119 chaves**:
  - os dias de semana da Páscoa;
  - a 4ª e a 5ª semanas da Quaresma;
  - o Natal e o começo de janeiro;
  - os domingos do Ano B (Quaresma, Páscoa e Tempo Comum 17 a 21);
  - várias festas.
- **No próximo ano litúrgico** (de 26/12/2026 a 27/11/2027, Ano B), João é
  lido em **81 dias**, contra 73 de Marcos, e em 17 domingos:
  - março, 20 dias; abril, 26; maio, 15;
  - os primeiros dias são 31/12/2026 (Jo 1,1-18), 02/01/2027 (Jo 1,19-28),
    09/01 (Jo 3,22-30) e o domingo 17/01 (Jo 1,35-42).
- Pela tabela provisória, cada leitura cai em 1 a 22 seções:
  - 32 leituras em uma seção, 34 em duas, 18 em três, 9 em quatro e 5 em
    cinco a nove;
  - Jo 1,1-18 cai em 18 seções, e a Paixão (Jo 18,1–19,42) em 22.
- O comentário de uma leitura deve ter, na mediana, cerca de **2.500
  palavras** (a metade das leituras fica entre 1.800 e 3.300), o dobro de
  Marcos. A conta é pela densidade média do comentário (cerca de 255 palavras
  por versículo), não pelo texto de cada seção.
- **186 das 195 seções** caem em algum dia. As que não caem, pela tabela
  provisória: Jo 7,14-23 (duas seções), 7,31-36, 8,12-20 (três seções),
  8,44-47, 12,34-42 e 15,22-25.

## 5. Autores citados

Contagem dos nomes de autor em começo de frase no OCR de Vivès. O OCR deforma
alguns nomes, e alguns nomes citados no meio do texto entram na conta; os
números são só ordem de grandeza.

| Autor | Ocorrências |
|---|---|
| Agostinho | cerca de 510 |
| Crisóstomo | cerca de 450 |
| Teofilacto | cerca de 170 |
| Alcuíno | cerca de 110 |
| Beda | cerca de 110 |
| Orígenes | cerca de 80 |
| Gregório Magno | cerca de 50 |
| Hilário | cerca de 30 |
| Glosa, Basílio, Cirilo, Ambrósio | menos de 10 cada |

São cerca de **1.500 trechos**, contra cerca de 590 em Marcos. Agostinho e
Crisóstomo fazem quase dois terços; nas indicações de Agostinho, cerca de
dois terços citam os tratados sobre João («tract.»). Nenhuma atribuição contestada foi conferida nesta etapa.
A nota geral (D3) será feita para os dois livros com base nas dissertações
de De Rubeis, que estão no mesmo tomo de Parma, e no que a Etapa 1 achar.

## 6. Amostra de colação: Jo 1,35-42

O comentário de Jo 1,35-42 é o Evangelho do 2º domingo do Tempo Comum do Ano
B (17/01/2027). Ocupa as seções 23 a 25 do capítulo 1, nas páginas 279 a 282
de Parma, com cerca de **2.330 palavras**. Sem Turim, foram comparadas três
leituras:

- **P:** o OCR de Parma do archive.org;
- **N:** um OCR novo das imagens de Parma, feito com o Tesseract em latim;
- **V:** o OCR de Vivès.

Depois de igualar *ae/e*, *j/i* e *u/v*:

- em 1.236 posições (53%) as três leem o mesmo;
- em 602 (26%) duas concordam;
- em 125 (5%) não há duas iguais;
- 369 (16%) não se alinham palavra a palavra: hifenização, os lemas de Vivès
  e palavras partidas pelo OCR.

Comparadas duas a duas, as leituras iguais são:

| Par | Palavras iguais |
|---|---|
| P e N | 1.633 |
| N e V | 1.590 |
| P e V | 1.338 |

O OCR novo de Parma é a leitura mais limpa das três. Ele concorda com Vivès
mais do que o OCR antigo de Parma concorda com Vivès.

As divergências em que as duas leituras de Parma concordam contra Vivès
foram listadas, e todas são erros do OCR de Vivès («aUquid», «cjus»,
«scqnitnr»). Nenhuma diferença real entre as edições apareceu na amostra.
Para isolá-las é preciso o léxico latino da ferramenta de Marcos, que a
Etapa 1 adapta.

## 7. Imagens das páginas

As imagens são lidas pelo `iiif.archive.org`, liberado pelo responsável em
23/12/2026.

- **Parma, tomo 12:** a imagem de número *n* é a página impressa *n* − 12.
  Conferido nas imagens 271 e 277 (páginas 259 e 265) e nos títulos correntes
  das imagens 377 e 379 (páginas 365 e 367). A abertura de cada capítulo (o
  título «CAPUT» e o bloco do Evangelho) está nestas páginas:

| Cap. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Página | 258 | 284 | 292 | 301 | 314 | 326 | 341 | 350 | 365 | 370 | 378 | 386 | 394 | 404 | 413 | 420 | 428 | 436 | 443 | 452 | 458 |

- **Vivès, tomo 17:** a imagem de número *n* é a página impressa *n* − 10.
  Conferido nas imagens 400, 601 e 602 (páginas 390, 591 e 592).

## 8. Plano proposto para a Etapa 1 (texto latino de trabalho)

O plano é o de Marcos, com as ferramentas de Marcos adaptadas a João. A
diferença está na falta de Turim.

1. **Arquivos.** Um arquivo por capítulo: `joao/latim/jo00.txt` (o
   prefácio) e `jo01.txt` a `jo21.txt`, com a mesma marcação de Marcos:
   - `@secao N | Vulgata Jo c,a-b | atual Jo c,a-b | Parma p. X–Y`;
   - o Evangelho da seção;
   - cada trecho com `@trecho Autor | indicação`, seguido do texto.
2. **Leituras.** Proposta: três leituras, com Parma como base (D4):
   - o OCR de Parma do archive.org;
   - um **OCR novo de todas as páginas de João em Parma** (cerca de 205
     imagens), como o que Marcos já usou para conferir Parma;
   - o OCR de Vivès.

   **Esta é a única mudança em relação a Marcos.** As duas primeiras são
   leituras da mesma edição, não duas edições. Por isso o acordo das duas
   contra Vivès não basta para dizer que as edições diferem: cada diferença
   entre palavras latinas válidas de Parma e de Vivès vai para a lista de
   dúvidas e é resolvida na imagem de Parma, como em Marcos (D4, D5).
3. **Colação automática.** É a de Marcos:
   - as três leituras iguais: aceita-se;
   - maioria com erro de OCR na terceira: aceita-se a maioria;
   - um léxico latino resolve os casos sem maioria em que só uma leitura é
     latim;
   - o resto vai para a imagem.
4. **O que fica fora do texto.** É o mesmo de Marcos: as notas de rodapé dos
   editores ficam fora; as indicações de obra ficam e são conferidas na
   imagem onde as leituras divergem.
5. **Tabela de seções.** A tabela provisória é conferida e completada
   capítulo a capítulo pelo texto (seções do bloco do Evangelho de Parma e
   lemas de Vivès), como na tarefa 1-04 de Marcos.
6. **Conferência.** Testes para:
   - as seções cobrirem todos os versículos;
   - todo trecho ter autor;
   - não sobrar resíduo de OCR.
7. **Ritmo.** Um commit por capítulo. João tem o dobro do texto de Marcos
   (cerca de 220 mil palavras contra 104 mil), e a Etapa 1 deve levar cerca
   do dobro.
8. **Ordem.** Proposta: o latim na ordem do livro (prefácio e capítulos 1 a
   21). A tabela e as ferramentas trabalham por capítulo, e a ordem do livro
   evita tratar duas vezes a mesma seção. A ordem da **tradução** (a do livro
   ou a do calendário) continua a decidir no plano dos lotes de João (D7).
   Para essa decisão, os primeiros usos no calendário são:
   - o capítulo 1, em janeiro de 2027;
   - os capítulos 2 a 4 e 8 a 12, na Quaresma, a partir de março;
   - os capítulos 3, 6, 10, 13 a 17, 20 e 21, na Páscoa;
   - o capítulo 6, nos domingos de julho e agosto.

## 9. Limites

- As contagens de palavras, autores e dias são aproximadas e vêm dos OCRs e
  da tabela provisória.
- A tabela de seções é provisória; a Etapa 1 a corrige.
- Não há terceira edição independente de domínio público acessível: a
  conferência entre edições é só Parma contra Vivès, e a imagem de Parma
  decide.
- O fim de João em Parma (perto da imagem 476) será conferido na imagem na
  Etapa 1.
