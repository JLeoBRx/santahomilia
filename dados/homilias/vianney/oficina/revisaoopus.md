# Revisão (oficina de tradução, Etapa 2)

Este arquivo é do **revisor**. O tradutor lê, mas não altera. Aqui ficam:

- a próxima tarefa;
- a revisão de cada entrega, com itens numerados e um veredito;
- o fechamento de cada sermão aprovado.

As regras do trabalho estão em `INSTRUCOES-SONNET.md`. O tradutor responde no
seu diário, `diariologSonnet.md`, seção «Resposta à revisão» (instruções,
seção 9).

**Vereditos:**

- **DEVOLVIDO:** o tradutor responde a cada item, corrige e entrega de novo.
- **APROVADO PARA FECHAMENTO:** o revisor passa o rascunho para `portugues/`,
  registra a conferência, copia a entrada para o diário oficial e atualiza o
  registro editorial.

## Estado

| Ciclo | Sermão | Situação |
|---|---|---|
| 1 | v27 | aprovado na revisão 2 e fechado (2026-12-21): `portugues/v27.txt`, `revisao-traducao/v27.json`, entrada no diário oficial; aprovado pelo responsável em 2026-12-21 |
| 2 | v28 | autorizado pelo responsável em 2026-12-21 («Aprovar e seguir v28»); com o tradutor |

## Próxima tarefa

### Ciclo 2 — v28, «Para o dia da Ascensão»

**Autorizado pelo responsável em 2026-12-21 («Aprovar e seguir v28»).**

- **Sermão:** tomo 2, ordem 6. Cerca de 6.500 palavras, 19 parágrafos e 1
  nota (de 1883, do próprio Vianney).
- **Tarefa no registro editorial:** 2-11, registrada pelo revisor no
  fechamento.
- **Entregas:** as mesmas do ciclo 1 (`oficina/rascunhos/v28.txt`,
  `oficina/especificacoes/v28.json` e a seção `## v28` no diário de
  trabalho).

**Lições do ciclo 1 (valem desde a primeira entrega):**

1. **Citações copiadas do arquivo, nunca de memória.** Rode
   `verificar-diario v28` antes de entregar; tem de dar 0.
2. **Guarde o «antes» de cada mudança da segunda leitura** no momento em que
   a fizer. Sem ele, a mudança não entra na conferência.
3. **Exame de aviso só com a causa verificada.** Conte as frases dos dois
   lados; não deduza.
4. **«Erro da edição»** só para erro de impressão lido pelo sentido; o resto
   é «como a edição dá».
5. **Tratamento:** o «tu» depende de uma marca de singular no francês
   (R-v27-01). Uma palavra que serve aos dois números («malheureux») não
   basta; um plural («ingrats») devolve ao «vós».

**Pontos que pedem atenção neste sermão:**

1. **«mon ami» aparece 18 vezes.** Cada trecho em «tu» precisa de uma linha
   no log com o começo e o fim, e a marca de singular que o justifica.
2. **64 parênteses no francês.** Cada um tem a sua linha no log: palavra
   suprida por 1883 ou parêntese do autor, e onde ficou no português.
3. **Epígrafe em quatro linhas.** A tradução do francês ocupa duas linhas
   («…vous est promise / dans le ciel.»). A quebra fica no ponto
   correspondente, como em v26.
4. **Nota 1, do próprio Vianney.** É uma frase do sermão, não uma
   referência: traduz-se inteira, com «(Nota do Venerável.)».
5. **Latim fora da epígrafe.** Há uma citação latina no corpo: fica letra por
   letra, com a pontuação brasileira.

## Ciclos concluídos

### Ciclo 1 (concluído) — v27, «Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas»

- **Sermão:** tomo 2, ordem 5. Cerca de 5.860 palavras, 19 parágrafos e 10
  notas (5 de 1883 e 5 de 1893).
- **Tarefa no registro editorial:** 2-10. O revisor a registra no fechamento;
  o tradutor não mexe no registro.
- **Entregas:**
  - `oficina/rascunhos/v27.txt`;
  - `oficina/especificacoes/v27.json`;
  - a seção `## v27` no `diariologSonnet.md`, com as partes A a H das
    instruções (seção 8).

**Pontos que pedem atenção neste sermão.** Não são decisões prontas. São
lugares em que o revisor vai olhar com cuidado, e cada um deve ter as suas
linhas no log.

1. **Cabeçalho sem linha de ocasião.**
   - As duas linhas do cabeçalho são o título («SUR LES ROGATIONS, LES
     PROCESSIONS, / L’Abstinence et les Quatre-Temps»).
   - Ficam duas linhas, com as maiúsculas da edição em cada uma.
2. **Referência da epígrafe.**
   - A referência é «(II Liv. des Rois, VI, 2).», com o ponto fora do
     parêntese.
   - Na tradução, a última linha tem de ser só o parêntese (instruções,
     seções 5 e 6.8; a regra dos livros dos Reis está nas «Escolhas gerais»
     do diário oficial).
   - O nome do livro nas Bíblias de hoje se registra no log e na entrada
     **somente se for conferido**.
3. **«Quatre-Temps».** O precedente é v16: «jeûnes des Quatre-Temps» →
   «jejuns das Quatro Têmporas». Procure, com grep, as outras palavras do
   título («Rogations», «processions», «abstinence») nas traduções já feitas
   antes de fixá-las.
4. **Parênteses.**
   - Há cerca de duas dezenas de parênteses no francês. Uma parte são palavras
     supridas pelo editor de 1883.
   - Cada parêntese tem uma linha no log, dizendo se é palavra suprida ou
     parêntese do autor e onde ficou no português.
   - A contagem de «(» e «)» por bloco tem de bater (a ferramenta confere).
5. **Interjeições e «M.F.».**
   - São 37 «M.F.», 11 «Hélas» e 2 «Eh bien».
   - Cada interjeição juntada à frase seguinte entra no log e no exame dos
     avisos de frases.
6. **Notas.**
   - As de 1893 e as de 1883 se traduzem.
   - Nas notas, os títulos de livros e os nomes de autores ficam como estão.
   - As referências bíblicas vão para o padrão brasileiro.

## Revisões

Uma seção por entrega, da mais antiga para a mais nova.

### Revisão 1 (v27) — 2026-12-21

**Veredito: DEVOLVIDO.**

**Juízo geral.** O revisor leu a tradução inteira ao lado do francês. Ela é
fiel e completa: nenhuma frase foi omitida e o tom do púlpito ficou. O método
foi seguido no essencial:

- as 23 palavras supridas por 1883 estão no lugar certo;
- os erros da edição foram lidos pelo sentido;
- «tourner contre» → «voltar-se para», como em v26;
- o «tu» do relato de Santa Felicidade está correto;
- a pontuação de 1883 foi conservada;
- os avisos foram explicados pelas interjeições.

As medidas estão limpas: `medir-rascunho` dá 0 erros,
`verificar-espec` dá 0 problemas e os testes passam.

O texto pede só três correções (R-v27-01 a R-v27-03). O que impede a
aprovação é a **documentação**. O diário cita, em 40 lugares, trechos que não
estão nos textos (R-v27-04). Em alguns casos a justificativa se apoia
justamente na citação errada. Além disso, a especificação não traz todas as
mudanças, e um dos exames de aviso explica uma diferença com uma causa que
não existe. A regra 2 da seção 3 («Não invente») vale também para as
citações.

#### Texto

**R-v27-01 | §4 | tratamento (responde a G-01).**

- **Antes:** «– Infeliz, terás bastante tempo de te arrepender!...» e «vai,
  infeliz, sois ingratos; o bom Deus vos espera diante do seu tribunal».
- **Depois:** «– Infelizes, tereis bastante tempo de vos arrepender!...» e
  «ide, infelizes, sois ingratos; o bom Deus vos espera diante do seu
  tribunal».
- **Motivo:** o «tu» depende de uma marca de singular no francês (instruções,
  seção 6.2).
  - «– Malheureux, vous aurez bien le temps de vous repentir !...» responde à
    objeção dos fiéis («– Mais, me direz-vous, c’est la compagnie.»), depois
    de «M.F.» e de verbos no plural. «Malheureux» serve aos dois números, e
    nada ali é singular. Fica «vós».
  - O «tu» começa em «Eh ! quoi, mon ami, vous craignez le monde» e vai até
    «à la vue d’une foule immense de monde ;».
  - Em «allez, malheureux, vous êtes ingrats ;» o plural «ingrats» marca a
    volta aos fiéis. Por isso a frase inteira vai para «vós», imperativo
    incluído. A edição não mistura os números; a mistura «vai… sois» era da
    tradução.
- **Ficam como estão:**
  - «Vai, miserável, vai comer a tua carne», porque «misérable» é singular;
  - o plural de «sois bem tão belas relíquias», pela regra do plural na frase
    em «vós».
- **Precedente citado em §4-07:** «Vai, infeliz» (v18) não serve. Ali o
  francês já está em «tu» («Va, malheureux, lui dit le prophète Amos»).
  Retire-o.

**R-v27-02 | §5 | regência.**

- **Antes:** «contenta-se com esse pouco, se o fazemos bem e de bom coração:
  isto é, do jejum e das outras boas obras que pudermos (fazer)».
- **Depois:** «… isto é, com o jejum e com as outras boas obras que pudermos
  (fazer)».
- **Motivo:** o «isto é» retoma o complemento de «contenta-se com»; o francês
  repete «de» porque o verbo pede «de».

**R-v27-03 | §4 | colocação do pronome.**

- **Antes:** «Se Adão, meus irmãos, perdeu-se comendo do fruto proibido».
- **Depois:** «Se Adão, meus irmãos, se perdeu comendo do fruto proibido».
- **Motivo:** a conjunção «se» atrai o pronome, mesmo com o vocativo no meio.
- **Releia o rascunho inteiro** procurando ênclise depois de palavra que atrai
  o pronome: «não», «que», «se», «quando», «já», «nunca», «só», «como»,
  «onde». Registre no log cada caso encontrado, ou que não encontrou nenhum.

#### Documentação

**R-v27-04 | log B | citações não literais.**

- **O problema:** `verificar-diario v27` (comando novo da ferramenta, descrito
  na seção 7 das instruções) acusa **40** citações que não estão nos textos.
  - **20** diferem só pelo apóstrofo: os textos usam ’, o log usa '.
  - **As outras 20** citam palavras que a edição ou o rascunho não têm.
- **Exemplos:**
  - **§4-12:** o log cita «vous êtes bien de belles reliques» e explica o
    plural por ele. A edição diz «vous êtes bien tant une belle relique». O
    plural português continua certo, mas pela regra do plural na frase em
    «vós» (seção 6.2), não por um plural que o francês não tem.
  - **§9-05:** o log cita «assisteriez-vous» e diz que não há vírgula. A
    edição diz «Avec quelle piété, M.F., et avec quel respect, vous y
    assisteriez ?», com vírgula. A vírgula saiu em «Com que piedade, meus
    irmãos, e com que respeito assistiríeis a ela?». Registre a saída como
    escolha de pontuação: é a vírgula entre o adjunto e o verbo.
  - **§5-06:** «de trois mois en trois mois». A edição diz «c’est-à-dire, tous
    les trois mois».
  - **§9-01:** «En second lieu». A edição diz «II. – En deuxième lieu».
  - **§10-05:** o log cita o português «seguros». O rascunho diz «estamos
    certos de nos extraviar».
  - **§11-02:** a citação corta «que fazemos». O rascunho diz «Ai, que
    desprezo Jesus Cristo não recebe nas procissões que fazemos?».
  - **Cabeçalho, cab-04:** «Processions» e «Procissões» não estão nos textos,
    que trazem «PROCESSIONS» e «PROCISSÕES».
- **O que fazer:**
  - Corrija cada uma das 40 citações, copiando o trecho do arquivo.
  - Onde a citação errada sustentava a justificativa, refaça a justificativa.
  - `verificar-diario v27` tem de dar 0.
- **Exceção à regra de só acrescentar** (cabeçalho do diário), autorizada aqui
  pelo revisor e só para estas citações: as linhas do log B são corrigidas no
  lugar, porque `verificar-diario` lê o log B. Para não perder o histórico, a
  seção «Resposta à revisão 1» traz a lista de cada linha corrigida, com a
  citação antiga e a nova.

**R-v27-05 | log B | categoria «erro da edição».**

- **Reserve a categoria** para os erros de impressão lidos pelo sentido:
  - «II» (§1);
  - «a passée» e «surs» (§10);
  - «Tel» (§10);
  - «jeunes» (§15);
  - «mentent» (§17);
  - «celte» (§18).
- **Passe para «como a edição dá»** o que é da edição e ficou como está:
  - a pergunta fechada com ponto (§1-02);
  - as orações justapostas com vírgula (§4-02);
  - o anacoluto «Regardez donc, votre modèle…» (§4-13);
  - a repetição de §5 (§5-04);
  - a frase longa de §9 (§9-07).

**R-v27-06 | especificação | mudanças da segunda leitura.**

- **O problema:** o log C registra cinco mudanças (C-01 a C-05), mas a
  especificação só tem as de §6 e §15.
- **O que fazer:**
  - Acrescente C-01, C-02 e C-03, com «antes» e «depois» literais. O «antes»
    não pode estar mais no texto.
  - Acrescente também, como mudanças da revisão 1, as de R-v27-01 a R-v27-03.
    Use o campo «motivo» para dizer de onde vieram.

**R-v27-07 | especificação e log D | exame do aviso de §18.**

- **Retire a frase** «o francês traz aspas de fechamento em linha própria, que
  a ferramenta conta como frases». Cada parágrafo é uma linha só, e nenhuma
  aspa conta como frase.
- **A diferença é de três frases (40/37):** «Eh bien ! M.F., voilà», «Hélas !
  M.F., que le bon Dieu» e «mais, hélas ! combien», juntados à frase
  seguinte. O resto do exame está certo.

**R-v27-08 | epígrafe (responde a G-18) e nota 1 | referência.**

- **«(2Rs 6,2)» está certo.** Corrija o log epi-03:
  - O precedente «Js 10.» (v10) não serve. O certo é a regra dos livros dos
    Reis nas «Escolhas gerais» do diário oficial e o caso de v07, nota 13:
    «II REG. XVIII.» → «2Rs 18.», «2Sm 18 nas Bíblias de hoje».
  - «Como em v26» não se confirma: em v26 o ponto está dentro do parêntese
    («(Saint Jean, XVI, 23.)»). O caso com o ponto fora é v09: «(S. Jean, II,
    2).».
- **Equivalência:** pela mesma regra, «2Rs 6,2» é «2Sm 6,2 nas Bíblias de
  hoje», e na nota 1 «1Rs 1-4» é «1Sm 1-4». A equivalência vem da regra já
  aprovada: muda só o nome do livro, não o capítulo nem o versículo. Escreva-a
  no log e na entrada (F), em lugar da limitação.
- **Retire de epi-02** o trecho «e o §15 de v27 não repete», que não diz nada.

**R-v27-09 | log A | plano do sermão.**

- **O problema:** o plano diz «II. (§9–§13)» e «III. (§11)».
- **O certo:**
  - I: §2–§8;
  - II: §9–§10;
  - III: §11–§13 (o «III.» abre o §11);
  - história das Rogações e de São Marcos: §14–§16;
  - exortação e exemplos: §17–§19.

**R-v27-10 | log F | rascunho da entrada do diário oficial.**

- **Reescreva o «Tratamento»** depois de R-v27-01. A frase «a mistura «sois
  ingratos» ficou como a edição dá» não é verdadeira.
- **Acrescente à «Pontuação»:**
  - a vírgula de §9 que saiu (R-v27-04);
  - a regência de §5 (R-v27-02).
- **Confira cada afirmação da entrada** contra os textos depois das
  correções. O revisor copia essa entrada para o diário oficial como estiver.

#### Respostas às perguntas (G)

- **G-01:** decidida em R-v27-01.
- **G-02:** aprovado «o senhor». Pelas «Escolhas gerais», «vós» a uma pessoa
  só fica para Deus, e a fala é de deferência.
- **G-03 a G-17:** aprovadas como estão. Em G-15, «vogues» fica: a nota 10
  define a palavra, e traduzi-la faria a nota definir outra coisa.
- **G-18:** decidida em R-v27-08.

#### Para a resposta

1. Siga a seção 9 das instruções: uma linha para cada item R-v27-01 a
   R-v27-10, com «APLICADO» ou «CONTESTADO».
2. Depois rode, e registre em H:
   - `medir-rascunho v27`;
   - `verificar-espec v27 …`;
   - `verificar-diario v27`;
   - os testes.
3. Faça commit e push. Pare.

### Revisão 2 (v27) — 2026-12-21

**Veredito: APROVADO PARA FECHAMENTO.**

- **Texto:** só mudaram as três correções pedidas (R-v27-01 a R-v27-03),
  conferidas no diff. A releitura das ênclises não achou outro caso.
- **Documentação:** os dez itens foram aplicados, cada um com o antes e o
  depois. As 40 citações foram corrigidas, com o histórico na resposta.
- **R-v27-06:** a mudança C-03 ficou fora da especificação, porque o texto
  anterior não foi guardado. O tradutor registrou a limitação em vez de
  reconstruir o texto, e isso está certo. A entrada do diário oficial diz
  o mesmo.
- **Verificações:**
  - `medir-rascunho`: 0 erros e 5 avisos examinados;
  - `verificar-espec`: 0 problemas;
  - `verificar-diario`: 0 citações fora dos textos;
  - testes: 601, 0 falhas.

**Fechamento (revisor, 2026-12-21):**

- `oficina/rascunhos/v27.txt` passou, sem mudança, para `portugues/v27.txt`.
- Conferência gravada em `revisao-traducao/v27.json` com
  `traducao.py registrar`: 8 mudanças, 38 dúvidas, 5 avisos e 10 notas.
- Entrada «## v27» no `DIARIO-DA-TRADUCAO.md`, feita a partir da seção F do
  diário de trabalho, adaptada ao formato do diário oficial.
- Registro editorial: tarefa 2-10 e v27 na lista dos traduzidos.
- `oficina/especificacoes/v27.json` e a seção «## v27» do diário de
  trabalho ficam como histórico.
