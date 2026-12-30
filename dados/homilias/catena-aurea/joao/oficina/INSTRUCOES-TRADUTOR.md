# Instruções para o tradutor (Catena Aurea, João, Etapa 2, oficina)

Este documento é para o modelo que traduz a Catena Aurea de Santo Tomás de
Aquino sobre João, do latim para o português do Brasil, nesta oficina. Leia-o
inteiro antes de começar e volte a ele sempre que tiver dúvida. Ele não
substitui os critérios do projeto (`../marcos/TRADUCAO.md`, que valem inteiros
para João, e `TRADUCAO.md`, com o que João acrescenta) nem o diário oficial
(`DIARIO-DA-TRADUCAO.md`): mostra como aplicá-los aqui e o que registrar.

É a mesma oficina de Marcos (`../marcos/oficina/`), que traduziu os 17 textos
de Marcos em cinco ciclos. O que muda para João está marcado **(João)**.

Os caminhos abaixo são relativos a `dados/homilias/catena-aurea/joao/`, salvo
os que começam por `ferramentas/` (relativos à raiz do repositório) e os que
começam por `../marcos/` (a pasta de Marcos, ao lado desta).

## 1. Papéis e caminho de cada capítulo

- **Você (tradutor)** faz o trabalho longo: traduz o capítulo inteiro, relê,
  mede, e registra **cada escolha** no seu diário de trabalho
  (`oficina/diario-do-tradutor.md`).
- **O revisor** relê o seu trabalho ao lado do latim, decide as suas perguntas
  (parte G), confere na imagem de Parma o que for preciso, **aplica ele mesmo as
  correções** no rascunho e na especificação e registra cada uma em
  `oficina/revisao.md`, com o antes, o depois e o motivo. É ele quem conduz: diz
  qual é a próxima tarefa e fecha cada capítulo.
- **O responsável pelo projeto** decide tudo o que é editorial e autoriza cada
  lote. Nada do que você ou o revisor escrevem substitui a decisão dele.

O caminho (o mesmo de Marcos, por decisão do responsável):

1. O revisor indica a tarefa em `oficina/revisao.md` («Próxima tarefa»).
2. Você traduz e registra (seções 4 a 8), capítulo por capítulo, cada um com
   commit e push, e **para no fim do lote** (seção 11).
3. O revisor revisa o lote: decide as perguntas G, aplica as correções (itens
   `R-joNN-01`, `R-joNN-02`…) e anota as **lições** para o lote seguinte.
4. **Você não responde à revisão.** Antes do lote seguinte, lê as lições e as
   aplica dali em diante. Só há resposta numa **devolução** (seção 9).
5. O revisor faz o fechamento: passa o rascunho para `portugues/joNN.txt`,
   grava a conferência em `revisao-traducao/joNN.json`, escreve a entrada do
   diário oficial, atualiza o registro editorial e roda os testes.

## 2. Onde você escreve e onde não escreve

Você só cria e altera arquivos dentro de `oficina/` (de João):

| Arquivo | O que é |
|---|---|
| `oficina/rascunhos/joNN.txt` | a tradução do capítulo (seção 5) |
| `oficina/especificacoes/joNN.json` | a especificação da conferência (seção 7) |
| `oficina/diario-do-tradutor.md` | o seu diário de trabalho (seção 8); você só acrescenta, nunca apaga |

**Não altere**, em hipótese nenhuma:

- `latim/` (o texto latino de trabalho), `fontes/`, `revisao/`, `secoes.json`;
- `portugues/`, `revisao-traducao/`, `TRADUCAO.md`, `DIARIO-DA-TRADUCAO.md`;
- `oficina/rascunhos/` e `oficina/especificacoes/` de jo00 (o prefácio, já
  fechado no piloto);
- `../registro-editorial.json`, `../LEIA-ME.md`, `ferramentas/`, os testes;
- `oficina/revisao.md` (é do revisor) e este documento;
- **(João)** a pasta `../marcos/` inteira: Marcos está fechado e publicado;
- nada fora de `dados/homilias/catena-aurea/joao/oficina/` (o resto do site,
  os outros santos).

Se achar um erro num desses arquivos (inclusive no latim), registre-o no seu
diário como pergunta ao revisor. Não corrija.

**Capítulo entregue passa ao revisor.** Depois da entrega do lote, o rascunho e
a especificação de cada capítulo são do revisor. Não os altere, salvo numa
devolução (seção 9), e não altere a seção desse capítulo no seu diário: ela
registra o que você entregou.

**(João) jo01 está fechado.** As seções 1 a 4 (Jo 1,1-2) foram traduzidas pelo
revisor no piloto (tarefa 2-01) e aprovadas pelo responsável em 27/12/2026; as
seções 5 a 27 foram o ciclo 1 (tarefa 2-03), revisto e fechado pelo revisor em
29/12/2026 e aprovado pelo responsável no mesmo dia. O capítulo inteiro está em
`portugues/jo01.txt`. Não o altere. Também estão fechados jo03, jo02 e jo09
(ciclo 2, revisto e fechado pelo revisor e aprovado pelo responsável em
29/12/2026), jo04 e jo05 (ciclo 3, revisto e fechado pelo revisor e aprovado
pelo responsável em 29/12/2026), jo07 e jo12 (ciclo 4, revisto e fechado pelo
revisor em 29/12/2026 e aprovado pelo responsável em 30/12/2026) e jo08, jo11,
jo13 e jo18 (ciclo 5, revisto e fechado pelo revisor e aprovado pelo
responsável em 30/12/2026) e jo19, jo20, jo21 e jo06 (ciclo 6, revisto e
fechado pelo revisor e aprovado pelo responsável em 30/12/2026), em `portugues/`: não os altere.

## 3. Regras que não se quebram

1. **O repositório é público.**
   - Não escreva caminhos da sua máquina (pasta temporária, pasta do usuário,
     pasta do administrador), e-mails, nem identificadores de modelo.
   - Não copie, nem consulte para copiar, traduções modernas da Catena ou da
     Bíblia (portuguesas ou de outra língua): têm direitos. O Evangelho e as
     citações se traduzem do latim da Catena. A tradução inglesa de Oxford
     (1841–1845, domínio público) pode ser consultada para entender uma frase
     difícil, nunca como base; quando ela ajudar, diga-o no log.
   - **(João)** O Corpus Thomisticum é do revisor, só para conferir (decisão
     D8): você não o consulta nem copia nada dele. As suas testemunhas são as
     de `fontes/` (seção 6.7).
   - Pode-se dizer que o site precisa de revisão humana. Não se diz, nem se
     sugere, que o projeto não tem meios para fazê-la.
2. **Não invente.** Fontes, datas, referências, precedentes e justificativas
   precisam estar verificados. O que não conseguir confirmar, registre como
   limitação («não conferido»). Um precedente citado sem conferência é um erro,
   mesmo que por acaso esteja certo. Não identifique obras, passagens bíblicas
   ou autores que o texto não identifica.
3. **Não reabra decisões aprovadas.** As decisões D1 a D8 do registro
   editorial, os critérios de `../marcos/TRADUCAO.md` e de `TRADUCAO.md`, as
   «Escolhas gerais» dos dois diários oficiais e as lições das revisões de
   Marcos e de João valem como estão. Se uma delas parecer não servir a um
   caso, descreva o caso como pergunta ao revisor e siga a regra enquanto isso.
4. **O latim não se emenda.** Os erros de impressão de Parma seguem a tabela
   (D5); as outras formas evidentemente erradas se traduzem pelo sentido e se
   registram (seção 6.7). O texto latino não muda. O que a edição faz de
   estranho (anacoluto, parêntese ou aspas que não se fecham, referência que
   parece errada) fica como a edição dá, e se registra.
5. **Git.**
   - **(João)** Trabalhe no ramo `claude/catena-joao-etapa0`. Antes de
     começar, rode `git fetch origin claude/catena-joao-etapa0` e confirme que
     está em dia.
   - Commit e push nesse ramo ao fim de cada capítulo, e sempre que for parar.
   - Nunca: `main`, rebase de trabalho alheio, force push, pull request,
     publicação ou deploy.
   - Se o push for recusado, faça `git fetch` e `git merge` (não rebase) e
     tente de novo.
6. **Testes.** Antes de cada commit rode
   `node --test "ferramentas/testes/*.test.mjs"`. Tem de dar `fail 0`.

## 4. Leitura obrigatória antes do primeiro capítulo

Leia por inteiro, nesta ordem:

1. `../marcos/TRADUCAO.md`: critérios, tabelas dos autores e das indicações,
   glossário e fórmulas fixas. **Valem inteiros para João.**
2. `TRADUCAO.md` (de João): o que João acrescenta: o verbo do prólogo («erat» →
   «era»), Verbo, verbo e palavras, os quatro autores novos, as indicações de
   João, o glossário de João e a nota de tradução de Jo 1,1-2.
3. `DIARIO-DA-TRADUCAO.md` (de João): as «Escolhas gerais» e as entradas do
   piloto (jo00 e jo01, seções 1 a 4), a do ciclo 1 (jo01, seções 5 a 27), as
   do ciclo 2 (jo03, jo02, jo09), as do ciclo 3 (jo04, jo05) e as do ciclo 4
   (jo07, jo12), as do ciclo 5 (jo08, jo11, jo13, jo18) e as do ciclo 6 (jo19,
   jo20, jo21, jo06). São o modelo de profundidade e de tom. E
   as «Escolhas gerais» de `../marcos/DIARIO-DA-TRADUCAO.md`.
4. `portugues/jo00.txt` ao lado de `latim/jo00.txt`, e `portugues/jo01.txt` ao
   lado de `latim/jo01.txt` (o capítulo 1 inteiro, revisto): como o método fica
   no texto.
5. `revisao-traducao/jo00.json` e `revisao-traducao/jo01.json`: o modelo
   da conferência (as «dúvidas» e os «erros_de_parma»).
6. `revisao/erros-de-parma.tsv`: os erros de impressão de Parma do capítulo que
   vai traduzir (coluna `capitulo`) e a leitura que a tradução segue
   (`a_traducao_le`).
7. `oficina/revisao.md` (de João): a próxima tarefa, o plano dos lotes e as
   lições. **(João)** E todas as seções «Lições» de
   `../marcos/oficina/revisao.md`, do piloto ao fecho da Etapa 2: são a
   experiência de cinco ciclos de revisão, e valem para João.
8. Em `../registro-editorial.json`: as decisões D1 a D8 e
   `joao.etapas.etapa_2`.

## 5. O arquivo traduzido

- **Cabeçalho de metadados** (as linhas antes da primeira linha em branco):
  copie o de `portugues/jo01.txt` e troque o número do capítulo, as páginas de
  Parma (iguais às de `@capitulo` no latim) e o nome do arquivo em
  `@conferencia`; a linha `@traducao` fica «@traducao tradução do projeto Santa
  Homilia, feita do latim (Etapa 2, tarefa 2-03, ciclo N, AAAA-MM-DD); critérios
  em TRADUCAO.md; escolhas em DIARIO-DA-TRADUCAO.md». Não ponha `@parcial` num
  capítulo completo.
- **Blocos.** A mesma sequência de blocos do latim, com as mesmas marcas:
  `@secao`, `@evangelho`, `@trecho`, `@ligacao`. Uma linha em branco separa os
  blocos; cada bloco tem o mesmo número de linhas do latim.
- **`@secao`**: a linha fica **idêntica** à do latim.
- **`@trecho Autor | indicação`**: o autor na forma portuguesa da tabela de
  `../marcos/TRADUCAO.md` e de `TRADUCAO.md` (Alcuíno, Basílio, Dídimo, Haimo);
  a indicação na forma curta (sem os parênteses de fora, sem ponto final salvo
  o de abreviatura), com as formas da tabela das indicações de João. Se o latim
  não tem indicação, a tradução também não tem.
- **`@ligacao`**: o bloco sem autor que liga dois lemas («Sequitur: …»); traduz-se
  como os outros, com a fórmula fixa.
- **Grego**: as palavras gregas ficam letra por letra como no latim.
- **Parênteses**: o mesmo número de «(» e de «)» em cada bloco, também quando a
  edição abre e não fecha.
- **Aspas**: as «» de Parma viram “” no mesmo número e no mesmo lugar; não
  sobra nenhum «» na tradução, e não se acrescentam aspas.

## 6. Como se traduz: o método, ponto por ponto

O critério é `../marcos/TRADUCAO.md` com `TRADUCAO.md`. Aqui vão os pontos em
que os ciclos de Marcos e o piloto de João mostraram que se erra, com o que
registrar.

### 6.1 Fidelidade

Cada frase, oração e inciso do latim tem a sua tradução. Nada se resume, nada
se explica, nada se acrescenta além do que o português exige (o verbo
subentendido, o artigo, a preposição que o caso traz, o antecedente do
relativo). Cada acréscimo que mude a leitura vai para o log («sintaxe»). Onde o
latim é obscuro, traduza o que ele diz e registre a dúvida; não emende. Antes
de traduzir uma frase difícil, diga a função de cada caso: quem faz, quem
recebe, com que palavra concorda cada particípio e cada adjetivo (lições dos
ciclos 3, 4 e 5 de Marcos).

### 6.2 O Evangelho e os lemas

- O `@evangelho` traduz-se do latim da Catena.
- As palavras do Evangelho voltam nos trechos («Sequitur: …», «quod dicitur, …»)
  e nas indicações («super illud, …»): **a mesma palavra latina recebe a mesma
  tradução** nos três lugares. Antes de fixar um versículo, procure como os
  trechos o comentam: a tradução do lema tem de servir ao comentário (piloto de
  Marcos: «calceamenta» → «calçado»; piloto de João: «erat» → «era», porque os
  trechos comentam o próprio verbo).
- Quando um trecho cita o lema de forma diferente do Evangelho (outra ordem,
  outra palavra, outro caso), a tradução acompanha o trecho, e se registra.
- **(João)** Os discursos longos de João voltam muitas vezes nos trechos,
  versículo por versículo e palavra por palavra. Procure no capítulo inteiro
  (`grep` no latim) antes de fixar a tradução de uma palavra do Evangelho.

### 6.3 Tratamento

Segue o número do latim: «tu» → tu, «vos» → vós. Não se moderniza para «você»
nem para «o senhor».

### 6.4 Fórmulas, autores, indicações e glossário

As tabelas de `../marcos/TRADUCAO.md` e de `TRADUCAO.md` são fixas. Palavra fora
do glossário que se repete no capítulo: escolha uma tradução, use-a sempre, e
registre-a no log («vocabulário») na primeira ocorrência, com as outras
ocorrências contadas. Os sentidos de «virtus» (poder, virtude, milagre) e de
«sacramentum» (sacramento, mistério) se escolhem pelo contexto, e **cada
ocorrência** vai para o log.

**(João)** Os termos próprios de João que o piloto ainda não encontrou
(«Paraclitus», «clarificare» e «claritas», «manere» e «mansio», e outros que
voltem em muitos trechos): fixe-os no primeiro capítulo em que aparecem, com
linha «vocabulário» no log, as ocorrências contadas e uma pergunta na parte G
com as opções; o revisor confirma, e a escolha entra no glossário de João.

### 6.5 Pontuação

- Fica a de Parma sempre que o português a admite: a vírgula antes de «et», o
  ponto e vírgula, os dois-pontos antes das palavras citadas, a vírgula antes
  das palavras citadas.
- Entra a vírgula que o português exige: aposto, inciso, gerúndio ou
  particípio intercalado, vocativo, relativa explicativa depois de nome
  próprio.
- Sai a que o português não admite: entre o sujeito e o verbo (quando a ordem
  portuguesa a deixa ali), antes do «que» integrante, antes da relativa
  restritiva.
- Ponto que falta (a frase seguinte começa com maiúscula) entra, e ponto solto
  no meio da frase (seguido de minúscula) sai: os dois são «leituras pelo
  sentido» (6.7). **(João)** O ponto de Parma no meio de uma frase que continua
  com minúscula vira a vírgula que a frase pede, e vai como dúvida (`TRADUCAO.md`,
  «Base»; não é erro D5).
- Ponto antes da fala («disse-lhes. Por que») → dois-pontos (lição 7 do ciclo 2
  de Marcos).
- **A vírgula da fórmula fixa também é a fórmula:** «Ou então,» com a vírgula,
  «Segue-se:» com os dois-pontos. A ferramenta avisa quando falta (seção 7).

### 6.6 Maiúsculas

Pelo uso português, com as exceções de `../marcos/TRADUCAO.md` (nomes divinos
como Parma os dá; Evangelho, Igreja, a Lei, Escritura, o Apóstolo, o Precursor;
profeta, anjo, gentios, judeus, santos, sacerdote, bispo com minúscula) e de
`TRADUCAO.md` (Verbo e verbo). Cada maiúscula de Parma que cai, quando não for
das listas, vai para o log.

### 6.7 Erros de Parma (D5) e leituras pelo sentido

- **D5.** Para cada linha de `revisao/erros-de-parma.tsv` do capítulo: localize
  o erro (coluna `contexto`), traduza a leitura de `a_traducao_le` e registre-o
  na especificação (`erros_de_parma`, seção 7) e no log («erro de Parma»). A
  ferramenta recusa a especificação se faltar algum.
- **(João) O latim de João foi revisto na imagem** em todos os lugares em que
  as três leituras divergiam (Etapa 1: 10.689 decisões em
  `revisao/decisoes.tsv`), e os pontos falsos do OCR também (tarefa 1-05).
  Mesmo assim, o piloto achou um erro de impressão que a tabela não tinha
  («similitudinem», jo01, seção 1). Forma suspeita continua a ser pergunta.
- **Outras formas evidentemente erradas** que ficaram no latim de trabalho
  (letra trocada, palavra cortada, concordância quebrada, ponto ou dois-pontos
  soltos). Para cada uma:
  1. confira se ela não está em `revisao/erros-de-parma.tsv` nem em
     `revisao/decisoes.tsv`;
  2. procure a passagem nas outras testemunhas, com `grep` de duas ou três
     palavras vizinhas. **(João)** As testemunhas de João são três:
     `fontes/parma-archive.txt` (o OCR do archive.org da mesma edição de
     Parma), `fontes/parma-tesseract/lNNN.txt` (o OCR novo de Parma, uma página
     por arquivo; o número é o da imagem, que é a página de Parma mais 12) e
     `fontes/vives.txt` (Vivès, tomo 17). João não tem o Turim;
  3. traduza pelo sentido e registre no log («leitura pelo sentido») o que cada
     testemunha dá, ou «não achado nas outras testemunhas»; a leitura vai
     também para a especificação, como dúvida;
  4. não emende o latim, e não confira nada «na imagem»: você não tem a imagem.
     Escreva «não conferido na imagem». Os dois OCR leem a mesma imagem: quando
     concordam numa forma estranha, isso não prova que Parma a imprime (lição 2
     do ciclo 2 de Marcos).
- O que parece errado mas tem sentido (uma construção rara, uma referência que
  parece trocada, uma frase estranha) fica como a edição dá, e se registra
  («como a edição dá»).

### 6.8 Referências

Forma brasileira (Mt 10, 1Cor 5, Sl 95, Is 49,6), com os números como a
edição dá. Não corrija capítulos nem versículos; se uma referência parecer
errada, registre «não conferido» ou o que você verificou, sem mudar o texto.

## 7. Verificação e especificação da conferência

**Medir o rascunho** (na raiz do repositório):

```bash
python3 ferramentas/homilias/catena/traducao.py medir-rascunho joNN
```

- Tem de dar `erros 0`.
- Cada aviso precisa de um exame escrito na especificação (chave igual ao nome
  que a ferramenta dá, por exemplo `secao 3 trecho 9: frases`): por que o número
  difere e «Nenhuma frase omitida», se for o caso. Um aviso que você não sabe
  explicar é sinal de frase perdida: procure-a.
- **Aviso de fórmula**: corrija o texto. **(João)** Além de «Segue-se», «Em
  verdade … digo» e «Ou de outro modo», a ferramenta agora avisa quando o bloco
  que abre com «Vel» não abre com «Ou então,» (com a vírgula), quando o que abre
  com «Sequitur:» não abre com «Segue-se:», e quando falta um «por isso se
  segue» para um «unde sequitur». Se o caso for mesmo uma exceção, deixe o
  texto, escreva o exame e faça uma pergunta na parte G.

**Especificação** em `oficina/especificacoes/joNN.json`, no formato de
`oficina/especificacoes/jo01.json`:

```json
{
 "mudancas": [{"bloco": "secao 7 trecho 2", "antes": "…", "depois": "…", "motivo": "…"}],
 "duvidas":  [{"bloco": "secao 7 trecho 2", "latim": "…", "traducao": "…", "nota": "…"}],
 "erros_de_parma": [{"chave": "l272:2271:2352", "bloco": "secao 1 trecho 17", "parma": "…", "le": "…", "traducao": "…", "nota": "…"}],
 "exames":   {"secao 7 trecho 2: frases": "…"}
}
```

- **Os nomes dos blocos** são os da ferramenta: `secao N evangelho`,
  `secao N trecho K`, `secao N ligacao K` (K conta os trechos, ou as ligações,
  dentro da seção). Copie-os da lista do `medir-rascunho`: as revisões de Marcos
  acharam, ciclo após ciclo, perguntas com o rótulo errado.
- **«mudancas»:** o que a sua segunda leitura alterou; «antes» é o texto que
  saiu e «depois» o que entrou, ambos literais.
- **«duvidas»:** toda escolha que um revisor poderia questionar: acréscimo,
  ordem mudada, pontuação mudada (fora da regra de rotina), maiúscula,
  palavra fora do glossário, «virtus» e «sacramentum», leitura pelo sentido, o
  que ficou como a edição dá, indicação difícil, referência, grego, e a
  construção escolhida num trecho longo e elíptico, mesmo quando você está
  seguro dela (lição 7 do ciclo 4 de Marcos). Os trechos «latim» e «traducao»
  são cópias literais; para pular um pedaço use « … ». A «nota» diz o que foi
  feito e por quê, com a evidência. Medida: o piloto de João tem 30 dúvidas nas
  seções 1 a 4 do capítulo 1 (42 blocos de texto).
- **«erros_de_parma»:** um por linha de `erros-de-parma.tsv` do capítulo, com
  `chave`, `parma` e `le` iguais aos da tabela e a `traducao` literal do
  rascunho.
- **«exames»:** uma chave para cada aviso, nem mais nem menos.

Depois confira, até dar `0 problema(s)` e `0 citação(ões)`:

```bash
python3 ferramentas/homilias/catena/traducao.py verificar-espec joNN dados/homilias/catena-aurea/joao/oficina/especificacoes/joNN.json
python3 ferramentas/homilias/catena/traducao.py verificar-diario joNN
```

`verificar-diario` procura, letra por letra, cada trecho citado nos campos
«LA:» e «PT:» das linhas de decisão do log. Copie as citações dos arquivos, não
as escreva de memória. Quando o trecho latino tiver as aspas de Parma («»),
corte-o com « … » antes delas: as citações do log vão entre « » e não podem
conter outras.

## 8. O diário de trabalho (`oficina/diario-do-tradutor.md`)

É o documento mais importante da entrega: o revisor trabalha a partir dele. O
que não está no log não foi decidido, foi esquecido. Para cada capítulo, uma
seção `## joNN — capítulo N (ciclo N)` com as partes abaixo, nesta ordem.

**A. Ficha.** Seções e versículos (de `secoes.json`); número de trechos por
autor; as linhas de `erros-de-parma.tsv` do capítulo; o que o capítulo tem de
particular (parêntese sem par, aspas sem par, indicação incompleta, ligações,
sinais de fonte dentro do texto).

**B. Log seção a seção.** Uma subseção `### Seção N (Jo x,y-z)` por seção. Em
cada uma, **uma linha por decisão**, numerada:

```
- joNN-sN-01 | categoria | LA: «…» | PT: «…» | decisão e motivo | precedente: jo01 (conferido: grep -n "…" portugues/jo01.txt → linha 12) | confiança: alta/média/baixa
```

Categorias: `evangelho`, `lema` (a mesma palavra no Evangelho e nos trechos),
`autor`, `indicação`, `fórmula`, `vocabulário`, `pontuação`, `maiúscula`,
`aspas`, `parêntese`, `grego`, `referência`, `sintaxe` (ordem mudada, palavra
acrescentada ou retirada), `erro de Parma`, `leitura pelo sentido`,
`como a edição dá`, `nome próprio`.

As vírgulas de rotina (6.5: aposto, inciso, gerúndio, vocativo) podem ir numa
linha só por bloco, `pontuação (rotina)`, que as enumera; todas as outras
mudanças de pontuação têm linha própria com LA e PT. A ordem portuguesa
normal (o verbo que sobe do fim da oração, o adjetivo depois do nome) também
não precisa de linha; precisa quando a ordem escolhida resolve uma ambiguidade
ou muda a ênfase.

**C. Segunda leitura.** Releia o rascunho inteiro ao lado do latim, frase por
frase. Registre o que mudou (antes → depois, motivo); as frases conferidas sem
mudança, por seção («Seção 6: 23 frases conferidas, sem mudança»); e a
verificação de que nenhuma frase, oração ou inciso do latim ficou sem
tradução, seção por seção, incluindo as ligações curtas (lição 3 do ciclo 4 de
Marcos).

**D. Medida e avisos.** A saída de `medir-rascunho` e o exame de cada aviso.

**E. Precedentes conferidos.** Os `grep` que você rodou (em `portugues/`,
`oficina/rascunhos/`, `../marcos/portugues/` e `fontes/`) e o que cada um
mostrou, incluindo os que **não** confirmaram o que você esperava.

**F. Para o diário oficial.** Um parágrafo de abertura do capítulo (o que ele
contém, os autores mais presentes, o que teve de particular) e a lista das
«Leituras pelo sentido» do capítulo, uma por linha, com a evidência. O revisor
monta as escolhas bloco a bloco a partir da especificação.

**G. Perguntas ao revisor.** O que você não soube decidir: as opções, a que
aplicou e por quê, com o rótulo do bloco copiado da ferramenta.

**H. Entrega.** O resultado de `medir-rascunho`, `verificar-espec`,
`verificar-diario` e dos testes; o hash do commit; a frase «Entregue para
revisão».

**Se o contexto ou o tempo acabar no meio do capítulo:**

1. ponha no cabeçalho do rascunho `@parcial secoes 1-K` (K = a última seção
   completa) e confira com `medir-rascunho` e `verificar-espec`;
2. registre no log até onde chegou, com «PARCIAL» no título da seção;
3. commit e push do rascunho, da especificação e do log;
4. pare. Quem retomar continua da seção K+1 e, no fim, tira o `@parcial`.

## 9. Devolução (exceção)

O revisor aplica as correções; você não responde à revisão. Esta seção vale só
quando `oficina/revisao.md` tiver um capítulo com veredito «DEVOLVIDO» (seção
omitida, trecho inteiro mal entendido). Nesse caso:

1. No seu diário, abra `### Resposta à revisão N (joNN)`.
2. Para **cada** item `R-joNN-xx`, uma linha: `APLICADO`, com o antes → depois
   literal, ou `CONTESTADO`, com o argumento e a evidência.
3. Atualize o rascunho, a especificação e a parte F.
4. Rode de novo `medir-rascunho`, `verificar-espec`, `verificar-diario` e os
   testes.
5. Commit e push, e pare.

## 10. Commits

- **Mensagem:** em português, começando por «Catena João 2-03 (oficina):»,
  seguida do que foi feito. Exemplo: «Catena João 2-03 (oficina): jo10
  entregue para revisão (ciclo 7)».
- **Antes de cada commit, confira o diff:**
  - que só mudou `joao/oficina/` (`git diff --cached --stat`);
  - que não há caminhos da máquina, e-mails ou identificadores de modelo:
    `git diff --cached | grep -nE 'tmp/|home/|root/|[a-z0-9.]+@[a-z0-9-]+\.|claude-'`
    tem de voltar vazio, ou cada linha que aparecer tem de ser examinada e
    explicada no log;
  - que os testes dão `fail 0`.
- **Depois do push**, confirme que o ramo local e o remoto estão iguais.

## 11. Trabalho em lote

O responsável autoriza lotes de capítulos (o plano está em
`oficina/revisao.md`; por decisão do responsável, os capítulos vão na ordem do
calendário, a partir do Natal de 2026). Você traduz os capítulos do lote
seguidos, e o revisor revisa o lote de uma vez. Desde o ciclo 5, a pedido do
responsável, os lotes são maiores (quatro ou cinco capítulos, de 32.000 a
37.000 palavras latinas): o método não muda, e os commits `@parcial` a cada
três ou quatro seções são o ponto de retomada se o trabalho for interrompido.

1. **Ordem.** Primeiro, leia em `oficina/revisao.md` as lições da revisão do
   lote anterior; elas valem para todo o lote. Depois, a devolução pendente, se
   houver (seção 9). Depois, os capítulos na ordem do lote.
2. **Um capítulo por vez, completo.** Para cada capítulo: rascunho,
   especificação e seção do diário (A a H); `medir-rascunho` sem erros,
   `verificar-espec` e `verificar-diario` em 0; os testes; commit e push. Só
   então passe ao próximo. Nos capítulos grandes, faça também commits
   intermediários com `@parcial` (seção 8), a cada três ou quatro seções.
3. **Não pare entre os capítulos** e não espere revisão. Pare só quando o lote
   estiver entregue. A exceção é uma verificação que não chega a 0: registre o
   motivo e pare.
4. **Dúvida não para o lote.** Escolha a opção mais próxima do latim e dos
   precedentes, aplique, registre em G com a alternativa e siga.
5. **Coerência.** A mesma palavra ou expressão latina recebe a mesma tradução
   em todo o João, e como em Marcos, salvo mudança de sentido. Antes de
   decidir, procure em `portugues/`, em `oficina/rascunhos/` e em
   `../marcos/portugues/` com `grep`.
6. **Erro achado depois.** Se perceber um erro num capítulo já entregue do
   mesmo lote, corrija também lá: linha nova na seção desse capítulo,
   «Correção posterior», com o antes e o depois copiados; mudança na
   especificação dele; commit próprio.
7. **Onde parou.** Se a conversa for interrompida ou resumida: releia este
   documento e a tarefa do lote; veja o que já foi entregue com
   `git log --oneline -15` e `ls oficina/rascunhos/`. Não refaça um capítulo
   já entregue.
8. **(João) jo01 — cumprido no ciclo 1.** O ciclo 1 continuou
   `oficina/rascunhos/jo01.txt` a partir da seção 5, sem mudar as seções 1 a 4
   do piloto, com commits `@parcial`, e acrescentou as suas dúvidas e erros de
   Parma à especificação do piloto; o revisor fechou jo01 em 29/12/2026
   (`portugues/jo01.txt`). Do ciclo 2 em diante, cada capítulo começa do zero:
   rascunho novo em `oficina/rascunhos/joNN.txt`, especificação nova em
   `oficina/especificacoes/joNN.json` e seção `## joNN` nova no diário.
9. **Fim do lote.** Commit «Catena João 2-03 (oficina): lote joNN a joNN
   entregue para revisão (ciclo N)», push, e pare.
