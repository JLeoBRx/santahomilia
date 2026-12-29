# Revisão da oficina (Catena Aurea, João, Etapa 2)

Caderno do revisor. Aqui ficam o plano dos lotes, a próxima tarefa do
tradutor, as lições de cada revisão e, para cada capítulo revisto, o veredito e
as correções aplicadas (itens `R-joNN-01`…, com o antes, o depois e o motivo).
O tradutor lê este caderno e não o altera (`INSTRUCOES-TRADUTOR.md`, seção 2).

## Plano dos lotes

Proposto na tarefa 2-02 (27/12/2026), na ordem do calendário, como o
responsável aprovou com o piloto: cada lote traz os capítulos que o site lê
primeiro, a partir do Natal de 2026. O «primeiro dia» é o primeiro dia de
28/12/2026 em diante cujo Evangelho, nas leituras que o site mostra para o dia
(índice das leituras, `dados/leituras/indice.json`, e o calendário do site), é
desse capítulo; os «dias» contam os dias de 25/12/2026 a 31/12/2027. As
palavras são as do latim de trabalho (sem o cabeçalho e sem as linhas `@`).
Cada lote depende da autorização do responsável.

| Ciclo | Capítulos | Palavras latinas | Primeiro dia (dias no período) | Observação |
|---|---|---|---|---|
| 1 | jo01 (seções 5 a 27) | cerca de 19.700 | jo01: 31/12/2026 (8) | lote de calibragem: o primeiro do tradutor em João; Jo 1 é lido em 31/12, 2/1 e 17/1 |
| 2 | jo03, jo02, jo09 | cerca de 20.300 | jo03: 9/1/2027 (6); jo02: 28/2 (3); jo09: 7/3 (1) | |
| 3 | jo04, jo05 | cerca de 22.100 | jo04: 8/3 (1); jo05: 9/3 (3) | Quaresma, 4ª semana |
| 4 | jo07, jo12 | cerca de 15.000 | jo07: 12/3 (3); jo12: 14/3 (5) | jo12 também no Domingo de Ramos (B) e na Semana Santa |
| 5 | jo08, jo11, jo13, jo18 | cerca de 36.850 | jo08: 15/3 (4); jo11: 20/3 (1); jo13: 23/3 (3); jo18: 26/3 (2) | Quaresma, 5ª semana, e Semana Santa |
| 6 | jo19, jo20, jo21, jo06 | cerca de 31.650 | jo19: 26/3 (2); jo20: 28/3 (7); jo21: 2/4 (3); jo06: 9/4 (12) | Sexta-feira Santa (a Paixão é Jo 18–19), Páscoa e Tempo Pascal |
| 7 | jo10, jo14, jo15, jo16, jo17 | cerca de 36.500 | jo10: 18/4 (3); jo14: 23/4 (5); jo15: 25/4 (7); jo16: 4/5 (6); jo17: 11/5 (3) | Tempo Pascal; último lote |

São cerca de 182.000 palavras latinas nos sete ciclos, mais as 3.700 do piloto
(jo00 e jo01, seções 1 a 4). O capítulo 1 é o maior de João; o ciclo 1 é só
ele.

**Plano refeito na revisão do ciclo 4 (29/12/2026).** Durante a revisão do
ciclo 4, o responsável pediu rodadas maiores («Vmaos fazer rodadas com
quantidade maiores para evitar eu ter que repassar muitas etapas»). Os ciclos 1
a 4 ficam como foram feitos; os ciclos 5 a 9 do plano original passaram a três
ciclos (5 a 7), na mesma ordem do calendário, com cerca de 32.000 a 37.000
palavras latinas cada um, mais do dobro do ciclo 4. O tradutor traduz um
capítulo por vez, como antes, e entrega o lote inteiro de uma vez. O plano
original dos ciclos 5 a 9 (tarefa 2-02, 27/12/2026) fica registrado aqui:

- ciclo 5: jo08 e jo11, cerca de 21.100 palavras (Quaresma, 5ª semana);
- ciclo 6: jo13, jo18 e jo19, cerca de 22.700 (Semana Santa);
- ciclo 7: jo20, jo21 e jo06, cerca de 24.600 (Páscoa e Tempo Pascal);
- ciclo 8: jo10, jo14 e jo15, cerca de 21.800 (Tempo Pascal);
- ciclo 9: jo16 e jo17, cerca de 14.700 (Tempo Pascal; último lote).

As palavras do plano original contavam também as linhas `@` (cabeçalhos e
indicações); as do plano novo, como pede o caderno, contam só o texto.

## Lições herdadas de Marcos (valem desde o ciclo 1)

Todas as seções «Lições» de `../marcos/oficina/revisao.md`, do piloto ao fecho
da Etapa 2, valem para João: o tradutor as lê antes do ciclo 1
(`INSTRUCOES-TRADUTOR.md`, seção 4). As que mais pesaram nas revisões de Marcos:

1. **Construção antes de vocabulário.** Quem faz e quem recebe, com que palavra
   concorda cada particípio e adjetivo, a que antecedente volta cada relativo,
   onde acaba a frase (Marcos, ciclo 3, lição 1; ciclo 4, lições 1 e 2; ciclo
   5, lições 1 e 2).
2. **A testemunha citada tem de ser a que a busca mostra**, e o que não foi
   achado diz-se «não achado» (mc02, lição 8; ciclo 3, lição 2).
3. **Forma impossível não se traduz ao pé da letra**: pergunta na parte G, com o
   que cada testemunha traz; os dois OCR leem a mesma imagem (ciclo 2, lições 1
   e 2).
4. **Precedentes antes de escolher**: `grep` em `portugues/` (de João e de
   Marcos) e nas tabelas de `TRADUCAO.md` (ciclo 4, lição 4; ciclo 5, lição 4).
5. **Ligações e trechos curtos palavra por palavra** (ciclo 4, lição 3).
6. **O glossário se confere palavra latina por palavra latina**, e a vírgula da
   fórmula fixa também é a fórmula (fecho, lições 1 e 2).
7. **Rótulo do bloco copiado da ferramenta** (mc02, lição 9; ciclo 2, lição 10;
   ciclo 3, lição 9).

## Lições do piloto de João (valem desde o ciclo 1)

1. **O lema manda, também no verbo.** «erat» de Jo 1,1-2 é «era» nas quatro
   frases, porque os trechos comentam o próprio verbo (`TRADUCAO.md`, «O verbo
   do prólogo», e a nota de tradução). Antes de fixar um versículo, leia os
   trechos que o comentam (lição 2 do piloto de Marcos).
2. **Verbo, verbo e palavras.** «Verbo» para Cristo, com a caixa de Parma;
   «verbo» na analogia do verbo humano e na gramática; «palavras» para «verba».
   Onde Parma imprime «verbum» com minúscula ao falar de Cristo, ainda numa
   citação do lema, a tradução guarda a minúscula e registra a dúvida
   (`TRADUCAO.md`, «Verbum e verbum em João»).
3. **O latim de João foi revisto na imagem, e mesmo assim tem erros de Parma
   novos.** O piloto achou «similitudinem» por «similitudinum» (jo01, seção 1),
   que a tabela D5 não tinha: o genitivo plural é o que a frase pede («in illo
   autem genere similitudinum»), como no mesmo trecho, poucas linhas antes («in
   uno genere similitudinum»). Uma palavra que quebra a construção é pergunta na
   parte G, mesmo que pareça certa (Marcos, ciclo 1, lição 4).
4. **Ponto de Parma no meio da frase.** Quando a frase continua com minúscula
   depois do ponto («narrantem. dicta», jo00), a tradução põe a vírgula e
   registra a dúvida. Não é erro D5.
5. **Sinais de fonte dentro do trecho** («Ex Gestis Concilii ephesini.», «(Cap.
   6).») traduzem-se no lugar, com as formas das indicações; o trecho não se
   divide.
6. **Palavras nomeadas como palavras** ficam sem aspas, como em Parma, e o artigo
   as faz nomes em português («o era com o fez»).

## Lições do ciclo 1 de João (valem desde o ciclo 2)

Da revisão de jo01, seções 5 a 27 (29/12/2026; revisão completa abaixo):

- Ligar cada relativo e cada ablativo ao seu termo antes de traduzir a frase: «ea … condescensione» é ablativo, «eam» retoma a voz, «quod … Verbo» é o Verbo que nos criou, «dantis» é genitivo. Quando a frase portuguesa fica obscura, o erro costuma estar aí.
- Seguir as regras e os precedentes de Marcos, que valem para João: a vírgula de Parma antes das palavras citadas fica; «Quia» que abre a fala é «Que» («e confessou, Que eu não sou o Cristo»); «quia» depois de «testimonium perhibui» é «de que»; «vir» é «varão» (também no Evangelho), «marido» só para o esposo; «conservus» é «conservo»; «in nov. exempl.» é «nos exemplares novos»; «al.» fica como a edição o dá.
- Não inverter o alcance de uma negação («nequaquam … suspicantur»: suspeitam que nem os anjos veem a Deus de modo algum) nem o de «só» («solum Christum»: só Cristo).
- Conferir número e pessoa: «sequentibus» é plural; «intelligas» é «entendas»; «crederent» de oração consecutiva é «acreditariam».
- «intantum … inquantum» é «nessa medida … na medida em que»; «scilicet» não entra no meio de uma oração relativa («Aquele, a saber, a quem estava desposada»).
- Antes de ler uma forma estranha como erro, procurar a grafia medieval: «dieta» é «diaeta», o regime de vida.
- Quando o latim traz um sinal solto ou uma aspa sem par, perguntar (como se fez) e não corrigir; o revisor confere na imagem. Neste ciclo 14 desses casos eram falhas do OCR, e as aspas soltas, quase sempre, uma aspa de abertura perdida ou uma letra quebrada.

## Lições do ciclo 2 de João (valem desde o ciclo 3)

Da revisão de jo03, jo02 e jo09 (29/12/2026; revisão completa abaixo):

- Conferir cada indicação com as tabelas antes de traduzir: «ubi supra» é «no lugar citado» e «ut supra» é «como acima», e as duas não se trocam; «lib. 83 Quaest.» é a obra «Oitenta e três questões», não o livro 83; «homil.» é «hom.» e «tr.» é «tratado»; os parênteses de fora saem, e «super illud, X» é «sobre o passo: X»; as aspas das citações dentro da indicação também são “ ”. Uma forma nova vai para o diário, e o revisor a põe na tabela.
- Ligar cada termo ao seu verbo antes de escolher a construção: «quod alii credant» é objeto de «respondet» (o que outros creiam); «juvandos» é gerundivo, objeto de «consolaturum»; «Deum verum» é predicativo de «crederet»; «quia» depois de «mirari» e de «scire» é «de que» e «que»; «oportet» é impessoal; um ablativo absoluto não é o sujeito da frase.
- Quando uma frase latina obscura tem chamada de nota de Parma, ler a nota antes de traduzir (as notas tiradas do texto estão em `revisao/notas-tiradas.tsv`, por página): em jo09 a nota dá a leitura de Nicolai, «Ita forte quid etc.», e mostra que «forte» é adjetivo.
- Escolher o sentido pelo contexto nas palavras de dois sentidos: «forte» (talvez, ou forte), «continuo» (logo), «remisse» (com moderação), «praestigium» (sortilégio), «commoti» (perturbados), «iterato» (de novo); o mesmo verbo latino, no mesmo passo, fica o mesmo verbo em português («arguistis … arguet»).
- O lema citado no comentário segue o bloco do Evangelho só quando o comentário cita o mesmo texto: em jo03, seção 10, o Evangelho de Parma não tem «de terra est», e o «et» fica «também»; a ligação, que cita a Vulgata inteira, fica com «e».
- Comparar o Evangelho de cada seção com o texto que o comentário cita: em jo09 a colação tinha perdido «Moysi» («Nos scimus quia Moysi locutus est Deus»), e o comentário o supõe. Uma palavra que parece faltar no latim se pergunta, como um sinal solto.

## Lições do ciclo 3 de João (valem desde o ciclo 4)

Da revisão de jo04 e jo05 (29/12/2026; revisão completa abaixo):

- Ligar cada termo ao seu verbo continua o erro mais frequente (lição do ciclo 2): «eum … sermonem» (a palavra que recebeu), «a Christo» com passivo (por Cristo), «vobis» como termo de comparação (do que vós), «docentem» (aquele que a ensinava), «factos» no plural (tornados capazes), «Quid … calumniae» (que calúnia), «actus est falso reus» («reum agere», acusar), «noxas dabit» (pagará a pena).
- Os números das citações: quando o capítulo que Parma imprime não combina com o texto citado (Sl 82 por 83, Gn 59 por 49, «infra 19» por 8, 2Cor 6 por 5, «lib. 85 Quaest.» por 83), a tradução não copia o número em silêncio: pergunta em G, com o texto citado. O revisor confere na imagem e registra o erro de impressão (D5). Neste ciclo, dois desses números não foram perguntados.
- A caixa segue o critério de Marcos: anjo, profeta, apóstolos, patriarca, evangelista e centurião com minúscula; com maiúscula, só «a Lei e os Profetas», «o Apóstolo» (Paulo) e os títulos de obra («Harmonia dos evangelistas», na forma da tabela de Marcos; corrigido na revisão do ciclo 4: este exemplo dava «Sobre a concórdia dos Evangelistas», forma que a revisão do ciclo 3 deixou passar em jo04 e jo05 e que vai para o fecho da Etapa 2). A maiúscula do latim («Angeli», «Prophetae») não decide. Foram 47 correções neste ciclo.
- Um termo fixado vale também no Evangelho, e o lema citado no comentário segue o Evangelho: «claritas» é «claridade», como em jo01, também em Jo 5,41, onde o Evangelho distingue «claritatem» de «gloriam» (R-jo05-79).
- «Quoniam» que só abre uma fala citada não se traduz: os dois-pontos fazem o seu papel («replicar-lhe: Não te cremos»; «como dizes: Sei que é verdadeiro»).
- Cada indicação com as tabelas, também as fórmulas de lugar: «circa med.» é «perto do meio», como «circa princ.» é «perto do início»; «a med.» é «a partir do meio»; «homil. ead.» é «mesma hom.», sem número, ainda que o número se saiba.
- Sinais estranhos no latim de trabalho («?.», «!», «!;», o ponto antes de minúscula, um «?» solto) se perguntam sempre em G, com a chave: neste ciclo, oito deles eram do OCR e foram corrigidos no latim pela imagem; o «?.» de «saeculorum? (5).» é o ponto da chamada de nota tirada do texto.

## Lições do ciclo 4 de João (valem desde o ciclo 5)

Da revisão de jo07 e jo12 (29/12/2026; revisão completa abaixo):

- Ligar cada termo ao seu verbo continua o erro mais frequente (lições dos ciclos 2 e 3): o sujeito do infinitivo («Constat autem plus amare hominem interiorem»: é o homem interior que ama mais), a interrogativa indireta como sujeito («quid sit ipse, nescitur»: não se sabe o que ele é), o ablativo absoluto («Bibito … liquore»: bebido este líquido; «rationali creatura administrante»: por ministério da criatura racional), «causa» com genitivo (por causa do exemplo), «prope … ut» (estar perto de), «non est» com infinitivo (não é possível), um particípio que rege dois membros («non ea tantum … sed omnia opera bona … faciens»), «eum … in quo» (aquele em quem) e um sujeito e um objeto trocados («Gloriam Christi crucem vocat»: chama glória à cruz). E uma negação faltou: «nisi … mortuum fuerit» é «se … não morrer».
- Os números das indicações de Agostinho se conferem com as vizinhas: um tratado cobre uma passagem seguida de João, e um número que salta (27 entre os 28, 33 entre os 30, 80 entre os 50, 62 entre os 52) é erro de impressão; pergunta-se em G, como os capítulos bíblicos (lição do ciclo 3). Neste ciclo foram sete números errados (quatro tratados e Pr 3, Rm 2 e 2Cor 7) e só dois foram perguntados.
- «Quia» que só abre uma fala citada também não se traduz, como «quoniam» (lição do ciclo 3): «diziam: É bom».
- As chamadas das notas dos editores de Parma («1», «(2)») não são texto: não passam à tradução. Se o latim de trabalho as traz, pergunta-se em G (o revisor as tira do latim, D6).
- Quando o trecho cita o lema com letra diferente da do Evangelho (sem «eis», «Dicit» no presente, «qui» por «quia»), a tradução segue o trecho; a regra de traduzir o lema citado como no Evangelho vale para o que é igual.
- Palavras portuguesas que enganam: «dominicus» não é «dominical» (de domingo), mas «do Senhor» ou «senhorial»; «praeventa» não é «prevenida» (avisada); «commemorare» é «mencionar»; «unicus» é «único», não «Unigênito»; «semen David» é a descendência de Davi.
- «supra N» e «infra N» são «acima em N» e «abaixo em N», a forma dos capítulos fechados, nunca «acima, N» nem «adiante, N» (sete correções neste ciclo).
- Os sinais estranhos foram bem perguntados: das 24 leituras do latim corrigidas pela imagem neste ciclo, 22 estavam nas perguntas G (faltaram «revelavit sequitur» e «ausus, est»). Continue assim, com a chave quando a souber.

## Próxima tarefa

**Ciclo 5 (jo08, jo11, jo13, jo18): aguarda a autorização do responsável.** O
ciclo 4 (jo07, jo12) foi entregue em 29/12/2026, revisto e fechado pelo
revisor no mesmo dia (revisão abaixo) e aguarda a avaliação do responsável: os
dois capítulos estão em `portugues/`. O plano foi refeito em ciclos maiores
(acima). Autorizado o ciclo 5, o tradutor:

1. lê as lições acima, as de Marcos, as do piloto e as dos ciclos 1 a 4, e a
   revisão do ciclo 4 (abaixo), com as respostas às suas perguntas;
2. traduz os capítulos na ordem do plano, jo08, jo11, jo13 e jo18, um por vez e
   completo, cada um do zero: rascunho em `oficina/rascunhos/joNN.txt`,
   especificação em `oficina/especificacoes/joNN.json` e seção `## joNN` no
   diário de trabalho, com as partes A a H (`INSTRUCOES-TRADUTOR.md`, seções
   5, 7, 8 e 11);
3. faz commits intermediários `@parcial` a cada três ou quatro seções e, ao fim
   de cada capítulo, o commit do capítulo;
4. entrega o lote com `medir-rascunho`, `verificar-espec` e `verificar-diario`
   em 0 e os testes em `fail 0`, com o commit «Catena João 2-03 (oficina):
   lote jo08, jo11, jo13 e jo18 entregue para revisão (ciclo 5)», e para.

## Revisões

### Revisão do ciclo 1, jo01 (seções 5 a 27) — 2026-12-29

**Entrega.** O tradutor entregou as seções 5 a 27 de jo01 em 28/12/2026, com seis commits parciais (d6dee48, 4f1a99d, a94ac97, d981e14, 387076f, 164e9d0) e o commit de entrega (c97d318), e parou como mandam as instruções. Só arquivos da oficina mudaram (rascunho, especificação e diário de trabalho). As seções 1 a 4 do piloto ficaram intactas; só mudaram as linhas `@traducao` e `@parcial`.

**Verificações.** Na entrega, `medir-rascunho`: 328 blocos, 0 erros, 5 avisos (secao 3 trecho 6, do piloto; secao 7 trecho 2; secao 18 trecho 10; secao 24 trecho 9; secao 26 trecho 2), todos examinados na especificação. `verificar-espec`: 0 problemas; `verificar-diario`: 0 citações fora dos textos; testes: 916 aprovados e 1 reprovado, o do piloto, que exigia `@parcial` (jo01-G-127; o revisor o mudou para conferir o hash das seções 1 a 4). A seção H do diário de trabalho dá 187 dúvidas, 21 erros de Parma e 4 exames: são os das seções 5 a 27; a especificação, com o piloto, tem 217, 24 e 5. Os números batem.

**Leitura.** As seções 5 a 27 lidas ao lado do latim, bloco a bloco; as leituras duvidosas conferidas na imagem de Parma (archive.org, p. 258 e 262 a 283), ampliada três vezes. A tradução é completa e fiel na maior parte; o tradutor registrou cada escolha, perguntou as formas suspeitas com o que cada testemunha traz (127 perguntas) e não acrescentou palavra onde o latim falhava. Os erros que ficaram são sobretudo de construção: relativos e ablativos mal ligados («ea … condescensione», «quod … Verbo», «eam» que retoma a voz, «dantis» genitivo); o alcance de uma negação invertido («nequaquam … suspicantur»); singular e plural («sequentibus»); «intantum» («nessa medida»); objetos trocados («originale et singulorum superaddita», «virtutem … et desiderium»); o «scilicet» posto dentro da oração relativa; e regras e precedentes de Marcos não seguidos: a vírgula de Parma antes da fala, «Quia» que abre a fala como «Que», «vir» como «varão», «conservo», «nos exemplares novos». Uma forma suspeita foi mal resolvida: «dieta», que Parma imprime e é o regime de vida, foi lida «dicta».

**Veredito: APROVADO PARA FECHAMENTO**, com 121 correções aplicadas pelo revisor (`aplicar-revisao`: `R-jo01-01` a `R-jo01-121`) e as notas de 10 dúvidas completadas com a correção do latim. jo01 fechado pelo revisor: `portugues/jo01.txt` (o capítulo inteiro, seções 1 a 27), conferência registrada em `revisao-traducao/jo01.json` (328 blocos, 0 erros, 5 avisos examinados), entrada no diário oficial (`DIARIO-DA-TRADUCAO.md`). Depois das correções, `verificar-diario` acusa 66 citações do diário do tradutor que já não estão no texto: é o esperado (o diário do tradutor registra o que foi entregue; o diário oficial, o que ficou).

**Correções do latim de trabalho (regra D6).** 14 decisões de leitura em `revisao/decisoes.tsv`, cada uma vista na imagem ampliada três vezes e listada no diário oficial com a página: a aspa de abertura perdida pelo OCR («Initio», «factus»); aspas e sinais que Parma não imprime («non «esse», «possunt?.», «tamen.», «in» aqua», «meam:».», «A.», «ei?», «quod;»); letras e caixa («Ft», «itt», «joannis», «Videtur»). Nenhuma palavra reposta e nenhum erro de impressão novo. O latim foi gerado de novo (`colacao_joao.py gerar`: 10.703 decisões, 0 dúvidas pendentes), e a diferença de palavras com o anterior são exatamente as 14.

**Tabelas de João.** As formas de indicação novas que o tradutor fixou e o revisor confirmou foram postas na tabela de `TRADUCAO.md` («Indicações das fontes de João»), e os termos fixados neste ciclo, no glossário de João (vir, conservus, dieta, documentum, innatus, Dei genitrix, zelotype e os nomes de lugar e de pessoa).

**Perguntas do tradutor (G).**

- jo01-G-01: aceita: a decisão da Etapa 1 fica. («comprehendit»).
- jo01-G-02: aceita.
- jo01-G-03: aceita.
- jo01-G-04: (a) corrigida: a imagem de Parma mostra «« Initio», com a aspa de abertura (p. 262, ampliada três vezes); o latim foi corrigido (D6), e a tradução abre a aspa (R-jo01-02). (b) e (c) aceitas.
- jo01-G-05: aceita.
- jo01-G-06: (a) aceita; (b) corrigida: «reddidit» é «restituiu»: «Restituiu o autor» (R-jo01-03). «não nascido» entra no glossário de João.
- jo01-G-07: aceita.
- jo01-G-08: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-09: corrigida: «prava» é predicativo de «non entia»: «o Apóstolo chama não entes às coisas perversas» (R-jo01-04).
- jo01-G-10: corrigida: a imagem de Parma mostra «non esse» (p. 263, ampliada três vezes); o latim foi corrigido (D6); o «e» quebrado na impressão tinha sido lido como aspa. A aspa sai da tradução (R-jo01-117).
- jo01-G-11: aceita.
- jo01-G-12: aceita: é a forma da tabela de Marcos. («aliq. ante finem» → «um tanto antes do fim»)
- jo01-G-13: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-14: aceita.
- jo01-G-15: aceita: é a forma da tabela de Marcos.
- jo01-G-16: aceita.
- jo01-G-17: aceita.
- jo01-G-18: aceita; no mesmo trecho, «compreendeu» e «excetuou», no tempo de «excepit» (R-jo01-08, R-jo01-09).
- jo01-G-19: aceita: é a regra de Marcos («super X» → «sobre: X»).
- jo01-G-20: aceita.
- jo01-G-21: aceita.
- jo01-G-22: aceita.
- jo01-G-23: aceita.
- jo01-G-24: aceita.
- jo01-G-25: aceita.
- jo01-G-26: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-27: aceita.
- jo01-G-28: aceita: o número fica como a edição o dá (regra de Marcos).
- jo01-G-29: aceita.
- jo01-G-30: corrigida: «não é indicativo do processo para o ser» (R-jo01-18); no mesmo trecho, R-jo01-16, R-jo01-17.
- jo01-G-31: aceita.
- jo01-G-32: aceita.
- jo01-G-33: aceita.
- jo01-G-34: aceita.
- jo01-G-35: corrigida: o objeto de «illuminabat» é aquele por quem queria ser mostrado: «Ele mesmo, pois, iluminava aquele por quem» (R-jo01-19); na mesma frase, «não precisaria ser iluminado» (R-jo01-20).
- jo01-G-36: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-37: aceita: a imagem de Parma mostra «quod il-», sem sinal (p. 267, ampliada três vezes); o latim foi corrigido (D6); a tradução fica.
- jo01-G-38: aceita: a vírgula final é a do latim de trabalho, e a tradução não completa a frase.
- jo01-G-39: corrigida: «se cessasse de proferir o seu Verbo» (R-jo01-21); no mesmo trecho, «a totalidade das coisas» e «não se afasta de coisa alguma» (R-jo01-22, R-jo01-23).
- jo01-G-40: aceita.
- jo01-G-41: aceita.
- jo01-G-42: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-43: corrigida: «vir» é «varão», regra do glossário de Marcos, também no Evangelho («nem da vontade do varão»), e em todo o capítulo (R-jo01-43, R-jo01-45, R-jo01-46, R-jo01-47, R-jo01-44, R-jo01-50, R-jo01-71, R-jo01-78, R-jo01-79, R-jo01-80, R-jo01-81, R-jo01-109); «marido» fica só para o esposo («super virum», «pro marito»).
- jo01-G-44: aceita.
- jo01-G-45: corrigida: «ea … condescensione» é ablativo, e «hoc» é o objeto de «operatus est» (R-jo01-26).
- jo01-G-46: aceita.
- jo01-G-47: aceita.
- jo01-G-48: corrigida: «hoc quidem … illud vero»: «isto, de fato, é de Deus, a saber, dar a graça; aquilo, porém, é do homem» (R-jo01-42).
- jo01-G-49: aceita: a imagem de Parma mostra «possunt ?», sem ponto (p. 268, ampliada três vezes); o latim foi corrigido (D6).
- jo01-G-50: aceita.
- jo01-G-51: aceita; no mesmo trecho, «eam» retoma a voz: «assumindo-a, na qual» (R-jo01-30).
- jo01-G-52: aceita: é a regra de Marcos (a indicação como a edição a dá).
- jo01-G-53: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md). As referências ficam como a edição as dá.
- jo01-G-54: corrigida: «quo ad unionem» vai com «collatae»: «as naturezas reunidas para a união» (R-jo01-32).
- jo01-G-55: (a) aceita: é a forma da tabela de Marcos. (b) corrigida: «a causa da origem humana, mais que o mistério», sujeito de «animaverit» (R-jo01-33). (c) aceita.
- jo01-G-56: aceita; a forma entra no glossário de João (TRADUCAO.md).
- jo01-G-57: aceita.
- jo01-G-58: corrigida a forma: «nos exemplares novos», como na tabela de Marcos (R-jo01-118); o resto entra na tabela de João.
- jo01-G-59: aceita.
- jo01-G-60: aceita.
- jo01-G-61: aceita: a decisão da Etapa 1 fica. No mesmo trecho, «por gratidão», «tomada de antemão» e «aceitável» (R-jo01-34, R-jo01-35, R-jo01-48, R-jo01-49).
- jo01-G-62: aceita.
- jo01-G-63: aceita.
- jo01-G-64: (a) aceita: a imagem de Parma mostra «Joannis» (p. 271, ampliada três vezes); o latim foi corrigido (D6); a tradução fica. (b) corrigida: «fore» vale «esse», e o sujeito é o do Evangelho: «conjecturo que é primeiro que eu» (R-jo01-36). (c) aceita.
- jo01-G-65: corrigida: o primeiro «huic» retoma a Lei, que na frase portuguesa é a mais distante: «e àquela acrescenta: Foi dada» (R-jo01-51).
- jo01-G-66: aceita.
- jo01-G-67: aceita.
- jo01-G-68: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-69: corrigida: «nos exemplares novos» (R-jo01-119) e «cap. 38 al. 28», com «al.» como a edição o dá (R-jo01-120), formas de Marcos.
- jo01-G-70: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-71: aceita.
- jo01-G-72: aceita.
- jo01-G-73: aceita.
- jo01-G-74: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-75: aceita.
- jo01-G-76: aceita: a imagem de Parma mostra «Et», com o braço de baixo do «E» apagado (p. 258, ampliada três vezes); o latim foi corrigido (D6). No mesmo Evangelho, a vírgula de Parma antes da fala fica, e «Quia» que abre a fala é «Que» (R-jo01-53, R-jo01-52, R-jo01-56, R-jo01-58).
- jo01-G-77: aceita.
- jo01-G-78: (a) corrigida: Parma imprime «dieta» (vista na imagem), grafia de «diaeta», o regime de vida; não é «dicta»: «dieta comum» (R-jo01-57). (b), (c) e (d) aceitas.
- jo01-G-79: aceita: a imagem de Parma mostra só uma mancha à meia altura da linha depois de «nec tamen», não um ponto (p. 274, ampliada três vezes); o latim foi corrigido (D6); a tradução não muda.
- jo01-G-80: (a) e (c) aceitas; (b) corrigida: a imagem de Parma mostra a aspa de abertura no começo da linha («« factus est timor») (p. 274, ampliada três vezes); o latim foi corrigido (D6), e a tradução abre a aspa no mesmo lugar (R-jo01-62). No mesmo trecho, «não tratava de se» e «tendo surgido» (R-jo01-61, R-jo01-63).
- jo01-G-81: corrigida: «verbo» é o instrumento: «destruindo com a palavra as suspeitas que não eram» (R-jo01-65); nada acrescentado.
- jo01-G-82: aceita: a imagem de Parma mostra «ut» em itálico (p. 275, ampliada três vezes); o latim foi corrigido (D6); a tradução já lia «para que».
- jo01-G-83: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-84: aceita.
- jo01-G-85: corrigida: «praedicamenta» são as pregações: «com as pregações da vida» (R-jo01-66).
- jo01-G-86: aceita.
- jo01-G-87: aceita.
- jo01-G-88: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-89: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-90: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-91: (a) corrigida: «pridem» é «antes» (a visitação é anterior) (R-jo01-72); (b) aceita: o número fica como a edição o dá.
- jo01-G-92: (a) aceita: é a forma da tabela de Marcos. (b) aceita, sem acrescentar o verbo; no mesmo trecho, «nestas coisas que foram, a saber, antes» e «o que foi dito antes» (R-jo01-74, R-jo01-75). (c) aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-93: aceita.
- jo01-G-94: (a) aceita; (b) aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-95: corrigida: «originale et singulorum superaddita» são os dois objetos de «dimittit»: «o qual pecado original, de fato, e os acrescentados por cada um, Cristo perdoa» (R-jo01-77); nada acrescentado.
- jo01-G-96: aceita.
- jo01-G-97: (a) aceita: a decisão da Etapa 1 (D5) fica. (b) corrigida: a imagem de Parma mostra «in aqua», sem aspa (p. 278, ampliada três vezes); o latim foi corrigido (D6), e a aspa sai da tradução (R-jo01-82).
- jo01-G-98: corrigida: «conservo», como em secao 16 trecho 2 («conservos») (R-jo01-83); a palavra entra no glossário de João.
- jo01-G-99: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-100: aceita: o genitivo com «indigere» está certo; a tradução fica.
- jo01-G-101: corrigida: «invenis» é «encontras» (R-jo01-90); «achas» se leria «pensas». No mesmo trecho, «e não quis que o servo pusesse a esperança no servo» (R-jo01-91).
- jo01-G-102: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-103: aceita.
- jo01-G-104: aceita.
- jo01-G-105: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-106: aceita.
- jo01-G-107: aceita.
- jo01-G-108: aceita.
- jo01-G-109: aceita.
- jo01-G-110: aceita: Parma não imprime a aspa de abertura (vista na imagem); a tradução fica com a de fecho só, no mesmo lugar.
- jo01-G-111: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-112: aceita; a forma entra no glossário de João (TRADUCAO.md).
- jo01-G-113: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-114: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-115: aceita.
- jo01-G-116: corrigida: a imagem de Parma mostra «meam: » sed», sem ponto (p. 282, ampliada três vezes); o latim foi corrigido (D6), e a vírgula sai da tradução (R-jo01-102). No mesmo trecho, «quando se menciona» (R-jo01-101).
- jo01-G-117: aceita: a imagem de Parma mostra «A Nazareth», sem ponto (p. 258, ampliada três vezes); o latim foi corrigido (D6); a tradução fica. No Evangelho da seção, «encontramos Jesus», sem sinal, como Parma (R-jo01-103).
- jo01-G-118: aceita.
- jo01-G-119: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-120: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-121: corrigida: «forte» em pergunta retórica é «acaso»: «Acaso não tinha pecado? Acaso não lhe era necessário o médico?» (R-jo01-110).
- jo01-G-122: corrigida: a imagem de Parma mostra «ei Nathanael:», sem interrogação (p. 283, ampliada três vezes); o latim foi corrigido (D6), e o sinal sai da tradução (R-jo01-111).
- jo01-G-123: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-124: aceita: «al.» como a edição o dá, com o ponto de abreviatura (regra de Marcos).
- jo01-G-125: (a) corrigida: «e está aqui, no alto em si, embaixo nos seus» (R-jo01-116); (b) e (c) aceitas.
- jo01-G-126: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-127: aceita: o teste do piloto foi mudado pelo revisor: confere o hash das seções 1 a 4, e o capítulo inteiro tem a sua conferência.

**Lições.** Na seção «Lições do ciclo 1 de João (valem desde o ciclo 2)», acima.

### Revisão do ciclo 2, jo03, jo02 e jo09 — 2026-12-29

**Entrega.** O tradutor entregou o lote em 29/12/2026, com seis commits parciais (d4703a4, ac4ea7c, 7dc94d5, 5c102b1, 2c2a59a, 67f282c), um commit por capítulo (c250a0a, 89870cc, ebfe590) e o commit de entrega (d9a7dc9), e parou como mandam as instruções. Só arquivos da oficina mudaram (os três rascunhos, as três especificações e o diário de trabalho).

**Verificações.** Na entrega (refeitas pelo revisor no commit d9a7dc9): `medir-rascunho` com 145, 104 e 84 blocos, 0 erros e 0 avisos; `verificar-espec` com 0 problemas; `verificar-diario` com 0 citações fora dos textos; testes: 918 aprovados, 0 reprovados. As especificações trazem 72, 92 e 63 dúvidas e 7, 5 e 4 erros de Parma; as perguntas G são 44, 22 e 15.

**Leitura.** Os três capítulos lidos ao lado do latim, bloco a bloco, e as leituras duvidosas conferidas na imagem de Parma (archive.org, p. 284 a 301 e 365 a 370), ampliada. A tradução é completa e fiel na maior parte, e o tradutor perguntou o que devia perguntar. Os erros que ficaram são sobretudo de construção, como no ciclo 1: termos mal ligados ao verbo («quod alii credant», «juvandos», «Deum verum», «qui» que retoma a serpente, «Dies … erat Christus»), «quia» completivo lido como causal, palavras de dois sentidos tomadas no sentido errado («forte», «continuo», «remisse», «praestigio»), e indicações que não seguem as tabelas («ubi supra» e «ut supra» trocados, «liv. 83 das Questões», «homil.» e «tr.» sem a forma curta).

**Veredito: APROVADO PARA FECHAMENTO**, com 94 correções aplicadas pelo revisor (`aplicar-revisao`: `R-jo03-01` a `R-jo03-31`, `R-jo02-01` a `R-jo02-32`, `R-jo09-01` a `R-jo09-31`) e as notas das dúvidas que citavam o latim antigo completadas na especificação. Os três capítulos fechados pelo revisor: `portugues/jo03.txt`, `portugues/jo02.txt` e `portugues/jo09.txt`, conferências em `revisao-traducao/` (0 erros, 0 avisos) e entradas no diário oficial (`DIARIO-DA-TRADUCAO.md`). Depois das correções, `verificar-diario` acusa 24, 30 e 33 citações do diário de trabalho que já não estão no texto: é o esperado. Numa conferência das citações latinas dos motivos com o latim de trabalho, sete motivos traziam o latim citado de memória e foram corrigidos na especificação antes do fecho (R-jo03-07, 13, 14, 19, 22 e 23; R-jo02-05); a primeira forma está no commit 590832a. Um deles mudou a leitura (R-jo03-31, acima, G-14).

**Correções do latim de trabalho (regra D6) e erro de Parma novo (D5).** 22 decisões de leitura em `revisao/decisoes.tsv` (6 em jo03, 6 em jo02, 10 em jo09), cada uma vista na imagem ampliada e listada no diário oficial com a página: uma palavra perdida pela colação («Moysi», em jo09, seção 4, Evangelho: o OCR novo juntou «quia-Moysi»); letras lidas mal pelo OCR («perfectae», «Ennon» duas vezes, «Al», «qvi», «vnde», «e!», «tit» por «ut»); sinais que Parma não imprime («?.» duas vezes, «Quoniam.», «templum.»), um sinal trocado («est,» por «est.») e sinais que o OCR perdeu (dois-pontos em «confiteretur», «gloriam», «volebant», «secundo», «erexit»); a caixa de «judicium»; e «improbilitatem,» com vírgula, que muda uma decisão anterior (a nota antiga fica na nova). Um erro de impressão novo, «quam» por «quem» (jo09, seção 3, Evangelho), entrou na tabela D5 (agora 212 linhas) com a decisão de leitura correspondente, e o teste da tabela foi ajustado. O latim foi gerado de novo (`colacao_joao.py gerar`: 10.724 decisões, 0 dúvidas pendentes).

**O que se conferiu e fica.** Os sinais e formas de Parma que a tradução segue sem mudar o latim estão listados no diário oficial, em cada capítulo, sob «O que fica como Parma imprime». A ligação de jo03, seção 10, que cita «et de terra loquitur» com a Vulgata inteira, fica com «e» (G-39).

**Tabelas de João.** As formas de indicação deste ciclo foram postas na tabela de `TRADUCAO.md` (com a distinção de «ubi supra» e «ut supra»), e os termos e nomes fixados, no glossário de João (arquitriclino, hídrias, metretas, triclínio, agonoteta, matemáticos e fado, milagres, dinheiro e bronzes, persigna-se, penhor, sortilégio, piscina, Enon e os nomes de pessoa).

**Perguntas do tradutor (G).**

- jo03-G-01: aceita: Parma imprime «Rabbi. scimus», com ponto (vista na imagem); a tradução lê com vírgula (lição 4 do piloto).
- jo03-G-02: corrigida: Parma imprime «perfecte» (vista na imagem); latim corrigido (D6); «Deum verum» é predicativo: «que o cresse perfeitamente Deus verdadeiro» (R-jo03-02).
- jo03-G-03 a 05: aceitas.
- jo03-G-06: corrigida: Parma imprime «incarnatus ? alii», sem ponto (D6); a vírgula sai da tradução (R-jo03-05).
- jo03-G-07: aceita.
- jo03-G-08: corrigida: «Sobre o batismo dos párvulos», o título que a edição dá («de Bapt. par.») (R-jo03-07).
- jo03-G-09: aceita.
- jo03-G-10: aceita: Parma imprime «procedat ALCUINUS», sem ponto (vista na imagem).
- jo03-G-11: corrigida: «loquitur» é terceira pessoa: «aquilo que ele fala» (R-jo03-12).
- jo03-G-12 e 13: aceitas.
- jo03-G-14: corrigida: «quod alii credant» é relativo com subjuntivo, objeto de «respondet»: «responde o que outros creiam, se estes não creem, àquilo que lhe foi perguntado» (R-jo03-13 e R-jo03-31; o motivo de R-jo03-13 citava «ut» e foi corrigido na especificação).
- jo03-G-15 e 16: aceitas.
- jo03-G-17: corrigida: o relativo «qui» retoma a serpente, e a frase foi ordenada para mostrá-lo (R-jo03-17).
- jo03-G-18: corrigida: a vírgula sai também aqui; o lema segue o Evangelho (R-jo03-18).
- jo03-G-19 a 28: aceitas.
- jo03-G-29: corrigida: Parma imprime «Ænnon» no Evangelho e na citação de Beda, onde o OCR tinha lido «Ennon» (vista na imagem; D6 nos dois); o terceiro lugar («Aennon, hebraice aqua») já estava certo; a tradução dá «Enon» nos três (R-jo03-21).
- jo03-G-30 e 31: aceitas.
- jo03-G-32: corrigida: o sujeito é o Senhor, da frase anterior, e «solum» o restringe: «Não só ele, porém, foi batizado por ele» (R-jo03-23).
- jo03-G-33: corrigida: «eadem tibi audet»: «ousa as mesmas coisas que tu» (R-jo03-24).
- jo03-G-34: aceita: Parma imprime «Christus. sed», com ponto (vista na imagem).
- jo03-G-35: corrigida: «ele o Verbo» (R-jo03-26).
- jo03-G-36: aceita.
- jo03-G-37: «arrham» → «penhor», aceita; «praehonorare», corrigida: «convém honrá-lo mais do que a mim» (R-jo03-25).
- jo03-G-38: corrigida: Parma imprime «confite-/retur:», com dois-pontos (vista na imagem; D6); a tradução põe os dois-pontos (R-jo03-27).
- jo03-G-39: corrigida: Parma imprime assim (vista na imagem); o Evangelho fica como a edição o dá, e o «et» é «também»: «o que é da terra, também da terra fala» (R-jo03-28). A ligação da seção, que cita a Vulgata inteira, fica com «e».
- jo03-G-40 a 43: aceitas (41: o capítulo acaba em «irae», sem aspa e sem ponto, vista na imagem; a tradução fecha a frase).
- jo03-G-44: corrigida no latim: Parma imprime «autem ? Ipsum», sem ponto (D6); a tradução já dava «?».

- jo02-G-01: corrigida: o «?» vai com a citação, e saem os parênteses de fora: «no lugar citado, sobre o passo: Que há entre mim e ti, mulher?» (R-jo02-03 e R-jo02-25).
- jo02-G-02: aceita: o ponto de «praeconiis. Evangelistarum» é de Parma (vista na imagem); lê-se sem ele (lição 4).
- jo02-G-03: aceita.
- jo02-G-04: aceita: «matemáticos» e «fado» entram no glossário de João.
- jo02-G-05: corrigida: «quibus … credita est»: «a quem foi confiado» (R-jo02-05).
- jo02-G-06: aceita: «lectorum» é genitivo de «lectus», leito; não há dúvida.
- jo02-G-07: aceita: «virtutes» → «milagres»; «aestas» por «aetas» é erro de Parma da tabela D5.
- jo02-G-08: corrigida: «juvandos ibi» é gerundivo, objeto de «consolaturum», como «suscipientes» e «animam»: «e os que ali haviam de ser ajudados» (R-jo02-30); «animam quae illum Spiritu sancto concepit» fica à letra, sem acréscimo, como o tradutor fez.
- jo02-G-09 e 10: aceitas.
- jo02-G-11: aceita: «Neque non solum eos ejecit» é de Parma (vista na imagem).
- jo02-G-12: aceita: «illius temporis Quid», sem sinal em Parma (vista na imagem); a tradução põe o ponto.
- jo02-G-13: corrigida: «pondera» é plural: «os pesos do bronze como indignos de serem retidos» (R-jo02-13).
- jo02-G-14: aceita: «dinheiro» no Evangelho e «bronzes» em Orígenes.
- jo02-G-15: aceita: «eum» é objeto de «provocare», e «cessare» tem aqui o sentido de «fazer cessar», que o contexto pede («prohibere eum volentes»).
- jo02-G-16: corrigida no latim: Parma imprime «Quoniam scilicet», sem ponto (vista na imagem; D6).
- jo02-G-17: corrigida: as aspas trocadas são de Parma (vista na imagem) e ficam no mesmo lugar; «membra de membro» é «membros de membro» (R-jo02-17).
- jo02-G-18: corrigida: Parma imprime «At ille dicebat de templo» e «templum intelligitur», sem ponto (vista na imagem; D6 nos dois); a indicação passa a «Mas ele dizia do templo» (R-jo02-20).
- jo02-G-19: corrigida no latim: Parma imprime «qui» (vista na imagem; D6).
- jo02-G-20: corrigida: «anatoli», como a edição imprime (R-jo02-19).
- jo02-G-21: corrigida no latim: Parma imprime «unde» (vista na imagem; D6).
- jo02-G-22: corrigida: «signat se» é «persigna-se» (R-jo02-22).

- jo09-G-01: aceita: Parma não imprime ponto depois de «nasceretur», só um espaço largo (vista na imagem); a tradução põe o ponto.
- jo09-G-02: aceita: Parma imprime «ad natatoriae» (vista na imagem); a tradução segue o Evangelho da seção, «Vai, lava-te» (R-jo09-07).
- jo09-G-03 e 04: aceitas.
- jo09-G-05: corrigida no latim: Parma imprime «et» (vista na imagem; D6).
- jo09-G-06: aceita.
- jo09-G-07: corrigida no latim: Parma imprime «improbilitatem, alii», com vírgula (vista ampliada quatro vezes; D6); a nota da decisão anterior, da conferência com o Corpus Thomisticum, que dava ponto, fica na nota da nova; «improbilitatem» é a forma de Parma e fica.
- jo09-G-08: aceita.
- jo09-G-09: corrigida: Parma imprime «quam» (vista na imagem), e é erro de impressão: a leitura é «quem», como cita Crisóstomo na mesma seção. Entra na tabela D5 (`l377:1171:3269`, p. 365), com a decisão de leitura e a entrada na especificação.
- jo09-G-10: aceita: «aetatem habeo» já está na tabela D5; a tradução segue a leitura da tabela.
- jo09-G-11: corrigida: «forte» é adjetivo, e a nota (1) de Parma, ao pé da p. 368, dá a leitura de Nicolai, «Ita forte quid etc.»: «Tão forte coisa é a verdade, tão fraca é a mentira» (R-jo09-23).
- jo09-G-12: aceita.
- jo09-G-13: aceita: Parma não imprime sinal depois de «Jesus» e imprime «peccatum. Nunc» (vista na imagem); a tradução põe os dois-pontos.
- jo09-G-14: aceita: Parma imprime «sequebantur, erexit:» (vista na imagem).
- jo09-G-15: aceita.

**Lições.** Na seção «Lições do ciclo 2 de João (valem desde o ciclo 3)», acima.

### Revisão do ciclo 3, jo04 e jo05 — 2026-12-29

**Entrega.** O tradutor entregou o lote em 29/12/2026, com seis commits parciais (8c54d80, d731616, f8de5b8, 5655caa, 01bc072, a248157), um commit por capítulo (da9bfc3, 691b420) e o commit de entrega (f6a02fb), e parou como mandam as instruções. Só arquivos da oficina mudaram (os dois rascunhos, as duas especificações e o diário de trabalho).

**Verificações.** Na entrega: `medir-rascunho` com 169 e 143 blocos, 0 erros, e 0 e 1 aviso (jo05, seção 9, trecho 19: «Psal. 53», lido «33» pela tabela D5, examinado na especificação); `verificar-espec` com 0 problemas; `verificar-diario` com 0 citações fora dos textos; testes: 921 aprovados, 0 reprovados. As especificações trazem 116 e 101 dúvidas e 19 e 13 erros de Parma; as perguntas G são 39 e 40.

**Leitura.** Os dois capítulos lidos ao lado do latim, bloco a bloco, e as leituras duvidosas conferidas na imagem de Parma (archive.org, p. 302 a 325), ampliada. A tradução é completa e fiel na maior parte, e o tradutor perguntou quase tudo o que devia perguntar; não perguntou, entre outros, os números «infra 19» e «2 Corinth. 6» nem as fórmulas «circa med.» e «homil. ead.» com número. Os erros são, como nos ciclos anteriores, sobretudo de construção (termos mal ligados ao verbo, um ablativo absoluto, um partitivo, um «siquidem» lido como condicional); depois, a caixa de anjo, profeta, apóstolos, patriarca e evangelista, que o tradutor seguiu pelo latim, e não pelo critério de Marcos; os números das citações bíblicas que Parma imprime errados; e algumas fórmulas de lugar das indicações fora da tabela.

**Veredito: APROVADO PARA FECHAMENTO**, com 168 correções aplicadas pelo revisor (`aplicar-revisao`: `R-jo04-01` a `R-jo04-84`, `R-jo05-01` a `R-jo05-84`), das quais 47 de caixa (`R-jo04-48` a `R-jo04-83`, `R-jo05-68` a `R-jo05-78`), e as notas das dúvidas que citavam o latim antigo completadas na especificação. Os dois capítulos fechados pelo revisor: `portugues/jo04.txt` e `portugues/jo05.txt`, conferências em `revisao-traducao/` (0 erros; 2 e 3 avisos, todos de algarismos dos erros de impressão, examinados) e entradas no diário oficial (`DIARIO-DA-TRADUCAO.md`). Depois das correções, `verificar-diario` acusa 58 e 73 citações do diário de trabalho que já não estão no texto: é o esperado. Numa conferência das citações latinas dos motivos com o latim de trabalho, quatro motivos traziam o latim citado de memória (R-jo04-01; R-jo05-24, 40 e 60) e foram corrigidos na especificação antes do fecho; nenhum mudou a leitura.

**Correções do latim de trabalho (regra D6) e erros de Parma novos (D5).** 17 decisões de leitura em `revisao/decisoes.tsv` (7 em jo04, 10 em jo05), cada uma vista na imagem ampliada e listada no diário oficial com a página: letras lidas mal pelo OCR («co», «quaeri,», «perfectae», «Qvid», «jn», «ion»); sinais que Parma não imprime («?.» duas vezes, «!» duas vezes, o ponto de «sanaret.», o «?» de «Nisi?»); sinais que o OCR perdeu (os dois-pontos de «est» e de «judicabit», a aspa de abertura de «Dimittuntur»); a caixa de «Ideo»; e o número de uma indicação («hom. 58», que uma decisão anterior dava; a imagem mostra «38», e a nota da nova o diz). Sete erros de impressão novos entraram na tabela D5 (agora 219 linhas), com as decisões de leitura correspondentes: «Psal 82)» (83), «Gen. 59» (49), «lib. 85 Quaest.» (83), «Dicit ei Jesus» (eis), «magistrum» (magistram), «infra 19» (8) e «2 Corinth. 6» (5); as três primeiras e as duas últimas chaves já tinham decisão de leitura, e a nota foi posta ou completada. O teste da tabela foi ajustado. O latim foi gerado de novo (`colacao_joao.py gerar`: 10.742 decisões, 0 dúvidas pendentes).

**O que se conferiu e fica.** Os sinais e formas de Parma que a tradução segue sem mudar o latim estão listados no diário oficial, em cada capítulo, sob «O que fica como Parma imprime».

**Para o fecho da Etapa 2.** Duas uniformizações ficam para o fecho, como em Marcos, porque tocam capítulos já aprovados: a caixa de «Apóstolos», «Profetas» e «Evangelista» que a busca ainda acha com maiúscula fora das exceções em jo01, jo02, jo03 e jo09; e o «Quoniam» que abre fala, que jo03 traduz «Que» (R-jo03-11) e este ciclo não traduz.

**Tabelas de João.** As formas de indicação deste ciclo foram postas na tabela de `TRADUCAO.md` («in cap. cujus text. est X», «circa med.», «a med.», «de Synodis», «in sermone contra Arianos», «ad Seleucianum», «homil. N in Evang.», e «lib. 85 Quaest.» como erro de impressão), e os termos fixados, no glossário (claridade, também no Evangelho; chefe da sinagoga; oficial régio; a caixa pelo critério de Marcos).

**Perguntas do tradutor (G).**

- jo04-G-01 a 06: aceitas (05: a indicação dentro do texto é sinal da fonte e fica no lugar, como em jo01).
- jo04-G-07: corrigida: Parma imprime assim, sem outro verbo (vista na imagem; Vivès igual); «eum» vai com «sermonem»: «a palavra que de Cristo recebeu» (R-jo04-03).
- jo04-G-08: corrigida no latim: Parma imprime «vivam ? Augustinus», sem ponto (vista na imagem; D6); «tens a água viva?» (R-jo04-07).
- jo04-G-09: corrigida no latim: Parma imprime «in eo» (vista na imagem; D6); a tradução já lia «nele».
- jo04-G-10 e 11: aceitas.
- jo04-G-12: corrigida: erro de impressão (D5), vista na imagem: «Sl 83» (R-jo04-21).
- jo04-G-13: corrigida: «a Christo» com «dicitur» é «por Cristo» (Mt 5,35): «cidade que Cristo diz ser do excelso Príncipe» (R-jo04-17).
- jo04-G-14: corrigida: a alternativa: «os judeus, ó mulher, têm mais abundantemente do que vós» (R-jo04-15).
- jo04-G-15: corrigida: «mas aquilo mesmo que há entre nós teve dos judeus o princípio da oração» (R-jo04-13).
- jo04-G-16: corrigida: Parma imprime «filium», com minúscula: «é contado ao Pai como filho» (R-jo04-18).
- jo04-G-17: corrigida: erro de impressão (D5), vista na imagem: «Gn 49» (R-jo04-22).
- jo04-G-18: corrigida: erro de impressão (D5), vista na imagem (mais acima Parma imprime «lib. 83 quaest.»): «Oitenta e três questões (questão 64)» (R-jo04-23).
- jo04-G-19: corrigida no latim: Parma imprime «quaeris» (vista na imagem; D6); a tradução já lia «procuras».
- jo04-G-20 a 23: aceitas.
- jo04-G-24: corrigida: «no capítulo cujo texto é: Acaso não dizeis vós?», com os dois-pontos (R-jo04-30; tabela).
- jo04-G-25: aceita.
- jo04-G-26: corrigida: «anjos», com minúscula, e a mesma regra em todo o lote (R-jo04-48 a 83, R-jo05-68 a 78).
- jo04-G-27: corrigida: a alternativa: «senão elevando-os a Jesus» (R-jo04-31).
- jo04-G-28 e 29: aceitas.
- jo04-G-30: corrigida: erro de impressão (D5), vista na imagem (Vivès igual): «repeliram a mestra» (R-jo04-34).
- jo04-G-31: «Et quidem. venerunt»: aceita; «dixerunt!»: corrigida no latim: Parma imprime «non dixerunt hi», sem «!» (vista na imagem; D6) (R-jo04-35).
- jo04-G-32: aceita.
- jo04-G-33: aceita: Parma imprime «patria» (vista na imagem).
- jo04-G-34: aceita.
- jo04-G-35: corrigida no latim: Parma imprime «et sanaret Filium ejus:», sem ponto (vista na imagem; D6): «e curasse seu filho» (R-jo04-38).
- jo04-G-36: aceita.
- jo04-G-37: «Nisi?»: corrigida no latim: Parma imprime «Nisi signa», sem sinal (vista na imagem; D6); a tradução já não tinha o sinal. «factum. erga»: o sinal é duvidoso na imagem (mancha à meia altura) e fica no latim; a tradução lê sem sinal.
- jo04-G-38: corrigida: «Aqui se rebate a soberba de nós, que nos homens veneramos» (R-jo04-42).
- jo04-G-39: corrigida no latim: Parma imprime «perfecte» (vista na imagem; D6), como em jo03: «embora não conhecesse perfeitamente a sua dignidade» (R-jo04-39).
- jo05-G-01: aceita.
- jo05-G-02: corrigida: sem verbo, como o latim: «“Nós, teu povo, e ovelhas do teu rebanho.”» (R-jo05-01).
- jo05-G-03 a 05: aceitas.
- jo05-G-06: corrigida no latim: Parma imprime a aspa de abertura, «« Dimittuntur» (vista na imagem; D6); a tradução abre as aspas (R-jo05-03).
- jo05-G-07: aceita.
- jo05-G-08: corrigida: Parma imprime «saeculorum? (5).» (vista na imagem): o ponto fecha a chamada da nota 5, que sai do texto; «séculos?» (R-jo05-04).
- jo05-G-09: aceita.
- jo05-G-10: aceita: Parma imprime a indicação sem o número do livro (vista na imagem).
- jo05-G-11: corrigida: com a caixa de Parma (tabela): «o Deus unigênito» onde Parma imprime «unigenitus» (seção 3, trecho 13; R-jo05-18); fica «O Deus Unigênito» onde Parma imprime «Unigenitus» (seção 9, trecho 11).
- jo05-G-12 a 15: aceitas.
- jo05-G-16: corrigida: a alternativa, com o plural: «nos encha, tornados capazes» (R-jo05-22).
- jo05-G-17: aceita: o latim de trabalho traz «Si noluit invidit»; a tradução está certa.
- jo05-G-18: aceita.
- jo05-G-19: aceita: Parma imprime as duas aspas sem fecho (vista na imagem).
- jo05-G-20: aceita.
- jo05-G-21: aceita: Parma não imprime sinal depois de «mortem» (vista na imagem); o ponto do português fica.
- jo05-G-22: aceita: «Sobre os Sínodos (def. 6)» entra na tabela.
- jo05-G-23: corrigida: «circa princ.» é «perto do início» (tabela): «Sobre os Sínodos (perto do início, no lugar citado)» (R-jo05-82).
- jo05-G-24: corrigida: «chefe da sinagoga», como em Marcos (R-jo05-36).
- jo05-G-25: corrigida: «como aos ouvintes parecia, com efeito, que isto obstava às coisas que se diziam» (R-jo05-46).
- jo05-G-26: corrigida no latim: Parma imprime «est: nam» (vista na imagem; D6) (R-jo05-43).
- jo05-G-27: corrigida: Parma imprime «actus» (vista na imagem), como as três leituras; não há erro de impressão: «reum agere» é acusar: «aquele que falsamente foi acusado como réu» (R-jo05-48).
- jo05-G-28: corrigida no latim: Parma imprime «non judicabit: nonne» (vista na imagem; D6) (R-jo05-51).
- jo05-G-29: corrigida no latim: Parma imprime «hom. 38 )» (vista na imagem ampliada; D6); a decisão anterior desta chave dava «58» (R-jo05-50).
- jo05-G-30: aceita.
- jo05-G-31: corrigida: o «Quoniam» que abre a fala não se traduz: «replicar-lhe: Não te cremos» (R-jo05-53).
- jo05-G-32: corrigida: pela mesma regra: «como dizes: Sei que é verdadeiro» (R-jo05-56).
- jo05-G-33: aceita.
- jo05-G-34: corrigida: «Quid … calumniae» é partitivo: «Que calúnia se introduz hoje» (R-jo05-60).
- jo05-G-35 e 36: aceitas.
- jo05-G-37: corrigida: «claritas» é «claridade» (jo01), também no Evangelho, e o lema dos trechos 1 e 2 segue o Evangelho: «Não recebo claridade dos homens» (R-jo05-79).
- jo05-G-38: aceita.
- jo05-G-39: corrigida: Parma imprime «nisi boni fuerimus, peristis (1)?» (vista na imagem), e a sua nota 1 traz a mesma leitura: «se nós não formos bons, vós perecestes?» (R-jo05-63).
- jo05-G-40: corrigida: Parma imprime «Deus»; «audietis» é futuro: «Deus vos suscitará um profeta dentre os vossos irmãos: ouvi-lo-eis como a mim mesmo» (R-jo05-67).

### Revisão do ciclo 4, jo07 e jo12 — 2026-12-29

**Entrega.** O tradutor entregou o lote em 29/12/2026, com cinco commits parciais (fba562a, 9e968de, d6fbe9c, a4fc33e, 413b678), um commit por capítulo (7a1ea5f, 4c8e83e) e o commit de entrega (5e940d3), e parou como mandam as instruções. Só arquivos da oficina mudaram (os dois rascunhos, as duas especificações e o diário de trabalho).

**Verificações.** Na entrega: `medir-rascunho` com 151 e 132 blocos, 0 erros e 1 aviso em cada capítulo, examinado na especificação; `verificar-espec` com 0 problemas; `verificar-diario` com 0 citações fora dos textos; testes: 923 aprovados, 0 reprovados. As especificações trazem 85 e 70 dúvidas e 17 e 11 erros de Parma; as perguntas G são 44 e 48.

**Leitura.** Os dois capítulos lidos ao lado do latim, bloco a bloco, e as leituras duvidosas conferidas na imagem de Parma (archive.org, p. 341 a 350 e 386 a 394), ampliada. A tradução é completa e fiel na maior parte, e as perguntas G foram boas: das 24 leituras do latim corrigidas pela imagem, 22 estavam nelas. Os erros são, como nos ciclos anteriores, sobretudo de construção (sujeito e objeto trocados, um sujeito de infinitivo, ablativos absolutos, uma negação que faltou); depois, os números das indicações e das citações que Parma imprime errados e que não foram perguntados; a forma «acima, N» e «adiante, N» em lugar de «acima em N» e «abaixo em N»; e algumas palavras portuguesas que enganam («dominical», «prevenida», «comemorar»).

**Veredito: APROVADO PARA FECHAMENTO**, com 73 correções aplicadas pelo revisor (`aplicar-revisao`: `R-jo07-01` a `R-jo07-36`, `R-jo12-01` a `R-jo12-37`) e as notas das dúvidas que citavam o latim antigo completadas na especificação. Os dois capítulos fechados pelo revisor: `portugues/jo07.txt` e `portugues/jo12.txt`, conferências em `revisao-traducao/` (0 erros; 2 e 3 avisos examinados: um de frases e um de palavra latina, já examinados pelo tradutor, e três de algarismos dos erros de impressão) e entradas no diário oficial (`DIARIO-DA-TRADUCAO.md`). Depois das correções, `verificar-diario` acusa 41 citações do diário de trabalho em cada capítulo que já não estão no texto: é o esperado. Antes de aplicar, as citações latinas dos motivos foram conferidas com o latim de trabalho: catorze, todas de jo12, estavam de memória e foram corrigidas, e duas correções anotadas caíram, porque a tradução já estava certa (jo12, seção 4, trecho 12, «Ad aliud enim instat vox Patris», e seção 5, trecho 6, «Hic dicit tempus totum praesentis vitae»). Outras três correções anotadas na leitura caíram ao conferir com a tabela D5: a tradução já seguia a leitura certa (jo07, seção 7, trecho 18, «clarificatio»; jo12, seção 1, trecho 20, «quidem»; jo12, seção 3, trecho 13, «Si quis mihi ministrat»).

**Correções do latim de trabalho (regra D6) e erros de Parma novos (D5).** 35 decisões de leitura em `revisao/decisoes.tsv`, cada uma vista na imagem ampliada e listada no diário oficial com a página. Leituras do OCR e sinais que Parma não imprime: «Seducit?», «interficere?.», «nesciat!?», «pistici?,», «palmarum. etc.», «(, tract.», «multam … affert,», «caedit», «ausus,», «sunt,», «Alii.», «datum, quia?»; sinais que o texto votado perdeu: os dois-pontos de «revelavit», «patribus», «gerebat», «sequitur», «interficerent», «existenti» e «terribilis», o «?» de «interficere ? Ei», o ponto de «eum. Quem»; uma palavra perdida: «propter pharisaeos», que o OCR juntou numa só; e as chamadas de nota dos editores «1» e «(2)», tiradas do texto como as outras (a decisão anterior da chave de «(2)» a mantinha, e a nota da nova o diz). Oito erros de impressão novos entraram na tabela D5 (agora 227 linhas): os tratados «27» (28), «33» (30), «80» (50) e «62» (52); «Prov. 3» (5), «Roman. 2» (1) e «2 Corinth. 7» (5); e uma omissão que a própria Parma reconhece: em jo07, seção 2, trecho 3, Parma imprime «Non autem dixit. In occulto, ut ostendat», e a sua nota 1 da p. 343 diz que Nicolai acrescenta, muito bem, «sed, quasi in occulto», palavras que talvez os tipógrafos tivessem omitido por descuido; a tradução segue a leitura completa (R-jo07-06). Cinco dessas chaves já tinham decisão de leitura, e a nota antiga ficou na nova. Os testes da tabela foram ajustados (227 linhas; 10 omissões e repetições). O latim foi gerado de novo (`colacao_joao.py gerar`: 10.770 decisões, 0 dúvidas pendentes).

**O que se conferiu e fica.** Os sinais e formas de Parma que a tradução segue sem mudar o latim estão listados no diário oficial, em cada capítulo, sob «O que fica como Parma imprime». Duas limitações: em jo12, seção 1, trecho 7, a indicação «cap. 89» do livro 2 da Harmonia dos evangelistas fica como Parma imprime, embora o livro 2 tenha 80 capítulos e o trecho seguinte de Agostinho, sobre a mesma unção, traga «cap. 79»: o número certo não foi confirmado; e em jo07, seção 6, trecho 17, «seipsos; Quis» não foi conferido na imagem (o recorte saiu cortado) e fica como está.

**Para o fecho da Etapa 2.** Um deslize da revisão do ciclo 3: jo04 (seção da linha 491) e jo05 (linhas 12 e 119) trazem «Sobre a concórdia dos Evangelistas», e a tabela de Marcos dá «Harmonia dos evangelistas» para «de cons. Evang.», como em jo00, jo01, jo02 e jo12. Fica para o fecho, com as outras uniformizações, porque toca capítulos já aprovados; o exemplo da lição do ciclo 3, que dava a forma errada, foi corrigido acima.

**Plano.** A pedido do responsável, os ciclos 5 a 9 passaram a três ciclos maiores (5 a 7); o plano original fica registrado no «Plano dos lotes».

**Tabelas de João.** As formas de indicação deste ciclo foram postas na tabela de `TRADUCAO.md` («tract. ut supra», «tract. cit.», «in Prologo Genes.»), e os termos fixados, no glossário (clarificar e clarificação; escenopégia; ministro e ministros; «quia» que abre fala; descendência; «dominicus»).

**Perguntas do tradutor (G).**

- jo07-G-01: aceita: «escenopégia» (o trecho 6 explica a palavra); entra no glossário.
- jo07-G-02: aceita: Parma imprime «in eum Dicit», sem sinal (vista na imagem); o ponto do português fica.
- jo07-G-03: aceita: Parma e Vivès imprimem assim, sem o termo grego; a tradução fica.
- jo07-G-04: aceita.
- jo07-G-05: aceita: Parma imprime o ponto e vírgula (vista na imagem).
- jo07-G-06: aceita: Parma imprime «in occulto Judaei», sem sinal (vista na imagem); o ponto do português fica. No trecho 3 da mesma seção há uma omissão de Parma, que a sua nota reconhece: «Em oculto, mas: Como que em oculto» (D5; R-jo07-06).
- jo07-G-07: aceita.
- jo07-G-08: corrigida no latim: Parma imprime «Seducit turbas:», sem «?» (vista na imagem; D6) (R-jo07-08).
- jo07-G-09: corrigida: a ordem: «da multidão, a saber, aquela pela qual se dizia que ele era bom» (R-jo07-07).
- jo07-G-10: aceita: depois de «medium» a imagem mostra um ponto alto, duvidoso, que fica no latim; a vírgula do português fica. «traditione» já está na tabela D5 («tardatione»), e a tradução lê «tardança».
- jo07-G-11: aceita.
- jo07-G-12: corrigida: «causa» com genitivo: «era por causa do exemplo; isto, por causa do poder» (R-jo07-09).
- jo07-G-13: aceita: Parma imprime «quaestio Quae», sem sinal (vista na imagem); o ponto do português fica.
- jo07-G-14 e 15: aceitas.
- jo07-G-16: aceita: Parma imprime «interficere ? Ei» (vista na imagem); o «?» que o texto votado tinha perdido foi reposto no latim (D6), e o acréscimo do tradutor está certo.
- jo07-G-17: aceita.
- jo07-G-18: aceita: Parma imprime «patribus: Abraham» (vista na imagem; os dois-pontos foram repostos no latim, D6); o ponto do português fica.
- jo07-G-19: aceita.
- jo07-G-20: corrigida no latim: Parma imprime «interficere ? Ecce», sem ponto (vista na imagem; D6) (R-jo07-14).
- jo07-G-21: aceita.
- jo07-G-22: aceita: Parma imprime «unde sequitur. Clamabat», com ponto (vista na imagem), e «gerebat: secundum», com os dois-pontos que o texto votado tinha perdido (D6); a pontuação do português fica.
- jo07-G-23: aceita.
- jo07-G-24: aceita: Parma imprime «esse Ubique», sem sinal (vista na imagem).
- jo07-G-25: «eum. idcirco»: Parma imprime o ponto (vista na imagem), que fica no latim; a tradução não o passa. «nesciat!?»: corrigida no latim: Parma imprime «non nesciat?» (vista na imagem; D6) (R-jo07-18).
- jo07-G-26: corrigida no latim: Parma imprime «sequitur: Quaerebant» (vista na imagem; D6); a tradução já tinha os dois-pontos.
- jo07-G-27: aceita: «ministros»; entra no glossário.
- jo07-G-28: aceita: Parma imprime «in eum Turba», sem sinal (vista na imagem).
- jo07-G-29: corrigida: a alternativa: «Disse que ia para lá, de onde nunca se afastou» (R-jo07-21).
- jo07-G-30: aceita.
- jo07-G-31: corrigida: «Para onde eu vou, a respeito do seio do Pai» (R-jo07-23).
- jo07-G-32: corrigida: «fazer uma pausa» (R-jo07-25); o «:» do fim do bloco fica.
- jo07-G-33: a indicação: aceita, entra na tabela. O número: erro de impressão (D5), vista na imagem: «Pr 5» (R-jo07-26). Quando o número não combina com o texto citado, a tradução põe a pergunta e espera; não copia o número.
- jo07-G-34: corrigida: a alternativa: «Bebido, porém, este líquido, revive a consciência purificada, e, sorvendo, terá uma fonte» (R-jo07-27).
- jo07-G-35: corrigida no latim: Parma imprime «in eum. Quem» (vista na imagem; D6), no trecho 12; o ponto do português fica.
- jo07-G-36: aceita: clarificar e clarificação, como claridade; «glorificare» é «glorificar»; entra no glossário.
- jo07-G-37: corrigida: a alternativa: «Chama glória de Cristo à cruz» (R-jo07-28).
- jo07-G-38: aceita.
- jo07-G-39: corrigida no latim: Parma imprime «Alii, scilicet» (vista na imagem; D6); «populus» já pela tabela D5.
- jo07-G-40: corrigida: a alternativa: «a beber espiritualmente aquela sede» (R-jo07-31).
- jo07-G-41: aceita.
- jo07-G-42: Parma imprime «sunt capti,», sem vírgula depois de «sunt» (vista na imagem; D6); as outras vírgulas são de Parma e ficam no latim; a tradução sem elas fica.
- jo07-G-43: aceita: Parma imprime «ut non videant» (vista na imagem), e fica; a tradução segue o latim. A indicação do trecho 17 passa a «abaixo em 9» (R-jo07-34).
- jo07-G-44: aceita: a indicação dentro do texto fica no lugar e à letra.
- jo12-G-01: aceita.
- jo12-G-02: corrigida: o «1» é a chamada da nota dos editores; sai do latim (D6) e da tradução (R-jo12-03).
- jo12-G-03: aceita.
- jo12-G-04: corrigida no latim: Parma imprime «Vel pistici, idest», sem «?» (vista na imagem; D6) (R-jo12-05).
- jo12-G-05 e 06: aceitas.
- jo12-G-07: aceita a ligação; «praeventa» passa a «antecipada» (R-jo12-08).
- jo12-G-08: aceita.
- jo12-G-09: Parma imprime «interficerent: unde» (vista na imagem; D6); o ponto e vírgula do português fica.
- jo12-G-10: corrigida: erro de impressão (D5), vista na imagem: «Rm 1» (R-jo12-10).
- jo12-G-11: corrigida no latim: Parma imprime «palmarum etc.», sem ponto (vista na imagem; D6) (R-jo12-11).
- jo12-G-12: corrigida: como em Marcos: «É, porém, composta de uma palavra corrompida e de outra íntegra» (R-jo12-12).
- jo12-G-13: corrigida: o «(2)» é a chamada da nota dos editores; sai do latim (D6) e da tradução (R-jo12-16).
- jo12-G-14: corrigida no latim: Parma imprime «( tract. 51 )», sem vírgula (vista na imagem; D6); a tradução já estava certa.
- jo12-G-15: aceita.
- jo12-G-16: corrigida no latim: Parma imprime «multum fructum affert. Qui» (vista na imagem; D6) (R-jo12-17).
- jo12-G-17: aceita.
- jo12-G-18: Parma imprime «existenti: audiverat» (vista na imagem; D6); a tradução fica.
- jo12-G-19: aceita.
- jo12-G-20: corrigida no latim: Parma imprime «cedit» (vista na imagem; D6); a tradução já lia «cede».
- jo12-G-21: corrigida: a alternativa: «Mas vê que não te sobrevenha o querer matar-te a ti mesmo» (R-jo12-22). O ponto de «tibi.» não foi conferido na imagem; fica no latim, e a tradução não o passa.
- jo12-G-22: corrigida: «e acerca do seguimento pelas obras» (R-jo12-23).
- jo12-G-23 a 25: aceitas.
- jo12-G-26: Parma imprime «terribilis: proponitur» (vista na imagem; D6); a tradução fica.
- jo12-G-27: aceita.
- jo12-G-28: «scilicet.»: Parma imprime o ponto (vista na imagem); a vírgula do português fica. «Quia» é causal: «Porque o diabo é lançado fora» (R-jo12-28). E «2Cor 5», erro de impressão (D5) (R-jo12-29).
- jo12-G-29: aceita: Parma imprime «dicat. Qualiter» (vista na imagem); os dois-pontos do português ficam.
- jo12-G-30 a 33: aceitas.
- jo12-G-34: aceitas as duas formas; entram na tabela.
- jo12-G-35 a 37: aceitas.
- jo12-G-38: aceita: Parma imprime «sanem eos Haec», sem sinal (vista na imagem).
- jo12-G-39: corrigida no latim: Parma imprime «propter pharisaeos» (vista na imagem; D6): «mas por causa dos fariseus não confessavam» (R-jo12-32). Faltou a palavra no latim de trabalho; a pergunta estava certa.
- jo12-G-40: aceita: Parma imprime esta ordem (vista na imagem), como Vivès.
- jo12-G-41: aceita.
- jo12-G-42: aceita: Parma imprime «eorum. voluntatem» (vista na imagem); a tradução não passa o ponto.
- jo12-G-43: aceita: «Deum» é a leitura do comentador, em Parma e em Vivès, e fica.
- jo12-G-44 e 45: aceitas.
- jo12-G-46: aceita: Parma imprime «nomine Lucem», sem sinal (vista na imagem).
- jo12-G-47: aceita: Parma imprime «Filius. quia» (vista na imagem); a vírgula do português fica.
- jo12-G-48: corrigida no latim: Parma imprime «datum. quia», sem «?» (vista na imagem; D6) (R-jo12-37).
