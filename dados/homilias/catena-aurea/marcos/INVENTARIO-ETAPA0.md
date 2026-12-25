# Catena Aurea sobre Marcos: inventário (Etapa 0)

Feito em 23/12/2026, depois da aprovação do piloto de Marcos pelo responsável
(«Aprovar piloto Marcos»; decisões D1 a D4 em `../registro-editorial.json`).
Nada foi aplicado ao site. As contagens vêm do OCR do archive.org e são
aproximadas; a Etapa 1 as confere com o texto latino estabelecido.

## 1. As três testemunhas

| Edição | Identificador no archive.org | Palavras de Marcos no OCR (aprox.) |
|---|---|---|
| Parma, Fiaccadori, tomo 11 (base, D4) | `sanctithomaeaqui11thom` | 104 mil |
| Paris, Vivès, 1871, tomo 16 | `doctorisangelici16thom` | 104 mil |
| Turim, Marietti, 1902, volume 1 | `catenaaureainqua0000stho` | 96 mil |

As três trazem o mesmo texto, com a mesma divisão em seções e as mesmas
indicações de obra entre parênteses. Cada OCR tem seus erros típicos:

- **Parma**, o mais ruidoso: troca *e* por *c* e *t* por *l* («csl» por
  «est», «Chrisli» por «Christi»).
- **Vivès**: troca *li* por *h* («ahquem» por «aliquem»).
- **Turim**: perde o *ae* («Judea» por «Judaea») e deforma os nomes em
  versalete («Bepa» por «Beda»).

As notas de rodapé de Parma dão variantes das edições anteriores («Al.»). As
de Vivès comparam edições (A, B, C, D, Parma, Nicolai).

## 2. Estrutura

- Cada capítulo traz o texto do Evangelho dividido em **seções numeradas**,
  seguido do comentário, seção por seção, com o mesmo número. Em Parma e em
  Turim, o texto do capítulo inteiro vem antes do comentário; em Vivès, cada
  seção do Evangelho vem logo antes do seu comentário.
- Cada trecho começa pelo **nome do autor**. Em seguida vem, quase sempre
  entre parênteses, a indicação da obra («hom. 15 in Matth.»,
  «super Marcum»), acréscimo dos editores.
- Dentro do comentário, fórmulas como «unde sequitur: …» retomam as palavras
  do versículo que vai ser comentado.
- Marcos tem **105 seções**, de 1 a 20 versículos cada:

| Capítulo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seções | 13 | 4 | 6 | 5 | 3 | 8 | 4 | 5 | 6 | 8 | 5 | 7 | 7 | 12 | 8 | 4 |

A tabela completa, com o alcance de cada seção, está em
[`secoes.json`](secoes.json). Ela foi feita pelo alinhamento automático do
texto do Evangelho de cada capítulo (OCR de Turim e de Parma) com a Vulgata
Clementina. Duas seções começam no meio de um versículo (Mc 6,6 e Mc 15,20).
Cinco alcances vieram de Parma, porque o OCR de Turim falhou (Mc 6, seção 1;
Mc 12, seções 2 e 3; Mc 14, seções 10 e 11). Um foi inferido pela sequência
das seções vizinhas (Mc 9, seção 1). A tabela é provisória: a Etapa 1 a
confere com o texto estabelecido.

## 3. Numeração dos versículos

A Catena segue a Vulgata, e a numeração da Vulgata Clementina difere da atual
(a das leituras do site) em Marcos em dois lugares:

- **Mc 4,40** da Vulgata é hoje **Mc 4,40-41**;
- **Mc 8,39** da Vulgata é hoje **Mc 9,1**, e **Mc 9,1-49** é hoje
  **Mc 9,2-50**.

Nos outros capítulos a numeração é a mesma. A tabela traz as duas
numerações. Exemplo: a Transfiguração, lida no site como Mc 9,2-10,
corresponde a Mc 9,1-9 na Vulgata (seções 1 e 2 do capítulo 9).

## 4. Correspondência com as leituras do site

- O índice das leituras (`dados/leituras/indice.json`) tem **77 Evangelhos
  de Marcos diferentes**, em **152 chaves** (domingos do Ano B, dias de semana
  e outras celebrações).
- Cada leitura cai em 1 a 3 seções da Catena: 43 leituras em uma seção, 26 em
  duas e 8 em três.
- O comentário latino que corresponde a uma leitura tem, na mediana, cerca de
  **1.200 palavras**: uma leitura de 10 a 15 minutos, depois de traduzida.
- **83 das 105 seções** caem em algum dia. As 22 que não caem são Mc 11,1-10,
  Mc 13,1-20 e a Paixão (Mc 14–15), salvo Mc 14,12-16 e 14,22-31. Mc 13,1-20
  não é lido na Missa. A Paixão e Mc 11,1-10, porém, deveriam cair no Domingo
  de Ramos do Ano B. O índice das leituras do site traz em `ramos-B` as
  leituras de Corpus Christi, e em `ramos-A` e `ramos-C` falta a Paixão. Isso
  está registrado como observação O1 em `../registro-editorial.json`, sem
  correção (não é deste trabalho). Uma segunda observação, O2, registra a
  referência «Mc 9,41-43.45-56.47-50» de `TC-7-quinta-II`.

  *Nota posterior (25/12/2026):* o responsável pediu a correção, e as duas
  observações foram corrigidas no índice das leituras, com as fontes
  registradas lá. Agora só as 4 seções de Mc 13,1-20 ficam sem dia.

## 5. Autores citados

Contagem aproximada das atribuições no OCR de Vivès, cujos nomes são os mais
legíveis (o OCR deforma alguns; os números são só ordem de grandeza):

| Autor | Atribuições |
|---|---|
| Beda | cerca de 120 |
| Crisóstomo | cerca de 114 |
| Jerônimo | cerca de 106 |
| Teofilacto | cerca de 88 |
| Agostinho | cerca de 66 |
| Glosa | cerca de 47 |
| Gregório Magno | cerca de 23 |
| Orígenes, Remígio, Severiano, Hilário, Ambrósio, Cirilo, Leão, Vítor, Pedro Crisólogo | menos de 10 cada |

São cerca de 590 trechos. A nota geral sobre a autoria (D3) terá de tratar de
dois casos. Ambos são conhecimento geral, não conferido numa fonte do
projeto, e devem ser confirmados antes de entrar no site:

- o comentário de «Jerônimo» sobre Marcos é hoje tido como de outro autor;
- boa parte do «Crisóstomo» sobre Marcos vem da cadeia grega atribuída a
  Vítor de Antioquia.

## 6. Amostra de colação: Mc 1, seções 6 e 7

O comentário das seções 6 e 7 do capítulo 1 corresponde a Mc 1,14-20, o
Evangelho do 3º domingo do Tempo Comum do Ano B. Ele foi comparado palavra a
palavra nas três testemunhas:

- 1.149 palavras em Parma. Em 711 posições as três leem o mesmo, depois de
  igualar *ae/e*, *j/i* e *u/v*.
- Na maior parte das outras, uma testemunha erra e as outras duas concordam
  («el», «et», «et»).
- Em 91 posições (8%) não há duas iguais. Quase todas são erros de OCR em
  que uma das leituras é o latim correto («tribuilur», «tribsiitur»,
  «tribuitur»). Um léxico latino resolve esses casos automaticamente.
- **Diferenças reais entre as edições**, que pedem a imagem de Parma:
  - «appropinquabit» (Parma e Turim) e «appropinquavit» (Vivès, como a
    Vulgata);
  - «designat» (Parma) e «desiderat» (Vivès e Turim);
  - na seção 5, a homilia de Crisóstomo citada: «hom. 15» (OCR de Parma),
    «hom. XIII» (Vivès), «hom. 18» (Turim). **Resolvido na imagem** (seção 7
    deste inventário): Parma imprime «hom. 13». O 3 desse tipo tem o alto reto e o OCR o lê
    como 5. A homilia 13 de Crisóstomo sobre Mateus é a da tentação (Mt 4),
    o que também confere.

Os casos que pedem a imagem foram poucos na amostra. A extrapolação, que é só
uma estimativa, dá algumas centenas para todo o Marcos.

## 7. Imagens das páginas

O texto do OCR é lido pelo endereço `archive.org/stream/…`. As imagens das
páginas, no começo, não: os servidores de imagens do archive.org não estavam
liberados na rede desta sessão. Em 23/12/2026 o responsável liberou
`iiif.archive.org`, e as imagens passaram a ser lidas por ele. Assim:

- **Parma, tomo 11:** a imagem de número *n* no archive.org é a página
  impressa *n* − 16. Isso foi conferido nas imagens 300, 356, 357, 362 e 368
  (páginas 284, 340, 341, 346 e 352). Mc 1,9-13 está na página 341.
- **Prova:** a dúvida «hom. 15 / XIII / 18» da amostra (seção 6 deste
  inventário) foi resolvida na página 341 de Parma, que imprime «hom. 13».
- **Lição para a Etapa 1:** onde o OCR de Parma traz um 5 numa indicação de
  obra, pode ser um 3.

## 8. Plano proposto para a Etapa 1 (texto latino de trabalho)

1. **Arquivos.** Um arquivo por capítulo, `marcos/latim/mcNN.txt`, com
   marcação simples: `@secao N | Mc c,v-v (Vulgata) | Mc c,v-v (atual)`, o
   texto do Evangelho da seção e cada trecho com `@trecho Autor |
   indicação`, seguido do texto.
2. **Colação automática.** Para cada seção, as três testemunhas são
   comparadas palavra a palavra, com Parma como referência (D4):
   - as três iguais: aceita-se;
   - duas iguais e a terceira com erro de OCR: aceita-se a maioria;
   - diferença real entre edições, ou nenhuma maioria entre palavras
     latinas: vai para a lista de dúvidas.
3. **Dúvidas na imagem.** A lista de cada capítulo é conferida na imagem de
   Parma, pelo `iiif.archive.org`; quando Parma tem a leitura, segue-se
   Parma (D4). As decisões ficam
   registradas, como na Etapa 1 de Vianney.
4. **O que fica fora do texto.** As notas de rodapé dos editores (variantes
   e aparato) não entram no texto de trabalho. As indicações de obra entre
   parênteses ficam e serão dadas na tradução de forma curta; seus números
   são conferidos na imagem só onde as testemunhas divergem.
5. **Conferência.** Testes para:
   - as 105 seções cobrirem todos os versículos;
   - todo trecho ter autor;
   - não sobrar resíduo de OCR (números de página, cabeçalhos, hifenização).
6. **Ritmo.** Um commit por capítulo. A tabela de seções é confirmada
   capítulo a capítulo.

Depois da Etapa 1, a Etapa 2 (tradução) adapta a oficina de Vianney ao
latim. A Etapa 3 monta o índice próprio e o cartão do dia (D2), primeiro em
prévia.
