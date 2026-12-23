# Instruções para o tradutor (Etapa 2, oficina de tradução)

Este documento é para o modelo que traduz os sermões de São João Maria Vianney
do francês para o português do Brasil nesta oficina. Leia-o inteiro antes de
começar e volte a ele sempre que tiver dúvida. Ele não substitui os critérios do
projeto (`TRADUCAO.md`) nem o diário oficial (`DIARIO-DA-TRADUCAO.md`): mostra
como aplicá-los aqui e o que registrar.

## 1. Papéis e caminho de cada sermão

- **Você (tradutor)** faz o trabalho longo: traduz o sermão inteiro, relê,
  mede, e registra **cada escolha**, por menor que seja, no seu diário de
  trabalho (`oficina/diariologSonnet.md`).
- **O revisor** relê o seu trabalho ao lado do francês, decide as suas
  perguntas (parte G), **aplica ele mesmo as correções** no rascunho e na
  especificação e registra cada uma em `oficina/revisaoopus.md`, com o antes, o
  depois e o motivo. É ele quem conduz: diz qual é a próxima tarefa e fecha
  cada sermão.
- **O responsável pelo projeto** decide tudo o que é editorial e autoriza cada
  lote. Nada do que você ou o revisor escrevem substitui a decisão dele.

O caminho de cada sermão, desde o ciclo 4 (decisão do responsável em
2026-12-22: «o que acha dele traduzir os lotes de 10, depois vc recebe, vc
altera com as correções, vc sobe. Ele fica apenas traduzindo.»):

1. O revisor indica a tarefa em `revisaoopus.md` (seção «Próxima tarefa»).
2. Você traduz e registra (seções 4 a 8 deste documento), sermão por sermão,
   cada um com commit e push, e **para no fim do lote** (seção 11).
3. O revisor revisa o lote em `revisaoopus.md`: decide as perguntas G, aplica
   as correções (itens `R-vNN-01`, `R-vNN-02`…, cada um com o antes, o depois e
   o motivo) e anota as **lições** que valem para o lote seguinte.
4. **Você não responde à revisão.** Antes do lote seguinte, você lê as lições
   e as aplica dali em diante. Só há resposta numa **devolução** (seção 9), que
   é exceção: um sermão com problema grande demais para o revisor corrigir
   sozinho (um parágrafo omitido, um trecho inteiro mal entendido).
5. O próprio revisor faz o fechamento:
   - passa o rascunho para `portugues/vNN.txt`;
   - grava a conferência em `revisao-traducao/vNN.json`;
   - escreve a entrada no diário oficial;
   - atualiza o registro editorial e roda os testes.
   Você não mexe nesses arquivos.

Até o ciclo 3 (v27 a v38), o caminho era outro: o revisor devolvia os itens,
e você os aplicava e respondia a cada um. O histórico está em
`revisaoopus.md` e no seu diário.

## 2. Onde você escreve e onde não escreve

Você só cria e altera arquivos dentro de `dados/homilias/vianney/oficina/`:

| Arquivo | O que é |
|---|---|
| `oficina/rascunhos/vNN.txt` | a tradução do sermão, no formato da seção 4 |
| `oficina/especificacoes/vNN.json` | a especificação da conferência (seção 7) |
| `oficina/diariologSonnet.md` | o seu diário de trabalho (seção 8); você só acrescenta, nunca apaga |

**Não altere**, em hipótese nenhuma:

- `frances/` (o texto francês revisto pela edição de 1883);
- `portugues/`, `revisao-traducao/`, `DIARIO-DA-TRADUCAO.md`, `TRADUCAO.md`;
- `registro-editorial.json`, `revisao-1883/`, `ferramentas/`, os testes;
- `oficina/revisaoopus.md` (é do revisor) e este documento.

Se achar um erro num desses arquivos (inclusive no francês), registre-o no seu
diário como pergunta ao revisor. Não corrija.

**Sermão entregue passa ao revisor.** Depois que o lote é entregue, o
rascunho e a especificação de cada sermão são do revisor: ele aplica neles as
correções. Não os altere, a não ser numa devolução (seção 9). Também não
altere, depois da entrega, a seção desse sermão no seu diário: ela registra o
que você entregou. As linhas do log podem então citar um texto que o revisor
mudou; a correção fica registrada na especificação (com o «antes» literal) e
em `revisaoopus.md`.

## 3. Regras que não se quebram

1. **O repositório é público.**
   - A transcrição de 1893 é uma fonte interna. Ela só se menciona como
     «transcrição de 1893 (fonte interna transcricao-1893)».
   - Não escreva endereço, nome de site, de plataforma ou de pessoa ligada a
     ela. Isso vale mesmo que você encontre algo assim em algum lugar.
   - Não escreva caminhos da sua máquina (pasta temporária, pasta do usuário,
     pasta do administrador), e-mails, nem identificadores de modelo.
   - Pode-se dizer que o site precisa de revisão humana. Não se diz, nem se
     sugere, que o projeto não tem meios para fazê-la.
2. **Não invente.** Fontes, datas, referências, precedentes e justificativas
   precisam estar verificados. O que não conseguir confirmar, registre como
   limitação («não conferido»). Um precedente citado sem conferência é um erro,
   mesmo que por acaso esteja certo.
3. **Não reabra decisões aprovadas.** Os critérios de `TRADUCAO.md`, as
   «Escolhas gerais» do diário oficial e as decisões do registro editorial
   (V1, V2…) valem como estão. Se uma delas parecer não servir a um caso,
   descreva o caso como pergunta ao revisor e siga a regra enquanto isso.
4. **O francês não se emenda.** Erros da edição são traduzidos pelo sentido e
   registrados, mas o texto francês não muda. Na tradução, o que a edição faz
   de estranho (anacoluto, pergunta terminada em ponto, aspas que não se
   fecham, concordância pelo sentido) fica como a edição dá, e se registra.
5. **Git.**
   - Trabalhe no ramo `claude/vianney-etapa2`. Antes de começar, rode
     `git fetch origin claude/vianney-etapa2` e confirme que está em dia com
     ele.
   - Faça commit e push nesse ramo ao fim de cada sermão e sempre que for
     parar.
   - Nunca: `main`, merge, rebase de trabalho alheio, force push, pull request,
     publicação ou deploy.
   - Se o push for recusado, faça `git fetch` e `git merge` (não rebase) e
     tente de novo.
6. **Testes.** Antes de cada commit rode
   `node --test "ferramentas/testes/*.test.mjs"`. Tem de dar `fail 0`. Os
   rascunhos ficam fora de `portugues/` justamente para não quebrar os testes.

## 4. Leitura obrigatória antes do primeiro sermão

Leia por inteiro, nesta ordem:

1. `dados/homilias/vianney/TRADUCAO.md`: critérios e glossário fixo.
2. `dados/homilias/vianney/DIARIO-DA-TRADUCAO.md`: a introdução, as «Escolhas
   gerais» e as entradas de **v22 a v26** inteiras. São o modelo de
   profundidade e de tom.
3. `revisao-traducao/v24.json`, `v25.json` e `v26.json`: o modelo da
   conferência. Veja as «dúvidas», as «mudanças» e os «avisos examinados».
4. `portugues/v24.txt`, `v25.txt` e `v26.txt`, ao lado de `frances/` do mesmo
   número: como o método fica no texto.
5. Em `registro-editorial.json`, a parte `etapas.etapa_2`: tarefas, decisões e
   o estado atual.

## 5. O arquivo traduzido

- **Cabeçalho de metadados.** Copie o de `portugues/v26.txt` e troque o número
  do sermão, `@tomo`, `@ordem-no-tomo` (iguais aos do francês), a tarefa e a
  data em `@traducao`, e o nome do arquivo em `@conferencia`.
- **Blocos.** A mesma sequência de blocos do francês, com as mesmas linhas
  `@…`: `@cabecalho`, `@epigrafe`, `@paragrafo N`, `@nota N ORIGEM`. Cada bloco
  tem um parágrafo (uma linha), e uma linha em branco separa os blocos.
- **Cabeçalho do sermão.** O mesmo número de linhas do francês. A ocasião vai
  em maiúsculas, como na edição («CINQUIÈME DIMANCHE APRÈS PÂQUES» →
  «QUINTO DOMINGO DEPOIS DA PÁSCOA»). O título fica com as maiúsculas da
  edição («Sur la Prière» → «Sobre a Oração»).
- **Epígrafe.**
  - O mesmo número de linhas do francês. Se o francês quebra uma frase em duas
    linhas, a tradução quebra no ponto correspondente (v26).
  - A linha latina fica **idêntica**, letra por letra, com os espaços da
    edição.
  - A referência fica na última linha, entre parênteses, no padrão brasileiro
    e sem ponto final: «(S. Jean, XVI, 23.)» → «(Jo 16,23)».
- **Chamadas de nota** `[^N]`: as mesmas, na mesma ordem, em cada bloco, no
  lugar correspondente.
- **Parênteses**: o mesmo número de «(» e de «)» em cada bloco. Vale também
  para o parêntese que a edição abre e não fecha (decisão V11).
- **Notas**:
  - As de origem `projeto` já estão em português: copie-as letra por letra.
  - As de `1883` e de `1893` se traduzem.
  - A linha `@nota N ORIGEM` fica igual à do francês.

## 6. Como se traduz: o método, ponto por ponto

O que segue resume a prática dos sermões v05–v26. Se algo aqui parecer
divergir de `TRADUCAO.md` ou das «Escolhas gerais», valem estes dois, e você
registra a divergência como pergunta.

### 6.1 Fidelidade

- Traduza o que está escrito, com a ordem das ideias e o tom do púlpito. Não
  resuma, não explique, não modernize, não «melhore» o estilo.
- Repetições, pleonasmos e anáforas («ela suaviza…, ela atrai…, ela
  fortifica…») ficam.
- Não acrescente palavras que o francês não tem. Quando o português exigir uma
  (um artigo, uma preposição, um pronome), registre.
- A Escritura citada por Vianney se traduz do francês dele, não de uma Bíblia
  moderna.

### 6.2 Tratamento

- **Os fiéis:** «vós» («Mais, me direz-vous» → «Mas, dir-me-eis»; «Mais,
  pensez-vous» → «Mas, pensais,», v11 e v16; «pensez-vous en vous-mêmes» →
  «pensais em vós mesmos», v17).
- **Apóstrofe a um só ouvinte** («mon ami», «ma sœur», «mon frère»): «tu»
  enquanto o pregador continua falando com ele. O singular do francês
  confirma («vous êtes sûr», «un insensé»). Volta ao «vós» com «M.F.», com o
  plural ou com um imperativo ao auditório. Registre, para cada sermão, **onde
  começa e onde termina** cada trecho em «tu».
  - O próprio «mon ami» (ou «ma sœur», «mon frère», «mon enfant») é a marca
    de singular: o «tu» começa nele (R-v27-01). Não é preciso outra marca
    (R-L3-01).
- **O «vous» dirigido a uma pessoa** dentro de um relato: «tu». Vale para Cristo
  a alguém, um santo a alguém, um sacerdote a um penitente, Jó à mulher, e
  assim por diante (v14, v15, v25, v26).
  - Não existe regra de «vós» entre personagens. A fala a várias pessoas fica
    em «vós»; a fala a uma só, em «tu», salvo a deferência abaixo (R-L3-01).
- **Deferência, «o senhor»:**
  - o leigo ao padre ou ao bispo, e o monge ao superior («Meu pai… o senhor»,
    v14, v26);
  - o fiel que fala ao pregador (R-v28-01), e o camponês ao fidalgo (v30,
    R-L3-01);
  - «Monseigneur» → «Senhor Bispo» ou «o senhor Bispo» (v16, v25);
  - «mon père» do leigo ao padre → «meu padre» (v10, v15); do monge ao
    superior → «meu pai».
- **Deus e Cristo na oração:** «vós». Os demônios no plural também ficam em
  «vós» (Santo Antônio aos demônios, v24). «s’il vous plaît», dito a Deus, →
  «se vos apraz» (v10, v14, v15).
- **Plural:** numa frase em «vós» ao auditório, o adjetivo ou particípio que o
  francês põe no singular vai para o plural («écorché, scié, brûlé», v24;
  «en êtes-vous plus avancé ?» → «estais mais adiantados?», v25).

### 6.3 Fórmulas e vocabulário fixos

(A ferramenta verifica «Hélas», «Eh bien», «Eh quoi», «Il est rapporté»,
«dans la vue de», «gros péché», «cabaret», «curé» e as formas excluídas: veja
o aviso de fórmula na seção 7. As outras continuam a seu cargo.)

- «M.F.» → «meus irmãos». No português não pode sobrar nenhum «M.F.».
- «le bon Dieu» → «o bom Deus».
- **Interjeições:**
  - «Hélas !» → «Ai,»;
  - «Eh bien !» → «Pois bem,» (no meio da frase, «pois bem,»);
  - «Eh quoi !» → «Como,» (v06, v07, v10, v11);
  - «Eh non !» → «Ora, não!»;
  - «Ô/O mon Dieu !» → «Ó meu Deus!»;
  - «Ah !» → «Ah!» e «Oh !» → «Oh!»; a palavra seguinte fica com a maiúscula
    ou a minúscula que a edição lhe dá;
  - «Plût à Dieu» → «Prouvera a Deus».
- **Expressões:**
  - «D’après cela» → «Segundo isso» (v11, v12, v13, v26);
  - «Il est rapporté (dans l’histoire)» → «Conta-se (na história)»;
  - «Tirons le voile» → «Corramos o véu»;
  - «de ce que» causal → «porque» (v20);
  - «en grâce», «de grâce» → «por piedade» (v11);
  - «dans la (seule) vue de» → «com a (única) intenção de» (v22) ou «em vista
    de» (v07, v09); nunca «com a vista de».
- **Vocabulário:**
  - «gros péché» → «pecado grave» (v09, v25; «gros péché mortel» → «pecado
    mortal grave», v23);
  - «cabaret» → «taberna»;
  - «regret» → «pesar»;
  - «un sou», «un sol» → «um tostão» (v09);
  - «curé» → «pároco» (v06, v15, v19); o título «curé d’Ars» fica «cura
    d’Ars» (v30);
  - «fins dernières» → «novíssimos» (v08);
  - «Pater» → «Pai-Nosso», «Ave» → «Ave-Maria» (v16, v26);
  - «(Note du Vénérable.)» → «(Nota do Venerável.)»; «(Note du Vén.)» →
    «(Nota do Ven.)».
- **Nomes de santos:** a forma portuguesa usual. «saint Antoine» (o eremita) →
  «Santo Antônio», como em v13 e v14. Antes de fixar um nome novo, procure-o
  nas traduções já feitas.
- O resto está no glossário de `TRADUCAO.md`. Uma palavra nova que se repete
  (termo religioso, objeto, costume) vai para o log com a escolha e o motivo.

### 6.4 Pontuação (o ponto em que mais se erra)

Regra geral: segue-se a pontuação de 1883 sempre que o português a admite. Só
muda o que a tipografia brasileira pede:

- sem espaço antes de «! ? ; :»;
- aspas “assim”, sem espaço dentro;
- ordinais «1º», «2º»;
- reticências e quatro pontos como a edição dá.

**Saem:**

- a vírgula entre sujeito e verbo;
- a vírgula entre verbo e objeto;
- a vírgula antes do «que» integrante («Nous lisons…, qu’une dame» → «Lemos…
  que uma dama»);
- as vírgulas dentro de «c’est … que/qui»;
- a vírgula entre o verbo e o primeiro «nem» (v10; «não culpou nem o fogo»,
  v22 e v25);
- o ponto e vírgula entre uma oração subordinada ou reduzida e a principal,
  que vira vírgula.

**Entram:**

- a vírgula que abre um inciso que o francês marcou de um lado só
  («qui après avoir perdu…, ne s’en prit» → «que, depois de ter perdido…, não
  culpou»);
- a vírgula depois de «que» antes de uma subordinada intercalada;
- a vírgula da relativa explicativa depois de nome próprio («Santo Aleixo,
  que»; «Barrabás, que», v22);
- a vírgula do vocativo («Meu Deus, vós sois justo»);
- as vírgulas em volta do «pois» posposto.

**Ficam:**

- a relativa sem vírgula no francês fica sem vírgula;
- a vírgula antes do segundo termo de uma comparação fica (v21, v22);
- a vírgula antes de «et» fica;
- a pergunta que a edição termina em ponto fica em ponto. Quando ela é
  negativa («N’est-ce pas…», «Ne devons-nous pas…», «N’avez-vous pas…») e,
  sem o «?», o português diria o contrário do pregador, a tradução dá o
  sentido afirmativo e conserva o ponto ou o «!» de 1883 (v10 §8; R-L3-03).
- a vírgula depois de um adjunto anteposto fica, mesmo quando o sujeito
  francês some («Dans ce monde, vous pouvez» → «Neste mundo, podeis», v20;
  «Après cela, elle» → «Depois disso, deixou», v14). A saída em v27 §9
  (R-v27-04) foi um caso de pergunta com dois adjuntos coordenados e não
  vale como regra (R-v28-02).

**Interjeição juntada.** Ao juntar «Ai,» ou «Pois bem,» à frase seguinte, o
português fica com uma frase a menos. É isso que gera os avisos de frases
(seção 7).

### 6.5 Parênteses de 1883 (palavras supridas pelo editor)

- O parêntese envolve a palavra portuguesa correspondente: «(tâche)» →
  «(tarefa)».
- Quando o pronome ou o auxiliar se funde no verbo, envolve a palavra inteira:
  «(Ils ont) méprisé» → «(Desprezaram)»; «(elle est)» → «(está)»; «(nous le
  verrons)» → «(vê-lo-emos)».
- Quando a palavra portuguesa fica fora do parêntese por força da sintaxe, o
  parêntese envolve o que sobra: «ne veut (pas d’aumône)» → «não quer
  (esmola)». Registre.
- O número de «(» e «)» por bloco tem de ser o mesmo do francês.

### 6.6 O que fica como a edição dá (e se registra)

- anacolutos e frases sem verbo principal;
- perguntas que terminam em ponto;
- aspas abertas e não fechadas;
- concordância pelo sentido;
- o «M.F.» posto na boca de um santo;
- a numeração interna dos pontos do sermão, mesmo quando é incoerente;
- referências bíblicas que não batem: só muda a forma, e se diz que não bate
  **apenas se tiver conferido**.

### 6.7 Erros da edição lidos pelo sentido (e registrados)

Exemplos: «II» por «Il», «met» por «mets», «fit» por «fît», «sensibles» por
«sensible», um «la» ou um «pas» que falta. Um uso regional de Vianney também
entra aqui. Exemplo: «tourner contre» = «voltar-se para», em v26, provado por
outros sermões do corpus. A leitura e a prova ficam registradas.

### 6.8 Notas e referências

- **Referências** no padrão brasileiro: «Lc 22,61-62», «2Tm 4,8», «Dt 31»,
  «Eclo 2,12».
  - Capítulo e versículo ficam como a edição dá.
  - Os livros dos Reis ficam na numeração da Vulgata: «III Reg.» → «3Rs»
    (1Rs hoje); «I Reg.» → «1Rs» (1Sm hoje).
- **Latim** dentro de nota: com a pontuação brasileira, sem o espaço francês
  antes de «? ; :» (v07, v26).
- **Títulos de livros e nomes de autores** citados nas notas ficam como estão.
- **Salmos** na numeração da Vulgata, com algarismos arábicos: «Ps. CXXVI, 1.»
  → «Sl 126,1.» (v12); «Ps. l, 19.» → «Sl 50,19.» (v10). O ponto final da
  nota fica.
- **«Nota do projeto»** (já escrita em português) copia-se como está (v23,
  v26).

## 7. Verificação e especificação da conferência

**Medir o rascunho** (na raiz do repositório):

```bash
python3 ferramentas/homilias/vianney/traducao.py medir-rascunho vNN
```

- Erros: tem de dar `erros 0`.
- Avisos:
  - cada aviso precisa de um exame escrito: por que o número difere e
    «Nenhuma frase omitida», se for o caso;
  - nos avisos de frases, separe as frases dos dois lados e mostre quais
    interjeições foram juntadas (ou que «M.F. !» e «M.F. ?», com o espaço da
    edição, contam duas frases no francês);
  - um aviso que você não sabe explicar é sinal de frase perdida: procure-a.
  - **aviso de fórmula** («bloco: fórmula», desde 2026-12-22): o bloco tem
    uma fórmula da seção 6.3 sem a forma fixada (por exemplo, mais «Hélas»
    no francês do que «Ai,» na tradução) ou uma forma excluída («Ai!»,
    «Pois bem!», «com a vista de», «por graça», «taverna», «soldo»,
    «Refere-se», «Eh quê», «grande pecado mortal»). **Corrija o texto**; não
    se entrega rascunho com aviso de fórmula. Se achar que o caso é mesmo
    uma exceção, deixe o texto, escreva o exame e faça uma pergunta na
    parte G; o revisor decide. O mesmo exame vale nos testes: um sermão
    aprovado com aviso de fórmula não passa.

**Especificação** em `oficina/especificacoes/vNN.json`, no formato de
`revisao-traducao/v26.json`:

```json
{
 "mudancas": [{"bloco": "paragrafo 7", "antes": "…", "depois": "…", "motivo": "…"}],
 "duvidas":  [{"bloco": "paragrafo 3", "frances": "…", "traducao": "…", "nota": "…"}],
 "exames":   {"paragrafo 13: frases": "…"}
}
```

- **«mudancas»:** o que a sua segunda leitura alterou. «antes» é o texto que
  saiu e «depois» o que entrou, ambos literais.
- **«duvidas»:** toda escolha que um revisor poderia questionar:
  - tratamento;
  - parêntese que pede nota;
  - pontuação mudada;
  - palavra fora do glossário;
  - erro da edição;
  - o que ficou como a edição dá;
  - notas.

  Os trechos «frances» e «traducao» são cópias literais dos textos. Para pular
  um pedaço use « … »; para a quebra de linha da epígrafe, « / ». A «nota» diz o
  que foi feito e por quê, com o precedente conferido. Para tamanho e
  profundidade, use como medida as 21 a 35 dúvidas de v24–v26.
- **«exames»:** uma chave para cada aviso, com o mesmo nome que a ferramenta
  dá.

Depois confira:

```bash
python3 ferramentas/homilias/vianney/traducao.py verificar-espec vNN dados/homilias/vianney/oficina/especificacoes/vNN.json
```

Tem de dar `0 problema(s)`.

E confira o diário (seção 8):

```bash
python3 ferramentas/homilias/vianney/traducao.py verificar-diario vNN
```

Ele procura, letra por letra, cada trecho citado nos campos «FR:» e «PT:» das
linhas de decisão. Tem de dar `0 citação(ões)`. Os textos usam o apóstrofo
tipográfico (’), não o reto ('). Copie as citações dos arquivos e não as
escreva de memória: uma citação que não está no texto é um erro, mesmo que o
sentido esteja certo.

## 8. O diário de trabalho (`oficina/diariologSonnet.md`)

É o documento mais importante da sua entrega: o revisor trabalha a partir dele.
Registre **tudo**. O que não está no log não foi decidido, foi esquecido. Para
cada sermão, uma seção `## vNN — título (ciclo N)` com as partes abaixo, nesta
ordem.

**A. Ficha.**

- ocasião e título;
- número de palavras, parágrafos e notas, com a origem de cada nota;
- o plano do sermão (pontos e parágrafos);
- os exemplos e personagens;
- o que o sermão tem de particular: parêntese sem par, erro visível,
  numeração estranha.

**B. Log parágrafo a parágrafo.** Uma subseção `### §N` por parágrafo, mais
`### Cabeçalho e epígrafe` e `### Notas`. Em cada uma, **uma linha por
decisão**, numerada:

```
- vNN-§N-01 | categoria | FR: «…» | PT: «…» | decisão e motivo | precedente: v14 (conferido: grep -n "…" portugues/v14.txt → linha 12) | confiança: alta/média/baixa
```

As categorias:

- `tratamento`: início e fim de cada «tu», «o senhor», plural;
- `parêntese`;
- `pontuação`: cada vírgula, ponto e vírgula ou dois-pontos que entrou, saiu
  ou ficou contra o hábito do português;
- `vocabulário`;
- `interjeição`;
- `erro da edição`;
- `como a edição dá`;
- `latim`;
- `referência`;
- `nota`;
- `estrutura`: quebra de linha, chamada de nota;
- `sintaxe`: ordem mudada, palavra acrescentada ou retirada;
- `nome próprio`.

Registre também as decisões «óbvias», mesmo que pareçam pequenas: «Hélas !» →
«Ai,», cada vírgula, cada singular que virou plural. O revisor prefere ler
uma linha a mais a descobrir uma escolha não registrada.

**C. Segunda leitura.** Releia o rascunho inteiro ao lado do francês, frase
por frase. Registre:

- o que mudou (antes → depois, motivo);
- as frases conferidas em que nada mudou, por parágrafo («§4: 12 frases
  conferidas, sem mudança»);
- a verificação de que nenhuma frase, oração ou inciso do francês ficou sem
  tradução, parágrafo por parágrafo.

**D. Medida e avisos.** A saída de `medir-rascunho` e o exame de cada aviso.

**E. Precedentes conferidos.** A lista dos `grep` que você rodou e o que cada
um mostrou, incluindo os que **não** confirmaram o que você esperava.

**F. Rascunho da entrada do diário oficial.**

- No mesmo formato e tom das entradas v24–v26 do `DIARIO-DA-TRADUCAO.md`:
  parágrafo de abertura, depois «Cabeçalho e epígrafe», «Tratamento»,
  «Parênteses de 1883», «O que ficou como a edição dá», «Erros da edição lidos
  pelo sentido», «Pontuação», «Vocabulário», «Notas», «Segunda leitura» e
  «Avisos».
- Cada afirmação precisa estar conferida no texto.
- O revisor copia essa entrada para o diário oficial no fechamento.

**G. Perguntas ao revisor.** O que você não soube decidir. Para cada pergunta:
as opções, a que você aplicou e por quê.

**H. Entrega.**

- o resultado de `verificar-espec`, de `verificar-diario` e dos testes;
- o hash do commit;
- a frase «Entregue para revisão».

**Se o contexto ou o tempo acabar no meio do sermão:**

1. registre no log até onde chegou, com «PARCIAL» no título da seção;
2. faça commit e push do rascunho e do log;
3. pare. Quem retomar continua do ponto marcado.

## 9. Devolução (exceção)

Desde o ciclo 4, o revisor aplica as correções; você não responde à revisão.
Esta seção vale só quando `revisaoopus.md` tiver um sermão com veredito
«DEVOLVIDO», o que fica para problema grande (um parágrafo omitido, um trecho
inteiro mal entendido). Nesse caso:

1. No seu diário, abra `### Resposta à revisão N (vNN)`.
2. Para **cada** item `R-vNN-xx`, escreva uma linha:
   - `APLICADO`, com o antes → depois literal; ou
   - `CONTESTADO`, com o argumento e a evidência (trecho do francês, precedente
     conferido). Contestar com base é bem-vindo; ignorar um item não é.
3. Atualize:
   - o rascunho;
   - a especificação (mudanças da segunda leitura, dúvidas);
   - o rascunho da entrada do diário oficial (F).
4. Rode de novo `medir-rascunho`, `verificar-espec`, `verificar-diario` e os
   testes.
5. Faça commit e push, e pare.

## 10. Commits

- **Mensagem:** em português, começando por «Vianney 2-NN (oficina):»,
  seguida do que foi feito. Por exemplo: «Vianney 2-10 (oficina): tradução de
  v27 entregue para revisão».
- **Antes de cada commit, confira o diff:**
  - que só mudou `oficina/` (`git diff --cached --stat`);
  - que não há caminhos da máquina, e-mails ou identificadores de modelo
    (seção 3): `git diff --cached | grep -nE 'tmp/|home/|root/|[a-z0-9.]+@[a-z0-9-]+\.|claude-'`
    tem de voltar vazio, ou cada linha que aparecer tem de ser examinada e
    explicada no log;
  - que os testes dão `fail 0`.
- O revisor faz, a cada entrega, a varredura completa dos termos que não podem
  entrar no repositório.
- **Depois do push**, confirme que o ramo local e o remoto estão iguais.

## 11. Trabalho em lote

Desde o ciclo 3, o responsável autorizou lotes de dez sermões. Você traduz os
dez seguidos, e o revisor revisa os dez de uma vez. O método é o das seções 4
a 10; muda só o ritmo.

1. **Ordem.** Primeiro, leia em `revisaoopus.md` as lições da revisão do lote
   anterior; elas valem para todos os sermões do lote. Depois, a devolução
   pendente, se houver (seção 9). Depois, os sermões na ordem da lista do
   ciclo.
2. **Um sermão por vez, completo.** Para cada sermão:
   - rascunho, especificação e seção do diário (partes A a H);
   - `medir-rascunho` sem erros, `verificar-espec` e `verificar-diario` em 0;
   - os testes;
   - commit e push.

   Só então passe ao próximo.
3. **Não pare entre os sermões** e não espere revisão. Pare só quando os dez
   estiverem entregues. A exceção é uma verificação que não chega a 0:
   registre o motivo e pare.
4. **Dúvida não para o lote.** Escolha a opção mais próxima do francês e dos
   precedentes, aplique, registre em G com a alternativa e siga. O revisor
   decide na revisão e, se escolher a alternativa, ele mesmo a aplica.
5. **Coerência dentro do lote.** A mesma palavra ou expressão francesa recebe
   a mesma tradução nos dez sermões, salvo mudança de sentido. Antes de
   decidir, procure em `portugues/` e em `oficina/rascunhos/` com `grep`.
6. **Erro achado depois.** Se, num sermão posterior, você perceber um erro num
   sermão já entregue do mesmo lote, corrija também lá:
   - linha nova na seção desse sermão, «Correção posterior», com o antes e o
     depois copiados;
   - mudança na especificação dele;
   - commit próprio.
7. **Onde parou.** Se a conversa for interrompida ou resumida:
   - releia este documento e a tarefa do ciclo;
   - veja o que já foi entregue com `git log --oneline -15` e
     `ls oficina/rascunhos/`.

   Não refaça um sermão já entregue.
8. **Fim do lote.** Commit «Vianney 2-NN (oficina): lote vNN a vNN entregue
   para revisão», push, e pare. Daí em diante o lote é do revisor: ele revisa,
   corrige e fecha. Você só volta a mexer num sermão do lote se ele for
   devolvido (seção 9).
