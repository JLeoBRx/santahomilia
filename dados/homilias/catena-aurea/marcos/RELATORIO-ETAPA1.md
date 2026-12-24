# Catena Aurea, Marcos — Relatório da Etapa 1 (texto latino de trabalho)

Etapa autorizada pelo responsável em 23/12/2026 («Autorizar Etapa 1»), conforme
o plano da seção 8 do [inventário da Etapa 0](INVENTARIO-ETAPA0.md). Base:
Parma, tomo 11 (D4). Vivès (tomo 16) e Turim (1902, vol. 1) servem para
conferir a leitura do OCR.

## 1. Resultado

O texto latino de trabalho de Marcos está em [`latim/`](latim/), em 17
arquivos:

- `mc00.txt`: a epístola dedicatória e o prefácio;
- `mc01.txt` a `mc16.txt`: os 16 capítulos.

Cada capítulo traz as seções (`@secao`), com o alcance na Vulgata e na
numeração atual e as páginas de Parma. Cada seção traz o texto do Evangelho
(`@evangelho`) e os trechos do comentário, cada um com o autor e a indicação
da obra (`@trecho`), além das frases de ligação («Sequitur: …»,
`@ligacao`).

| | |
|---|---|
| seções | 105 (todas as da tabela) |
| trechos | 1447, de 17 autores (Beda 424, Teofilato 358, Jerônimo 237, Crisóstomo 202, Agostinho 100, Glosa 47, Gregório 39 e mais dez) |
| ligações | 194 |
| palavras | cerca de 86.800 |
| decisões na imagem de Parma | 1561, em [`revisao/decisoes.tsv`](revisao/decisoes.tsv) |
| dúvidas pendentes | nenhuma |

## 2. Como o texto foi feito

1. **Quatro leituras** (tarefa 1-01): os OCRs do archive.org de Parma,
   Vivès e Turim, e um OCR novo das imagens de Parma (Tesseract, latim),
   que dá a posição de cada palavra na página. Procedência e sha256 em
   [`fontes/fontes.json`](fontes/fontes.json).
2. **Colação** (tarefa 1-02): as quatro leituras foram alinhadas palavra a
   palavra e votaram. Concordaram:
   - 75.535 palavras por unanimidade;
   - 15.618 pela maioria.
   O que não se resolvia pelas regras foi para a lista de dúvidas: 712 na
   primeira votação.
3. **Conferência na imagem** (tarefa 1-03, um commit por capítulo): cada
   dúvida foi vista na imagem de Parma. Também foram vistos na imagem:
   - os números (o 3 de Parma, de alto reto, é lido como 5 pelos dois
     OCRs);
   - as indicações de obra;
   - os cabeçalhos sem indicação;
   - os resíduos achados pelas varreduras.
   Quando Parma tem a leitura, segue-se Parma (D4). Toda decisão fica em
   `revisao/decisoes.tsv`, com a chave da palavra na página
   (`l<imagem>:<x>:<y>`). As 1561 decisões passam muito das 712 dúvidas
   iniciais porque cada correção da ferramenta trouxe casos novos para
   olhar.
4. **Fora do texto:** as notas de rodapé dos editores de Parma. São 1068
   linhas, listadas em [`revisao/notas-tiradas.tsv`](revisao/notas-tiradas.tsv),
   com os cabeçalhos, os números de página e as linhas de sujeira. As
   indicações de obra entre parênteses ficam no texto.

As ferramentas estão em `ferramentas/homilias/catena/`:

- `leitura.py`: a ordem de leitura das páginas de Parma;
- `colacao_marcos.py`: o alinhamento e a votação;
- `estrutura_marcos.py`: a divisão em seções e trechos.

## 3. O que garante o texto

Testes automáticos (`ferramentas/testes/catena.test.mjs`, junto com os do
site; 859 passam):

- as 105 seções, com o alcance da tabela, em cada capítulo;
- nenhuma dúvida pendente;
- toda decisão acha a sua palavra, e não há decisão repetida;
- todo trecho tem texto;
- nenhuma nota dos editores no texto;
- nenhuma linha de texto começa por sinal;
- as fontes, conferidas pelo sha256.

Conferência da divisão, feita pela ferramenta para cada seção:

- o Evangelho começa pelo primeiro versículo do alcance na Vulgata;
- o Evangelho acaba pelo último versículo do alcance;
- o comentário começa onde Vivès e Turim põem o número da seção.

Só uma exceção, já conhecida desde a Etapa 0: a seção 4 do capítulo 3 não
tem número nas duas edições.

Varreduras dos 17 arquivos:

- sinais estranhos;
- letras soltas;
- palavras repetidas;
- aspas e parênteses desiguais;
- cabeçalhos sem indicação (vistos na imagem);
- linhas perdidas (o texto de Vivès e Turim sem correspondente no nosso).

## 4. A tabela das seções

A tabela [`secoes.json`](secoes.json) da Etapa 0 ficou confirmada pelo texto
estabelecido (tarefa 1-04). Não mudou nenhum alcance.

- **Versículos partidos:** Mc 6,6 e 15,20. A primeira metade fica na seção
  anterior.
- **Mc 1,28:** Parma acrescenta ao fim do versículo «quoniam invidia diaboli
  mors intravit in orbem terrarum contra ipsum». Os próprios editores de
  Parma anotam que Nicolai omite e que não está na Bíblia. Turim traz o
  mesmo. Fica no texto, como Parma imprime, com registro.

Nos cabeçalhos das seções, as páginas do Evangelho, que vem todo no começo
do capítulo, vão à parte das do comentário.

## 5. Defeitos da ferramenta achados na conferência

Todos foram corrigidos, e os capítulos já feitos foram refeitos e
comparados palavra a palavra:

- Linhas curtas tomadas por ruído:
  - «… an mane ); ne cum venerit re-» (capítulo 13), uma linha de palavras
    curtas sem haste;
  - «ne manifestarent eum.» (capítulo 3);
  - «mitteretur.» (Mc 9,41), sozinha na linha, com sujeira ao lado.

  A altura da linha passou a contar as letras de haste e as palavras de
  três letras ou mais. A procura de linhas perdidas achou ainda «in
  templum;» (capítulo 11), que entrou por decisão.
- «Petrus» no começo do texto de um trecho era tomado por autor. Na Catena,
  Pedro só aparece como autor com o segundo nome («Petrus Chrysologus»).
- «?» repetido («dicis??»): o sinal solto de Parma se somava ao que
  vinha de Vivès ou Turim.
- O ponto do nome do autor caía no começo do texto (três vezes), e numa
  delas a indicação «(ubi supra)» ficava no texto.
- Indicações cortadas em abreviaturas («de consen. Evang.»).
- A primeira linha do texto cortada como cabeçalho da página (11 linhas
  voltaram), e a segunda metade de palavra partida que sobrava sozinha
  (17 casos).

## 6. Para decidir: os erros de impressão de Parma

Seguindo D4, o texto latino traz **como Parma imprime** as palavras que são
erro de impressão evidente. Cada uma tem nota na decisão e a leitura de
Vivès ou Turim. São 86:

- 71 erros certos;
- 15 prováveis, marcados com (?) na tabela: letra gasta ou quebrada, ou
  número que destoa das indicações vizinhas.

Quase todas são uma letra trocada, faltando ou sobrando. Algumas, tomadas
ao pé da letra, mudam o sentido («finem» por «fidem» em Mc 4,40, «cum» por
«eum»). O sentido certo é claro pelo contexto e pelas outras edições.

**Pergunta ao responsável:** o texto latino de trabalho fica com a forma de
Parma nesses 86 casos?

- **A (recomendada):** fica a forma de Parma, com a nota. A tradução
  (Etapa 2) traduz a palavra certa e registra o caso no diário. O latim
  continua fiel à base, e a tradução não herda o erro.
- **B:** corrige-se o latim pela leitura de Vivès ou Turim, com nota
  «Parma imprime …». O latim fica mais limpo, mas deixa de ser só Parma.

**Decisão do responsável (D5, 24/12/2026, UTC): A.** «Podemos seguir A, é o
caminho mais fiel a testemunha-base, mas documenta em nota com detalhes e
mantendo a fidelidade deste projeto.» O registro de cada caso está em
[`revisao/erros-de-parma.tsv`](revisao/erros-de-parma.tsv), com os seguintes dados:

- a chave da palavra;
- o capítulo e a página;
- o grau (certo ou provável);
- a forma de Parma;
- a leitura que a tradução segue;
- o contexto;
- a nota da decisão, e uma observação nos casos especiais.

Em dois casos prováveis («13» no capítulo 8 e «lib. 4, cap. 62» no 10), Vivès
e Turim trazem o mesmo número e a tradução dá como está. Em «contigereut»,
onde Vivès e Turim divergem, a tradução segue Vivès, a forma mais próxima
das letras de Parma.

A decisão vale só para esta lista. Os casos abaixo não dependem dela.

- **Ficam como Parma imprime, sem pergunta:** 58 grafias e variantes da
  edição, registradas com «assim em Parma». Exemplos: «solicitus» com um l,
  «Capharnum», «idolatriae», «posmodum», «Simon autem autem obediens»
  (também em Vivès), as indicações que Parma deixa sem o parêntese de
  fechar e Mc 1,28 (seção 4).
- **Já foram corrigidos**, porque o tipógrafo errou na passagem da linha e
  as outras edições trazem a palavra inteira. Cada caso tem nota:
  - «sequen- / medio» virou «sequente»;
  - «dormitio- / tionis» virou «dormitionis»;
  - «Hie- / rolymam» virou «Hierosolymam»;
  - «sunt / sunt Dei Deo» virou um «sunt» só (Mc 12,17).

| Cap. | p. | Parma | Observação |
|---|---|---|---|
| 1 | 338 | «nutiaret» | Turim «nuntiaret» |
| 1 | 340 | «mel lem» | «mel» no fim da linha e «lem» no começo da seguinte, sem hífen; Turim «melle» |
| 1 | 342 | «Quonian» | Vivès e Turim «Quoniam» |
| 1 | 345 | «Dominns» | Vivès e Turim «Dominus» |
| 1 | 345 | «pradicatione» | Turim «praedicatione» |
| 1 | 345 | «volutatem» | Turim «voluntatem» |
| 1 | 345 | «vulde» | Vivès e Turim «valde» |
| 1 | 345 | «vezabantur» (?) | Vivès e Turim «vexabantur» |
| 1 | 346 | «mudatus» | Vulgata e Turim «mundatus» |
| 1 | 346 | «tacerit» | Vivès e Turim «taceri» |
| 1 | 347 | «eleemsynam» | Vivès e Turim «eleemosynam» |
| 2 | 347 | «discipulsi» | Turim «discipulis» |
| 2 | 347 | «introvit» | Turim «introivit» |
| 2 | 347 | «pharisacorum» | visto ampliado; Turim «pharisaeorum» |
| 2 | 347 | «rusus» | Turim «rursus» |
| 2 | 347 | «suergens» | Turim «surgens» |
| 2 | 348 | «divnitas» | Vivès e Turim «divinitas» |
| 2 | 349 | «hahet» | Vivès e Turim «habet» |
| 2 | 351 | «desideriun» | Vivès e Turim «desiderium» |
| 3 | 353 | «conclusiste» | visto ampliado; Vivès e Turim «conclusisse» |
| 3 | 353 | «curpus» | Vivès e Turim «corpus» |
| 3 | 356 | «ederint» | Turim «egerint» |
| 3 | 356 | «tuae» | Vulgata e Turim «tua» |
| 3 | 357 | «ossequium» | Vivès e Turim «obsequium» |
| 4 | 357 | «finem» | Turim e a Vulgata «fidem» |
| 4 | 357 | «poppi» | Turim e a Vulgata «puppi» (Parma traz «puppi» mais adiante) |
| 4 | 359 | «aequiescunt» | Turim «acquiescunt» |
| 4 | 359 | «inflictio» | Vivès e Turim «inflicto» |
| 4 | 360 | «illecebrarem» | Turim «illecebrarum» |
| 4 | 361 | «arudinis» | Vivès e Turim «arundinis» |
| 4 | 362 | «abdormit» | Vivès e Turim «obdormit» |
| 5 | 363 | «Gadaronnorum» | Turim «Gadarenorum»; a regra que seguia as outras edições punha aqui a palavra seguinte de Vivès («Gerazenorum») |
| 5 | 363 | «clamens» | Turim e a Vulgata «clamans» |
| 5 | 363 | «vintus» | Vivès e Turim «vinctus» |
| 5 | 364 | «tidi» | Vivès e Turim «tibi» |
| 5 | 366 | «Mistice» | Vivès e Turim «Mystice» |
| 5 | 366 | «angustis» | Vivès e Turim «angustiis» |
| 5 | 366 | «perversibus» | Turim «perversis» |
| 6 | 368 | «indueruntur» | Turim e a Vulgata «induerentur» |
| 6 | 368 | «potinus» | Turim e a Vulgata «protinus» |
| 6 | 369 | «ihi» | Vivès e Turim «ibi» |
| 6 | 370 | «praecabant» | Vivès e Turim «praedicabant» |
| 6 | 371 | «cum» | «voluntas cum coegit»; Vivès e Turim «eum» |
| 6 | 372 | «incomprensibilia» | Turim «incomprehensibilia» |
| 6 | 373 | «retullit» | Turim «retulit» |
| 6 | 375 | «humidiam» | Vivès e Turim «humidam» |
| 7 | 376 | «cum» | «ad cum Pharisaei» (Mc 7,1 «ad eum»); Turim «eum» |
| 7 | 376 | «partecipare» | Vivès e Turim «participare» |
| 7 | 377 | «discipali» | Vivès e Turim «discipuli» |
| 7 | 377 | «violationi» | Vivès e Turim «violatione» |
| 7 | 378 | «Judacorum» (?) | Vivès «Judaeorum» |
| 8 | 380 | «babent» | Vivès e Turim «habent» |
| 8 | 381 | «chistianis» | Vivès «christianis» |
| 8 | 382 | «13» (?) | «in 13 cap. Marc.» num trecho do capítulo 8 |
| 8 | 382 | «mos» (?) | «Et mos ingressus» (por «mox»); Turim «mow» |
| 8 | 383 | «babemus» | Vivès e Turim «habemus» |
| 8 | 384 | «Chistum» | Vivès e Turim «Christum» |
| 8 | 384 | «verire» | Vivès e Turim «venire» |
| 8 | 385 | «erubessimus» | Vivès e Turim «erubescimus» |
| 8 | 385 | «gubernatur» | Vivès «gubernator» |
| 9 | 387 | «deletat» | Vivès e Turim «delectat» |
| 9 | 388 | «recesisse» (?) | Turim «recessisse» |
| 9 | 391 | «Satuit» | o lema é «Statuit eum» |
| 9 | 391 | «cum» (?) | a imagem mostra «cum», sem o olho do «e» (o lema é «Statuit eum») |
| 9 | 391 | «ipscs» (?) | Vivès e Turim «ipsos» |
| 9 | 393 | «babemus» | Vivès e Turim «habemus» |
| 10 | 395 | «Hierorolymam» | Vivès «Hierosolymam», Turim «Jerosolymam» |
| 10 | 395 | «cum» (?) | Turim «eum»; a Vulgata «venit ad eum» |
| 10 | 396 | «repondit» | Vivès e Turim «respondit» |
| 10 | 396 | «62» (?) | «lib. 4, cap. 62»: as outras indicações do De consensu neste capítulo dizem «lib. 2» |
| 10 | 396 | «desideris» (?) | Vivès e Turim «desideriis» |
| 10 | 396 | «reduoit» (?) | Vivès e Turim «reducit» |
| 11 | 403 | «corrrupta» | Vivès e Turim «corrupta» |
| 11 | 407 | «vovis» | Vivès e Turim «vobis» |
| 12 | 412 | «sancte» (?) | Vivès e Turim «sancto» |
| 13 | 415 | «contigereut» (?) | «conti-gereut» (Vivès «contigerent», Turim «contigerunt») |
| 14 | 419 | «gradium» | Turim «gladium» |
| 14 | 419 | «procidi» | Turim «procidit» |
| 14 | 420 | «petioso» | Vivès e Turim «pretioso» |
| 14 | 421 | «sacerdotos» | Vivès e Turim «sacerdotes» |
| 14 | 425 | «donc» | Vivès «donec» |
| 14 | 425 | «negaturuss» | Vivès e Turim «negaturus» |
| 14 | 428 | «praetcreunt» (?) | Vivès e Turim «praetereunt» |
| 15 | 429 | «illis» | Turim «illi» |
| 15 | 434 | «outem» (?) | ou a de tipo gasto (Vivès e Turim «autem») |
| 16 | 439 | «exiernnt» | Vivès e Turim «exierunt» |

As páginas são as impressas em Parma (a imagem n do archive.org é a página
n − 16).

## 7. Limites

- **Palavras sem disputa não foram vistas na imagem.** Uma palavra em que as
  leituras concordam entrou sem ser vista. Quando Parma e outra edição erram
  do mesmo jeito, o erro passa. As varreduras e o léxico pegam os casos
  visíveis (palavra fora do léxico, sinal estranho), não todos.
- **Pontuação.** A pontuação segue Parma onde o OCR novo a vê. As vírgulas e
  os pontos miúdos não foram conferidos um a um.
- **Nomes dos autores** ficam como a Catena os dá (D3), em forma normal no
  cabeçalho. Por exemplo, «Theophylactus» onde Parma imprime
  «Teophylactus».
- **Indicações de obra** ficam como Parma as imprime: abreviaturas,
  números e parênteses. Não foram conferidas com as obras dos Padres.

## 8. Próximo passo

A Etapa 2 (tradução portuguesa, do latim, com diário das escolhas) depende
de autorização do responsável. A decisão da seção 6 já foi tomada (D5). A
Etapa 3 (o cartão do dia no site, D2) vem depois e também depende de
autorização. Nada da Catena entrou no site; os testes conferem isso.

## 9. Correção da divisão em trechos, depois do encerramento (tarefa 1-05)

Na revisão da tradução de Mc 1 (Etapa 2, ciclo 1), o revisor achou trechos
mal divididos no latim. O responsável autorizou a correção em 24/12/2026
(«Corrigir os blocos agora»). Antes de corrigir, todas as fronteiras de bloco
de Marcos foram comparadas com Vivès, Turim e o OCR do archive.org de Parma.
Acharam-se 15 casos, de quatro tipos:

- **oito atribuições no meio de um bloco**: o nome do autor vem depois de
  vírgula ou sem sinal, e a ferramenta só abre trecho depois de fim de frase.
  Assim, o texto de Teofilato, Crisóstomo ou Jerônimo ficava sob o nome do
  autor anterior (mc01, mc02 duas vezes, mc06, mc09, mc10, mc15 duas vezes);
- **três ligações que eram continuação** da frase do trecho anterior,
  cortadas num recuo do meio da frase (mc01, mc07, mc12);
- **três palavras perdidas na fronteira**: a preposição que Parma imprime
  com acento («à Deo», «À principibus»), que a votação tirou, e o «Si» que
  abre um trecho de Agostinho (mc01, mc14, mc07);
- **uma indicação que ficou no texto** do trecho, «ibidem).» (mc07).

As correções estão em [`revisao/segmentacao.json`](revisao/segmentacao.json),
com a evidência das edições em cada uma. `colacao_marcos.py gerar` as aplica
ao texto gerado antes de gravá-lo, e o texto foi gerado de novo. A diferença
é só a das 15 correções: a pontuação fica como estava, e nenhuma outra
palavra muda.

Depois da correção há 1455 trechos (Teofilato 362, Jerônimo 239,
Crisóstomo 204; os outros autores sem mudança) e 192 ligações. Os números da
seção 1 ficam como foram dados no encerramento.

Um teste novo confere que as 15 correções estão no texto e que nenhum bloco
tem atribuição no meio, indicação no texto ou ligação começada por
minúscula, salvo «sequitur». A mesma regra, aplicada ao texto antigo, acha 11
dos 15 casos; os quatro restantes são palavras perdidas, que só a comparação
com as edições acha.

Não foram mexidos os blocos que começam por minúscula onde Vivès e Turim têm
maiúscula («simile», «invenerunt», «in hoc»): ali só a caixa difere, e
nenhuma palavra falta.

A tradução de Mc 1, já fechada, foi ajustada aos blocos novos sem mudar
palavra: a ligação juntada e o trecho de Teofilato separado. Ver o diário da
tradução, mc01.

## 10. Palavras repostas, depois do encerramento (tarefa 1-06)

Na revisão da tradução de Mc 2 (Etapa 2, ciclo 1), o tradutor perguntou por
uma conjunção que faltava numa frase de Beda («non quidem ut maneant
peccatores, ut ad poenitentiam convertantur»). O revisor comparou então todo
o latim de Marcos com as edições, palavra por palavra. Procurou toda palavra
que o OCR do archive.org de Parma e ao menos uma das outras edições (Vivès,
Turim) trazem entre as mesmas vizinhas e que falta no texto de trabalho.
Depois de tirados os casos que não são perda (as indicações «ibidem», que
ficam no cabeçalho do trecho, e um lema que o texto já dá como Turim), ficaram
nove palavras, em oito capítulos.

Todas têm a mesma causa. O OCR novo de Parma colou a palavra à pontuação
(«peccatores,sed», «per,hane», «faeeremus.si», «addieitur,.ex»), juntou duas
palavras («peraquam», «ejuaiggnoscere») ou partiu a palavra no fim da linha
sem ler o resto («ora-»; «eredant» no começo da linha seguinte). A votação
deixou a palavra cair. O responsável autorizou a correção em 24/12/2026
(«Aprovar os três»), e cada caso foi visto na imagem de Parma: nos nove, a
palavra está impressa.

| | Capítulo | Parma | Como fica |
|---|---|---|---|
| P01 | mc01 | p. 341 | «vox eadem docuit per aquam ablutionis» |
| P02 | mc02 | p. 350 | «ut maneant peccatores, sed ut ad poenitentiam» |
| P03 | mc05 | p. 367 | «ut restaurari posse non credant: ideoque» |
| P04 | mc10 | p. 396 | «quem per hanc occasionem» |
| P05 | mc11 | p. 403 | «valeant gloriam ejus agnoscere» |
| P06 | mc13 | p. 418 | «quid faceremus, si finem sciremus?» |
| P07 | mc14 | p. 425 | «illi semper orare, formam nobis tradens» |
| P08 | mc15 | p. 433 | «morti addicitur, ex eo jam mortuus» |
| P09 | mc15 | p. 434 | «aceto, obtulerunt ori ejus.» |

As correções estão em [`revisao/palavras-repostas.json`](revisao/palavras-repostas.json),
com a evidência de cada uma. `colacao_marcos.py gerar` as aplica depois das
de `segmentacao.json`, e o texto foi gerado de novo. A diferença é só das
nove palavras. A pontuação fica como estava: em P06, Parma imprime um ponto
antes de «si» (minúscula), e o texto de trabalho já tinha a vírgula de Vivès
e Turim. Os números de trechos e de ligações não mudam. A mesma comparação,
feita de novo no texto corrigido, não acha outra palavra perdida.

Um teste novo confere que as nove palavras estão no texto e que cada
evidência cita a página de Parma vista na imagem.

Das traduções já fechadas, mc02 recebeu «mas» no trecho de Beda, e mc01 não
muda, porque já lia «pela água». As duas conferências foram registradas de
novo, porque o texto latino mudou.


## 11. Falhas do latim vistas na imagem, depois do encerramento (tarefa 1-07)

Na revisão do ciclo 2 da tradução (Mc 3 a 6), o revisor achou dezesseis falhas
do latim de trabalho: palavras que a votação deixou cair, leituras em que os
dois OCRs de Parma, que leem a mesma imagem, erraram juntos, e pedaços de
texto que a divisão em trechos perdeu no fim de uma seção. O responsável
autorizou a correção em 24/12/2026 («Aprovar os três»), com uma regra
permanente (D6): o revisor corrige e registra as falhas dessas classes que a
imagem de Parma confirma, sem pedir autorização caso a caso, e as relata na
revisão do ciclo. A mesma resposta mandou procurar as mesmas classes em mc07
a mc16 antes do ciclo 3. Os erros de impressão do próprio Parma continuam na
regra D5: ficam no latim, e a tradução segue a leitura certa.

**Mc 3 a 6.** As dezesseis falhas foram corrigidas: seis leituras do OCR em
`revisao/decisoes.tsv`, sete correções da divisão em `revisao/segmentacao.json`
(S16 a S22), dois erros de impressão que a votação tinha deixado cair («des
mihi» impresso «de mihi» e «vel fine» impresso «vel sine», ambos em mc06,
agora no texto e na tabela D5), e a revisão da decisão que dava «ihi» como
erro de impressão: a imagem (p. 369) mostra «ibi», e o caso saiu da tabela.

**A busca em mc01 a mc16.** O revisor fez três comparações do texto de
trabalho com as edições e uma busca das confusões típicas do OCR:

- palavras que uma das edições (o OCR do archive.org de Parma, Vivès ou Turim)
  traz entre as mesmas vizinhas e que faltam no texto, com o texto alinhado a
  cada edição separadamente (a comparação da tarefa 1-06 exigia a palavra no
  OCR do archive.org; esta não);
- palavras do texto que diferem de uma forma em que Vivès e Turim concordam;
- palavras do texto que não aparecem nem em Vivès nem em Turim;
- formas como «eliam», «nune», «Ht», «Ei», «ae» e o «!» no lugar de uma letra.

Cada candidato foi visto na imagem de Parma (página impressa = imagem − 16).
O que a imagem confirmou foi corrigido:

| | Capítulo | Parma | Como fica |
|---|---|---|---|
| P10 | mc01 | p. 340 | «(Marc. 1 super Cujus non sum dignus)» |
| P11 | mc01 | p. 344 | «peccaverunt, et sine lege perierunt» |
| P12 | mc01 | p. 346 | «in praecepto est opus: dixit enim» |
| P13 | mc02 | p. 349 | «Sic et idem est Levi» |
| P14 | mc03 | p. 356 | «et ingressus in domum» |
| P15 | mc04 | p. 361 | «ut scilicet moverentur» |
| P16 | mc07 | p. 377 | «quae Christi sunt, intra hominem» |
| P17 | mc08 | p. 385 | «paratus est ad mortem» |
| P18 | mc09 | p. 392 | «ita jam Dei misericordia» |
| P19 | mc11 | p. 403 | «et dimiserunt eis et duxerunt pullum» |
| P20 | mc13 | p. 416 | «operatio eos qui tormenta» |
| P21 | mc14 | p. 425 | «Rursus si totam trinam negationem» |
| P22 | mc15 | p. 432 | «loca sunt in quibus truncantur» |
| P23 | mc16 | p. 441 | «annos: sic ergo credite» |

Estas catorze palavras estão em `revisao/palavras-repostas.json`, cada uma
com a evidência. Em P12 e P16 a palavra volta com a pontuação que Parma
imprime junto dela («opus:», «sunt,»).

Leituras do OCR, em `revisao/decisoes.tsv`, no bloco «Tarefa 1-07,
continuação»: 54 decisões (53 palavras e a segunda metade de «decet»).
Por classe:

- letras trocadas: «eliam» → «etiam» (sete vezes), «nune» → «nunc» (seis),
  «Ei» e «Ht» → «Et» (sete), «ae» → «ac» (três), «co» → «eo», «iude» →
  «inde», «AL» → «At», «idem» → «fidem», «Ilaec» → «Haec», «Hex» → «Rex»,
  «voeo» → «voco», «quain» → «quam», «dieitur» → «dicitur», «Eeclesia» →
  «Ecclesia», «conjugali» → «conjugati», «alii» → «alti»;
- acentos que o OCR inventou: «certüificatus», «aestüimabant»,
  «punitüivae», «fructüiferam», «pseudochristài», «internàe», «humaànae»,
  «poenitentüibus», «ÀAmputavit», «Judaàicam»;
- o «Æ» ligado de Parma, que o OCR lê «E»: «Aegyptum» (duas vezes),
  «Aestimo»;
- letras quebradas que o OCR lê «!»: «ve!» → «vel» (duas vezes, o l) e
  «u!» → «ut» (duas vezes, o t), como nos casos já registrados com «o X de
  Parma sai quebrado»;
- uma palavra partida no fim da linha: «de cet» → «decet» (mc02).

Erros de impressão de Parma achados na busca. Entram na tabela D5, e o latim
fica como Parma os imprime:

| Capítulo | Parma | Parma imprime | A tradução lê | Grau |
|---|---|---|---|---|
| mc01 | p. 338 | «ante faciam Domini» | «faciem» (Turim; Ml 3,1) | certo |
| mc01 | p. 338 | «quo nomina recte» | «nomine» (Turim; Vivès também «nomina») | provável |
| mc01 | p. 342 | «Qui enim designat nucleum» | «desiderat» (Vivès e Turim) | certo |
| mc04 | p. 357 | «et bi sunt» | «hi» (Vivès e Turim) | certo |
| mc06 | p. 373 | «multa fidelium catervae» | «multae» (Vivès) | certo |
| mc07 | p. 376 | «fonte abluit Salvatoris» | «ablui» (Vivès e Turim) | certo |
| mc14 | p. 422 | «cumque suae mentis» | «eumque» (Vivès e Turim) | certo |
| mc15 | p. 431 | «quaedam purpuram cocco» | «purpura» (Vivès e Turim) | certo |

A tabela `revisao/erros-de-parma.tsv` tem agora 95 casos (79 certos e 16
prováveis).

Ficam como estão, porque a imagem mostra que Parma imprime assim e a forma
faz sentido: «remissio quae sit» (mc03; Vivès e Turim «fit»), «inexcusabiles
fiant» (mc14; «sint»), «auctoritate sacrae Scripturae» (mc15; «sacra»), «Ei
autem» (mc16) e «renuntiant; etiam» sem «sed» (mc06; Turim traz «sed»). Dois
números que a comparação dava como perdidos («homil. 63», mc10; «cap. 23»,
mc15) estão no texto.

O latim foi gerado de novo. A diferença é só destes pontos, e não há dúvida
pendente nem decisão sem lugar.

Das traduções já fechadas, mudaram:

- mc01: a indicação de Teofilato («Do qual não sou digno») e «e sem a Lei
  pereceram»;
- mc02: «Assim também Levi»;
- mc04: «e elevados pelo intelecto» e «para que, a saber, fossem movidas».

As outras correções a tradução já lia pelo sentido; nelas mudaram só as
citações latinas das dúvidas nas especificações. As especificações de mc01,
mc04 e mc06 receberam os novos erros de Parma desses capítulos, e as seis
conferências foram registradas de novo (0 erros). mc07 a mc16 ainda não têm
tradução: o tradutor recebe o latim já corrigido. Os testes conferem as 23
palavras repostas e os 95 erros de Parma.

**Limite.** A busca acha as falhas que alguma edição denuncia. Uma falha que
as três edições repetem, ou que nenhuma comparação revela, pode ficar. A
leitura do tradutor e a do revisor, bloco a bloco ao lado do latim, continuam
como a outra rede: foi assim que as dezesseis do ciclo 2 apareceram.
