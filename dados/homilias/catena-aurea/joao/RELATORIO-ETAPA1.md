# Catena Aurea, João — Relatório da Etapa 1 (texto latino de trabalho)

O responsável autorizou esta etapa em 25/12/2026 («Autorizar Etapa 1
João»). Ela segue o plano da seção 8 do
[inventário da Etapa 0](INVENTARIO-ETAPA0.md), com o OCR novo das imagens de
Parma no lugar de Turim, que não tem o volume de João. Base: Parma, tomo 12
(D4). Vivès (tomo 17) serve para conferir a leitura do OCR. O texto do Corpus
Thomisticum também serve só para conferir (D8): nada dele entra no projeto.

## 1. Resultado

O texto latino de trabalho de João está em [`latim/`](latim/), em 22
arquivos:

- `jo00.txt`: o prefácio, com a epígrafe (Isa. 6); João não tem epístola
  dedicatória;
- `jo01.txt` a `jo21.txt`: os 21 capítulos.

Cada capítulo traz:

- as seções (`@secao`), com o alcance na Vulgata e na numeração atual e as
  páginas de Parma;
- em cada seção, o texto do Evangelho (`@evangelho`);
- os trechos do comentário (`@trecho`), cada um com o autor e a indicação da
  obra;
- as frases de ligação («Sequitur: …», `@ligacao`).

| | |
|---|---|
| seções | 192 (todas as da tabela) |
| trechos | 2754, de 16 autores (Agostinho 964, Crisóstomo 790, Teofilato 248, Alcuíno 177, Orígenes 165, Beda 162, Gregório 117, Hilário 85 e mais oito) |
| ligações | 95 |
| palavras | cerca de 185.700 |
| decisões na imagem de Parma | 10.639, em [`revisao/decisoes.tsv`](revisao/decisoes.tsv) |
| dúvidas pendentes | nenhuma |
| erros de impressão de Parma mantidos no texto (D5) | 210, em [`revisao/erros-de-parma.tsv`](revisao/erros-de-parma.tsv) |

João tem pouco mais do dobro do texto de Marcos (cerca de 86.800 palavras),
e quase sete vezes o número de decisões (1561 em Marcos). A diferença vem de
o OCR novo ter lido pior este tomo (ver a seção 5) e de haver só três
leituras em vez de quatro.

## 2. Como o texto foi feito

1. **Três leituras** (tarefa 1-01): os OCRs do archive.org de Parma e de
   Vivès e um OCR novo das imagens de Parma (Tesseract, latim). O OCR novo
   dá a posição de cada palavra na página. Procedência e sha256 em
   [`fontes/fontes.json`](fontes/fontes.json).
2. **Colação** (tarefa 1-02): as leituras foram alinhadas palavra a palavra
   e votaram. Concordaram 145.023 palavras por unanimidade e 31.073 pela
   maioria. Como duas leituras são da mesma edição, a concordância delas
   contra Vivès não basta: cada diferença entre palavras latinas válidas de
   Parma e de Vivès foi para a imagem.
3. **Conferência na imagem** (tarefa 1-03, um commit por capítulo). Foram
   vistos na imagem de Parma:
   - cada dúvida;
   - os números, as indicações de obra e as rubricas;
   - os resíduos achados pelas varreduras (sinais, letras soltas, palavras
     repetidas, aspas e parênteses desiguais, pontos no meio da frase,
     minúsculas depois de ponto).

   Quando Parma tem a leitura, segue-se Parma (D4). Toda decisão fica em
   `revisao/decisoes.tsv`, com a chave da palavra na página
   (`l<imagem>:<x>:<y>`) e uma nota quando a leitura não é a da imagem tal
   qual.
4. **Conferência com o Corpus Thomisticum** (D8). O responsável concordou
   em usar o Corpus só para rever, sem copiar nada dele. Os capítulos 20 e
   21 foram conferidos assim no fim da 1-03, e os capítulos 0 a 19, de novo,
   na 1-04. Cada diferença entre o nosso texto e o do Corpus voltou à imagem
   de Parma, e a decisão é sempre a da imagem.

   Não precisaram de imagem:
   - as referências bíblicas e as indicações de obra, que o Corpus põe
     noutro lugar;
   - as diferenças só de grafia («quicquid» e «quidquid», «coelum» e
     «caelum»);
   - as palavras que já tinham decisão de erro de Parma.

   Nos capítulos 1 a 19: 1707 diferenças, 1046 vistas na imagem, 436
   decisões novas ou refeitas. O programa está em
   `ferramentas/homilias/catena/conferir_corpus.py`. As páginas do Corpus e
   a saída do programa ficam fora do projeto, e um teste confere que não há
   nenhuma delas no repositório.
5. **Fora do texto:** as notas de rodapé dos editores de Parma, os
   cabeçalhos, os números de página e as linhas de sujeira. São 1438
   linhas, listadas em [`revisao/notas-tiradas.tsv`](revisao/notas-tiradas.tsv).
   As indicações de obra entre parênteses ficam no texto.

As ferramentas são as de Marcos (`ferramentas/homilias/catena/`), adaptadas
a João sem mudar o resultado de Marcos. Gerado de novo com as ferramentas
como estão no fim da 1-04, Marcos fica igual ao publicado.

## 3. O que garante o texto

Testes automáticos (`ferramentas/testes/catena.test.mjs`, junto com os do
site; 910 passam). Eles conferem:

- as 192 seções cobrem, em ordem, todos os versículos dos 21 capítulos, na
  Vulgata e na numeração atual;
- a tabela conferida na 1-04, com as sete seções que mudaram;
- cada dúvida tem lugar na imagem de Parma, e os erros que os dois OCRs de
  Parma repetem não passam sem ir à imagem;
- nenhum trecho fica vazio, e nenhuma rubrica leva a primeira frase do
  trecho;
- a última palavra de cada seção fica nela, mesmo quando o número da seção
  seguinte se perdeu no OCR;
- as rubricas com a obra abreviada ficam inteiras;
- as fontes, conferidas pelo sha256; a Vulgata fica só no cache;
- a tabela dos erros de Parma: cada linha com a nota da sua decisão, a forma
  de Parma presente no texto e a leitura que a tradução segue;
- nenhuma página do Corpus no projeto.

O gerador (`colacao_joao.py gerar`) informa, no fim: nenhuma dúvida pendente
e nenhuma decisão sem a sua palavra.

A ferramenta também confere a divisão de cada seção:

- o Evangelho começa pelo primeiro versículo do alcance na Vulgata;
- o Evangelho acaba pelo último;
- o comentário começa onde Vivès põe o número da seção.

As duas primeiras conferências passam em todas as seções, com as exceções
vistas na imagem da seção 4. A terceira passa em 88 das 192 seções. Nas
outras 103, o OCR de Vivès não dá um número que se alinhe com o começo do
comentário. Numa (Jo 1,10, seção 12), o OCR lê «42.» onde o lema, logo
antes, traz «12.». Vivès confirma os números onde os traz. Os limites das
seções vêm dos parágrafos numerados do bloco do Evangelho de Parma e dos
números do comentário de Parma, conferidos na 1-02 e, onde houve aviso, na
imagem.

## 4. A tabela das seções

A tabela [`secoes.json`](secoes.json) foi revista na 1-02 pelos parágrafos
numerados do bloco do Evangelho de Parma. A tabela provisória da Etapa 0
fica guardada sem mudança em `revisao/secoes-provisorias-etapa0.json`. Na
1-04, a tabela foi conferida com o texto estabelecido, e cada aviso foi visto
na imagem.

- **Versículos partidos.** Em quatro passagens Parma começa um parágrafo no
  meio do versículo, e a numeração atual parte o versículo no mesmo lugar.
  Sete seções mudaram de alcance; cada uma leva o campo `conferencia_1_04`:
  - Jo 11,41: «Tulerunt ergo lapidem.» fecha a seção 6 (11,33-41), e a
    seção 7 (11,41-46) começa em «Jesus autem elevatis sursum oculis»;
  - Jo 19,12: «Et exinde quaerebat Pilatus dimittere eum.» fecha a seção 3
    (19,9-12), e a seção 4 (19,12-16) começa em «Judaei autem clamabant»;
  - Jo 19,16: «Tunc ergo tradidit eis illum, ut crucifigeretur.» fecha a
    seção 4, e a seção 5 (19,16-18) começa em «Susceperunt autem Jesum»;
  - Jo 19,24: a seção 7 (19,23-24) acaba em «miserunt sortem.», e a seção 8
    (19,24-27) começa em «Et milites quidem haec fecerunt.».
- **Versículos divididos de outro modo na Vulgata Clementina.** Em três
  passagens, Parma divide como a numeração atual. A tabela não muda, e os
  casos ficam registrados na ferramenta (`FIM_DIFERENTE` e
  `INICIO_DIFERENTE`):
  - «Respondit itaque Jesus, et dixit eis» está no fim de 5,18 na
    Clementina e no começo de 5,19 hoje;
  - «alioquin propter opera ipsa credite» está no começo de 14,12 na
    Clementina e no fim de 14,11 hoje;
  - «Haec autem vobis ab initio non dixi, quia vobiscum eram» está no começo
    de 16,5 na Clementina e no fim de 16,4 hoje.
- **Acréscimos de Parma ao texto da Vulgata**, que ficam no texto, como
  Parma os imprime, com registro:
  - «Patris» no fim de Jo 5,30 («voluntatem ejus qui misit me Patris»);
  - «Et ait discipulis suis.» antes de Jo 14,1.

Nos cabeçalhos das seções, as páginas do Evangelho, que vem todo no começo
do capítulo, aparecem separadas das do comentário.

## 5. Defeitos achados e corrigidos

Na ferramenta, todos corrigidos. Depois de cada correção, os capítulos já
feitos foram gerados de novo:

- **A última palavra da seção.** Quando o número de uma seção se perdia e o
  parágrafo começava pelo nome do autor, a palavra de antes era tomada pelo
  número perdido. Oito palavras voltaram (em jo02, jo06, jo07, jo08, jo11,
  jo12 e jo18; por exemplo «moriturus.», «angustiarum.», «frustrarentur.»).
- **Rubricas com a obra abreviada.** Exemplos: «de ver. Dom. (serm. 38)» e
  «contra ser. Arian. (cap. 9)». A indicação fechava no primeiro ponto, e o
  resto ia para o texto. A regra nova acertou 29 rubricas em dez capítulos.
- **Trechos que começavam por minúscula** e uma **rubrica de Agostinho que
  levava a primeira frase do trecho** (1-04).
- **A conferência da divisão** contava como uma só a palavra decidida que
  junta duas («unum sumus.», «apprehendant eum.»). Agora conta duas.

No OCR novo, os defeitos mais frequentes deste tomo foram:

- palavras juntadas («curaviteum», «siin»);
- palavras perdidas no começo da linha («a Caipha», «a quo»);
- o «I» itálico de «In» e de «Illi», que se perde;
- o «e» e o «c» itálicos, que se trocam («eum» e «cum», «eis» e «cis»).

Este último defeito também enganou a leitura da imagem com pouca ampliação.
Quatro decisões tomadas na 1-03 como «como na imagem» estavam erradas: o
Corpus as fez rever, e a imagem ampliada quatro vezes as desfez:

- «cum» por «eum» em «Spiritum autem veritatis eum vocat» e em «Et ligaverunt
  eum;»;
- «dandas» por «dandus»;
- «et» por «et jam».

Depois disso, todas as decisões sem nota que ainda diferem do Corpus foram
procuradas nos 22 capítulos. Nenhuma é de «cum»/«eum» ou «cis»/«eis». Uma foi
refeita: em «venit ad eam.» (jo11), a letra do meio está gasta e Vivès traz
«eam», e a decisão ficou como erro de Parma (a leitura é «eum», Jo 11,29).

Também foram corrigidos na 1-04:

- «suam.» (Jo 7,53), que fica sozinho na última linha da coluna do
  Evangelho. O OCR o perdera, e a 1-03 o dera, por engano, como omissão de
  Parma. Achado pela conferência da divisão;
- quatro palavras partidas ou juntadas, vistas na imagem. O filtro do Corpus
  as tomava por diferença de grafia, e por isso não iam à imagem. Três
  estavam divididas no fim da linha, com hífen, e o texto as deixava em
  duas: «persecutionem», «sine» e «utcumque». A quarta, «Ac si», o OCR
  juntara. As outras 21 desse tipo estão como Parma imprime («quo ad»,
  «non nisi», «idest», «teipso», «nosipsos»). «sit irent», com um espaço no
  meio da palavra, fica como erro de Parma (seção 6).

## 6. Os erros de impressão de Parma (D5)

A decisão D5 vale para João como valeu para Marcos. O erro de Parma fica no
latim, como Parma o imprime, com a nota «Parma imprime «X»; a leitura é
«Y»». A tradução segue Y. A tabela
[`revisao/erros-de-parma.tsv`](revisao/erros-de-parma.tsv) tem as colunas
da de Marcos:

- `chave`, `capitulo`, `pagina`;
- `grau`;
- `parma`: a forma impressa por Parma;
- `a_traducao_le`: a leitura que a tradução segue;
- `contexto`;
- `nota_da_decisao`;
- `observacao`.

São 210 casos, todos de grau «certo»:

- 200 tirados das notas das decisões («a leitura é «Y»» ou «erro de
  impressão de Parma; Vivès «Y»»): letras trocadas, números de referência
  e sinais (por exemplo, um ponto onde a frase pede vírgula);
- 6 omissões, com a leitura escrita à mão:
  - «aeternam» (Jo 3,15);
  - «bibere» (Jo 4,10);
  - «mihi» (Jo 12,26);
  - «Quare» (Jo 13,37);
  - «si» (1 Jo 1,8);
  - «in» («in me in ista nocte»);
- 4 com a leitura escrita à mão por outro motivo:
  - três repetições na passagem da linha («se se», «est est», «de de»);
  - «sit irent», palavra que Parma imprime com um espaço no meio.

Ficam fora da tabela:

- as decisões que já põem no texto a leitura certa, porque a letra saiu mal
  impressa e se vê qual é («custodias», «Jesus»);
- a segunda nota do mesmo «de de».

Nenhum caso precisa de decisão nova do responsável: todos seguem a D5.

## 7. Limites

- Não há uma terceira edição independente de domínio público acessível para
  João. Onde o OCR de Parma, o OCR novo e Vivès erram igual, só a imagem ou
  o Corpus mostram o erro. O Corpus foi usado nos 22 capítulos, mas é uma
  edição moderna com leituras próprias. Por isso as diferenças em que a
  imagem confirma Parma ficam como Parma (D4), e foram muitas. Exemplos:
  «primum», «extenuatur», «soneti».
- As indicações de obra e os números das referências foram conferidos na
  imagem onde as leituras divergiam ou onde o Corpus diferia. Não foram
  conferidos com as obras dos Padres.
- O número de Vivès confirma só 88 das 192 seções (seção 3).
- A estimativa de que a Etapa 1 de João levaria o dobro da de Marcos
  (inventário, seção 8) ficou curta, pelo número de decisões (seção 1).

## 8. O tempo e o caminho para Lucas e Mateus

Pelos horários dos commits (UTC), a 1-01 ficou pronta em 25/12/2026 às
20h29, e a 1-04 termina em 26/12/2026 com este relatório. A maior parte do
tempo foi a leitura palavra a palavra na imagem (1-03).

A segunda passagem com o Corpus, já sobre o texto limpo, levou cerca de 8
minutos por capítulo: do commit do capítulo 8, às 17h45, ao do capítulo 19,
às 19h13.

Para Lucas e Mateus, o Corpus pode entrar desde o começo da Etapa 1. A
imagem continua decidindo tudo, mas o que vai a ela passa a ser,
principalmente:

- o que o Corpus e as leituras de Parma e Vivès não confirmam;
- as dúvidas da votação.

A medida do tempo será feita no primeiro capítulo do próximo livro e
informada ao responsável antes de seguir.

## 9. Próximo passo

A Etapa 2 (tradução de João) depende de autorização do responsável. A ordem
da tradução (a do livro ou a do calendário) fica para o plano dos lotes,
como diz a decisão D7.

## 10. Pontos falsos do OCR novo, depois do encerramento (tarefa 1-05)

No piloto da tradução (tarefa 2-01), a leitura de Jo 1,1-2 mostrou pontos que
Parma não imprime: «Hoc erat in principio apud. Deum», «Deus erat. Verbum». Na
imagem não há ponto. O OCR novo põe um ponto depois da palavra, antes de um
nome em maiúscula ou de uma palavra em itálico. A votação o deixou porque o OCR
de Vivès alinhou outro sinal no mesmo lugar.

A procura foi feita nos 22 capítulos, de dois modos:

- as palavras sem decisão em que só o OCR novo lê ponto antes de maiúscula
  (86);
- as palavras seguidas do Evangelho do capítulo, citadas no comentário com um
  ponto no meio (17).

Só 11 ficaram fora da imagem: os pontos antes de uma rubrica de autor ou de
«Sequitur», que são fim de trecho. Os outros foram vistos na imagem; os que
tinham dúvida, ampliados duas a três vezes. O resultado:

- **45 pontos falsos tirados.** Por exemplo: «Numquid a Galilaea venit
  Christus?» e mais duas vezes «venit Christus?» (jo07), «Cum ergo audisset
  Pilatus», «Cum ergo accepisset Jesus», «Da gloriam Deo», «Ex gestis Concilii
  ephesini», e «de qua di-|cit Apostolus», dividida no fim da coluna.
- **4 sinais corrigidos.** Três são dois-pontos («dicit:», «illis:»,
  «dicit:») e um é vírgula («resurrectionem,»).
- **Os demais ficam.** São fins de frase verdadeiros, alguns com o ponto mal
  impresso: «accipitis.», «mendax.», «mihi.», «vado.».

São 49 decisões novas em `revisao/decisoes.tsv`, com a nota «achado na
tradução de João (tarefa 2-01, piloto)». O total passa a 10.688 decisões.

Em Marcos, a mesma procura não acha nenhum caso. A tabela dos erros de Parma
não muda (210 casos).

## 11. Erro de Parma achado na tradução (tarefa 2-01)

Na tradução do piloto (Etapa 2, tarefa 2-01, 27/12/2026), a leitura de Agostinho na
seção 1 do capítulo 1 (Sobre as palavras do Senhor, sermão 38) achou um erro de impressão
que a Etapa 1 não tinha posto na tabela: Parma imprime «In illo autem genere
similitudinem quod nos dedimus» (p. 260, l272:2271:2352); a leitura é «similitudinum»,
como «in uno genere similitudinum» poucas linhas antes, no mesmo trecho. A forma foi vista
na imagem ampliada três vezes e fica no latim como Parma a imprime (D5); a decisão foi
gravada em `revisao/decisoes.tsv` e a tabela `revisao/erros-de-parma.tsv` passa de 210 para
211 linhas. As contas das seções 1 e 6 deste relatório são as do encerramento (210) e não
foram refeitas.
