# Diário de trabalho do tradutor (oficina de tradução, Etapa 2)

Este arquivo é do **tradutor**. Ele só acrescenta, nunca apaga nem reescreve o
que já foi entregue: as correções pedidas pelo revisor entram na seção
«Resposta à revisão» do sermão, e o histórico fica inteiro.

O formato de cada seção está em `INSTRUCOES-SONNET.md`, seção 8, e as
respostas à revisão seguem a seção 9. A próxima tarefa e as revisões ficam
em `revisaoopus.md`.

Este diário é de trabalho. O diário oficial, `../DIARIO-DA-TRADUCAO.md`,
recebe a entrada de cada sermão depois que o revisor o aprova. As escolhas
descritas aqui são do próprio projeto (tradução feita com inteligência
artificial e relida ao lado do francês) e não substituem uma revisão humana
independente.

<!-- O tradutor acrescenta abaixo uma seção «## vNN — título (ciclo N)» por sermão. -->

## v27 — Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas (ciclo 1)

### A. Ficha

- Sermão v27, tomo 2, ordem 5 no tomo; tarefa 2-10 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v27.txt`. Especificação: `oficina/especificacoes/v27.json`.
- Tamanho (ferramenta, só parágrafos): 19 parágrafos; francês 5466 palavras, português 5192 (razão 0,95; por parágrafo entre 0,87 e 1,01). 37 «M.F.» no francês, 37 «meus irmãos» no português, em cada parágrafo.
- Notas: 10. Da transcrição de 1893 (fonte interna transcricao-1893): notas 1, 5, 6, 8, 9. Da edição de 1883: notas 2, 3, 4, 7, 10. Do projeto: nenhuma.
- Cabeçalho: sem linha de ocasião; duas linhas de título (a primeira em maiúsculas, a segunda em maiúscula e minúsculas), como o francês.
- Plano do sermão: §1 introdução; I. (§2–§8) a abstinência e as quatro razões das Quatro Têmporas; II. (§9–§13) as procissões e a disposição de quem assiste; III. (§11) as procissões como imagem do caminho do céu (o numeral «III.» abre o §11); §14–§16 história de São Marcos e das Rogações; §17–§19 exortação e exemplos dos santos.
- Exemplos e nomes próprios: Davi, Adão, judeus em Babilônia, Josué em Jericó, Viena do Delfinado (492), São Mamerto, São Gregório Magno (590), Santo Hilarião, Santo Arsênio, São Clemente, Santa Felicidade e seus sete filhos (o prefeito Públio, o imperador Antonino, Januário, Félix).
- Parênteses de 1883 nos parágrafos: 23 (ver o log); nenhum parêntese aberto e não fechado.
- Contagens que o revisor pediu: «M.F.» 37; «Hélas» 14 no total (11 com maiúscula e 3 em «Mais, hélas !» / «mais, hélas !» de §4, §17 e §18); «Eh bien» 3 (§13 em minúscula depois de «Se não sabeis ler,», §18, §19). Os números do revisor (11 e 2) cobrem só as formas com maiúscula inicial.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v27-cab-01 | estrutura | FR: «SUR LES ROGATIONS, LES PROCESSIONS, / L'Abstinence et les Quatre-Temps» | PT: «SOBRE AS ROGAÇÕES, AS PROCISSÕES, / A Abstinência e as Quatro Têmporas» | duas linhas, sem linha de ocasião, como o francês; a segunda linha começa com maiúscula como «L'Abstinence» | precedente: v26 (cabeçalho copiado de lá, conferido no arquivo) | confiança: alta
- v27-cab-02 | vocabulário | FR: «Rogations» | PT: «Rogações» | tradução corrente em português para o termo litúrgico; «Rogações» não aparece em nenhum sermão já traduzido (conferido: grep Rogations em frances/ e Rogações em portugues/ → nenhuma linha antes de v27) | precedente: nenhum; limitação registrada | confiança: média
- v27-cab-03 | vocabulário | FR: «Quatre-Temps» | PT: «Quatro Têmporas» | precedente: v16 (conferido: grep Quatre-Temps → v16 FR:25 / PT:26 «Quatro Têmporas») | confiança: alta
- v27-cab-04 | vocabulário | FR: «Processions», «Abstinence» | PT: «Procissões», «Abstinência» | termos comuns; o grep de «procissões» e «abstinência» em portugues/ confirma o emprego em v08 («transgredir as leis da abstinência e do jejum», FR:35 / PT:36) | confiança: alta
- v27-epi-01 | latim | FR: «Surrexit David et abiit et universus populus, ut adducerent arcam Domini.» | PT: a mesma linha, idêntica | o latim não se toca; a ferramenta confere a identidade | precedente: todos os sermões anteriores | confiança: alta
- v27-epi-02 | vocabulário | FR: «David s'en alla, accompagné de tout son peuple, pour amener l'arche du Seigneur.» | PT: «Davi partiu, acompanhado de todo o seu povo, para trazer a arca do Senhor.» | «Davi» (v05, v06); «s'en alla» → «partiu»; «amener» → «trazer» (leva-se a arca de um lugar a outro, e o §1 diz «transportando», o §15 de v27 não repete) | precedente: «Davi» v05, v06 (conferido) | confiança: alta
- v27-epi-03 | referência | FR: «(II Liv. des Rois, VI, 2).» | PT: «(2Rs 6,2)» | a linha de referência traz só o parêntese (a ferramenta exige); o ponto final fora do parêntese cai, como em v26. Forma brasileira de «2 Reis 6,2»; segue a numeração da Vulgata (Reis) que as Escolhas gerais mantêm para o livro; a correspondência com «2 Samuel» das Bíblias de hoje (o versículo 6,2 de 2 Samuel) não foi conferida contra texto bíblico; registrada como limitação | precedente: «Js 10.» em v10 (FR:86 / PT:87, conferido) para a forma abreviada | confiança: média

#### §1

- v27-§1-01 | tratamento | FR: «Pouvons-nous, M.F., trouver» | PT: «Podemos, meus irmãos, encontrar» | M.F. → «meus irmãos»; interrogação direta sem ponto de interrogação no fim, como a edição (a frase termina em «Jérusalem.») | precedente: Escolhas gerais; ver erro da edição abaixo | confiança: alta
- v27-§1-02 | erro da edição | FR: «Jérusalem.» depois de pergunta | PT: «em Jerusalém.» | a edição fecha com ponto uma pergunta («Podemos… encontrar… ?»); mantive o ponto, como a edição dá (o francês não se emenda; a pontuação portuguesa segue o francês) | precedente: regra «como a edição dá» (INSTRUCOES §5) | confiança: média
- v27-§1-03 | vocabulário | FR: «prêtres», «lévites» | PT: «sacerdotes», «levitas» | no Antigo Testamento o «prêtre» é «sacerdote»; «padre» fica para os da Igreja (ver §8, §10, §13); «levitas» sem precedente (grep Lévites → nenhuma linha) | precedente: «sacerdote» em v08/v09 para o sacerdócio do Novo Testamento e v22 «sacerdote idólatra» (conferido) | confiança: média
- v27-§1-04 | vírgula | FR: «les lévites, qui étaient eux-mêmes suivis» e «les lévites, exerçaient» | PT: «os levitas, que eram eles mesmos seguidos» / «Os sacerdotes e os levitas exerciam» | sai a vírgula entre sujeito e verbo (INSTRUCOES §6); a vírgula antes de «que» (relativa explicativa) fica | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§1-05 | vocabulário | FR: «étendard» | PT: «estandarte» | precedente: v05 (conferido: grep étendard → linha 55 → «estandarte») | confiança: alta
- v27-§1-06 | vocabulário | FR: «peuple Juif» | PT: «povo judeu» | minúscula do adjetivo gentílico em português | precedente: v22 «os judeus» (conferido) | confiança: alta
- v27-§1-07 | vocabulário | FR: «pieux concours» | PT: «piedoso concurso» | «concours» no sentido de afluência de gente; «concurso» tem o mesmo sentido vivo em português clássico; alternativa «afluência» | precedente: nenhum | confiança: média
- v27-§1-08 | vocabulário | FR: «bannières» | PT: «bandeiras» | termo corrente para as insígnias levadas em procissão; alternativa «estandartes» já usada na frase anterior (para os da tribo), e por isso evitada | precedente: nenhum (grep bannières → sem linha em portugues/) | confiança: média
- v27-§1-09 | parêntese | FR: «(d'armée)» | PT: «(de exército)» | palavra acrescentada por 1883 (o autor diz «un petit corps redoutable…»); o parêntese envolve o «de exército» correspondente | precedente: v26 «(a) devoção» (conferido: Parênteses de 1883) | confiança: alta
- v27-§1-10 | sintaxe | FR: «et nous préserver» | PT: «e, ao mesmo tempo, nos preserve de cometer novos» | a edição omite «de»; traduzo pelo sentido | precedente: nenhum | confiança: média
- v27-§1-11 | erro da edição | FR: «II est donc de votre intérêt d'écouter bien cette instruction» | PT: «É, pois, do vosso interesse escutar bem esta instrução» | «II» por «Il» na edição; lido pelo sentido, registrado | precedente: INSTRUCOES §5 | confiança: alta
- v27-§1-12 | vírgula | FR: «Il est donc» | PT: «É, pois,» | «donc» no meio entre vírgulas, «pois» posposto entre vírgulas | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v27-§1-13 | sintaxe | FR: «c'est-à-dire» | PT: «isto é,» | forma fixa do projeto | precedente: Escolhas gerais (grep específico não feito) | confiança: alta

#### §2

- v27-§2-01 | estrutura | FR: «I. – Je vous dirai d'abord» | PT: «I. – Dir-vos-ei primeiro» | numeral romano e travessão conservados; «je vous dirai» → futuro com mesóclise, pronome «vós» | precedente: v05 (conferido: grep «Je vous dirai» → «Dir-vos-ei») | confiança: alta
- v27-§2-02 | vocabulário | FR: «le bon Dieu» | PT: «o bom Deus» | Escolhas gerais | precedente: todos | confiança: alta
- v27-§2-03 | sintaxe | FR: «Si Adam avait été fidèle…» | PT: «Se Adão tivesse sido fiel…, não teríamos necessidade de que a Igreja nos impusesse» | imperfeito do subjuntivo | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§2-04 | sintaxe | FR: «Puisque, M.F., nous avons tant de fautes à expier» | PT: «Visto que, meus irmãos, temos tantas faltas a expiar» | «puisque» antecipada → «Visto que» | precedente: v19 §15, v23 §2, v23 §7 (conferido) | confiança: alta
- v27-§2-05 | vocabulário | FR: «chair» | PT: «carne» | «chair» como a parte inferior do homem, «carne», sem ambiguidade | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§2-07 | nota | chamada [^2] na última frase | mesma posição | a ferramenta confere | confiança: alta

#### §3

- v27-§3-01 | vocabulário | FR: «vues particulières» | PT: «desígnios particulares» | «vues» no sentido de propósito; «desígnios» (ver §16: «desígnios» igual) | precedente: nenhum exato; v11 «projetos» não confere | confiança: média
- v27-§3-02 | vocabulário | FR: «veilles de grandes fêtes» | PT: «vésperas de grandes festas» | não «serões»; «veilles» aqui são vésperas (vigílias do calendário) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§3-03 | sintaxe | FR: «puisque ce sont nos péchés» | PT: «; pois são os nossos pecados que pregaram Jesus Cristo na cruz?» | «puisque» posposta → «pois», com ponto e vírgula antes mantido; «a attaché à la croix» → «pregaram na cruz» (o verbo «attacher» ali é crucificar) | precedente: v07 (FR:44 / PT:45, conferido) | confiança: alta
- v27-§3-04 | sintaxe | FR: «il n'y a que ceux… qui» | PT: «só aqueles que verdadeiramente não o podem estão dela isentos» | mudei na segunda leitura a ordem; precedente «il n'y a que» → «só» | precedente: v05 §13 (conferido) | confiança: alta
- v27-§3-05 | citação | FR: «“ Vendredi chair ne mangeras ni le samedi mêmement. ”» | PT: «“Sexta-feira carne não comerás nem no sábado igualmente.”» | verso do catecismo traduzido com a ordem do original; «mêmement» → «igualmente» (alternativa «outrossim»); sem vírgula antes de «nem» | precedente: nenhum | confiança: média
- v27-§3-06 | pontuação | espaço antes de aspas | aspas fechadas junto ao ponto | regra ESPACO_FR | confiança: alta
- v27-§3-07 | nota | [^3] no fim | igual | a ferramenta confere | confiança: alta

#### §4

- v27-§4-01 | interjeição | FR: «Mais, hélas ! dans quel siècle misérable» | PT: «Mas, ai, a que século miserável chegamos?» | Hélas → «Ai,»; «dans quel siècle… sommes-nous» completado pelo sentido | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§4-02 | erro da edição | FR: «L'on ne connaît plus parmi les chrétiens s'ils sont enfants de l'Église, presque tous semblent» | PT: «Já não se sabe entre os cristãos se são filhos da Igreja, quase todos parecem fazer uma alegria de violar» | a edição dá vírgula entre duas orações (frase justaposta); mantida | confiança: média
- v27-§4-03 | interjeição | cada «Hélas !» (4): «Ai, já não se faz escrúpulo», «Ai, quantos pecados mortais!», «Ai, que escândalo para as crianças», «Ai, meu amigo» | PT: «Ai,» | em cada uma, sai o «!» depois do «Hélas» e entra a vírgula (INSTRUCOES §6), com a frase continuando | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§4-04 | parêntese | FR: «de (la) viande» ×3 | PT: «(a) carne» ×3 | o «la» é do editor de 1883 e o «de» do partitivo se absorve em português (não se diz «de carne»); para que o parêntese guarde uma palavra, «(a) carne» | precedente: v26 «(a) devoção» (conferido) | confiança: média
- v27-§4-05 | vocabulário | FR: «de la viande» (sem parêntese) | PT: «carne» | partitivo sem artigo | confiança: alta
- v27-§4-06 | tratamento | FR: «Hélas ! mon ami, si c'est l'habitude de manger de la viande» | PT: «Ai, meu amigo, se é o hábito de comer carne…» | «mon ami» sem verbo na 2.ª pessoa, por isso nada muda; o «tu» começa onde há verbo | confiança: média
- v27-§4-07 | tratamento | FR: «Malheureux, vous aurez bien le temps de vous repentir !…» | PT: «– Infeliz, terás bastante tempo de te arrepender!...» | o pregador interpela um só ouvinte: «tu» (INSTRUCOES §6); «bien le temps» → «bastante tempo» | precedente: v18 linha 20 «Vai, infeliz» (conferido) para o vocativo | confiança: média
- v27-§4-08 | tratamento | FR: «Eh ! quoi, mon ami, vous craignez le monde ; mais jetez donc vos regards… voyez donc… allez, malheureux, vous êtes ingrats» | PT: «Como, meu amigo, temes o mundo; mas lança, pois, os teus olhares… vê, pois,… vai, infeliz, sois ingratos» | «tu» no singular enquanto o pregador se dirige a «mon ami»; a edição passa para «vous êtes ingrats» (plural) sem sinal; mantive «sois ingratos», o número da edição, e coloquei a pergunta em G | precedente: v22 («sois filhos da Igreja») para o plural com predicado | confiança: baixa
- v27-§4-09 | interjeição | FR: «Eh ! quoi, mon ami» | PT: «Como, meu amigo» | precedente: v06 (FR:47 / PT:48, «Eh ! quoi, ma fille» → «Como, minha filha», conferido) | confiança: alta
- v27-§4-10 | interjeição | FR: «Ah ! la compagnie, M.F. ! vous aussi ! eh ! quoi, la compagnie !» | PT: «Ah! a companhia, meus irmãos! vós também! como, a companhia!» | minúscula depois de «!» como a edição; «M.F. !» com espaço da edição conta duas frases na ferramenta | confiança: alta
- v27-§4-11 | interjeição | FR: «Oh ! triste pensée de mieux aimer… que de se priver…» | PT: «Oh! triste pensamento de preferir ir arder nos infernos por uma eternidade, a privar-se de comer carne.» | termina com ponto como a edição; «les enfers» → «os infernos» | precedente: v09 §9 (conferido) | confiança: média
- v27-§4-12 | tratamento | FR: «Temeis… ? Oh ! certainement, vous êtes bien de belles reliques» | PT: «Temeis que zombem de vós? Oh! certamente, sois bem tão belas relíquias, para tanto temer que se zombe de vós!» | volta ao «vós» (plural); «que l'on se moque de vous» → «que zombem de vós»; predicado «de belles reliques» (singular de espécie) em plural com o sujeito | precedente: v25 §11 (conferido) | confiança: média
- v27-§4-13 | erro da edição | FR: «Regardez donc, votre modèle…, a-t-il craint» | PT: «Olhai, pois, o vosso modelo, meus irmãos, temeu ele as zombarias» | anacoluto da edição mantido | confiança: média
- v27-§4-14 | tratamento | FR: «Allez, misérable, allez manger votre viande, vous aurez bien le temps de la regretter» | PT: «Vai, miserável, vai comer a tua carne, terás bastante tempo para a lamentar durante a eternidade!...» | tu, segue o §4-07; «regretter» → «lamentar» | precedente: v11 §17 (conferido) | confiança: média
- v27-§4-15 | tratamento | FR: «Non, M.F., que jamais» | PT: «Não, meus irmãos, que jamais esse maldito respeito humano vos faça trair» | volta a «vós» pelo vocativo plural | confiança: alta
- v27-§4-17 | nota | [^4] depois de «dever» | igual | a ferramenta confere | confiança: alta

#### §5

- v27-§5-01 | sintaxe | FR: «Nous lisons dans l'Écriture sainte que les Juifs, chassés de Jérusalem pour leurs infidélités, conduits en captivité à Babylone…» | PT: «Lemos na Escritura santa que os judeus, expulsos de Jerusalém por causa das suas infidelidades, conduzidos em cativeiro a Babilônia» | «Babilônia» forma do projeto | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§5-02 | vocabulário | FR: «colère de Dieu» | PT: «cólera de Deus» | precedente: v09, v10 (conferido) | confiança: alta
- v27-§5-03 | referência | chamada [^5] depois de «mês» | igual | a nota 5 explica a diferença de dias («jour du mois» do texto contra «mês» da nota, que a própria nota corrige) | confiança: média
- v27-§5-04 | erro da edição | FR: «ce qu'il y en a point» e «que… que» (anacoluto de repetição) | PT: «para atrair para nós, digo, a misericórdia e as bênçãos do Céu» | a repetição «afin de nous faire expier…, et afin d'attirer… pour attirer, dis-je» mantida | confiança: média
- v27-§5-05 | sintaxe | FR: «Vous conviendrez avec moi» | PT: «Haveis de convir comigo» | precedente: v05 §16 (conferido) | confiança: alta
- v27-§5-06 | pontuação | FR: «chaque saison : c'est-à-dire de trois mois en trois mois» | PT: «cada estação: isto é, de três em três meses,» | os dois-pontos da edição ficam; o espaço antes some | confiança: média
- v27-§5-07 | interjeição | FR: «Cependant» | PT: «Contudo,» | precedente: v05 §10, §11 (conferido) | confiança: alta
- v27-§5-08 | parêntese | FR: «(faire)» em «les œuvres que nous pourrons (faire)» | PT: «(fazer)» | verbo acrescentado por 1883; o parêntese envolve o «fazer» | precedente: v26 | confiança: alta
- v27-§5-09 | citação | FR: «“ Quatre-Temps, Vigiles jeûneras. ”» | PT: «“Quatro Têmporas, Vigílias jejuarás.”» | verso do catecismo, ordem do original | confiança: média
- v27-§5-10 | sintaxe | FR: «que, comme… que» | PT: «que, como não há tempo nenhum…, que também não há nenhum em que não façamos penitência» | o «que» repetido da edição mantido | confiança: média

#### §6

- v27-§6-01 | vocabulário | FR: «ranimer» | PT: «reanimar» | confiança: alta
- v27-§6-02 | parêntese | FR: «(qu'il veuille bien)» | PT: «(que se digne)» | locução acrescentada por 1883, o parêntese envolve a locução correspondente | precedente: v25 «(É preciso)» | confiança: média
- v27-§6-03 | sintaxe | FR: «L'Église nous avertit de demander» | PT: «A Igreja nos adverte de que peçamos a Deus» | segunda leitura: «nos avisa de pedirmos» virou «nos adverte de que peçamos» para evitar o infinitivo flexionado desajeitado | confiança: média
- v27-§6-04 | erro da edição | FR: «que nous priions le bon Dieu de les conserver» (antecedente singular «la récolte») | PT: «para que as conserve» | o plural «les» da edição fica | confiança: média
- v27-§6-05 | vocabulário | FR: «accidents fâcheux» | PT: «acidentes funestos» | «fâcheux» no sentido de nocivos; alternativa «desagradáveis» fraca | precedente: nenhum | confiança: baixa
- v27-§6-06 | vocabulário | FR: «intention de l'Église» | PT: «a intenção da Igreja» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§6-07 | tratamento | FR: «pécheur comme nous le sommes» | PT: «sendo pecadores como o somos» | plural pelo sujeito «nós» | confiança: alta
- v27-§6-08 | vocabulário | FR: «une aumône qu'il peut nous refuser» | PT: «como uma esmola que pode recusar-nos sem injustiça» | confiança: alta

#### §7

- v27-§7-01 | interjeição | FR: «Hélas ! M.F., qui de nous pourrait» | PT: «Ai, meus irmãos, quem de nós poderia não deplorar» | a ordem «Ai, meus irmãos,» | confiança: alta
- v27-§7-02 | erro da edição | FR: «qui de nous pourrait ne pas déplorer…?» fecha com ponto | PT: termina com ponto | como a edição | confiança: média
- v27-§7-03 | parêntese | FR: «Nous (devons nous) exciter» | PT: «Nós (devemos) excitar-nos» | o reflexivo «-nos» fica fora pela sintaxe; o parêntese envolve «devemos»; «Nous» → «Nós» | precedente: v26 | confiança: média
- v27-§7-04 | vocabulário | FR: «plus que les autres jours» | PT: «a mais do que nos outros dias» | confiança: alta
- v27-§7-05 | vocabulário | FR: «mortellement» | PT: «mortalmente» | confiança: alta
- v27-§7-06 | vocabulário | FR: «de bonnes œuvres» | PT: «algumas boas obras» | confiança: alta

#### §8

- v27-§8-01 | vocabulário | FR: «prêtre» | PT: «padre» | sacerdote do Novo Testamento, «padre» (a Igreja de hoje) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§8-02 | erro da edição | FR: «tout le monde qui sont» | PT: «a todo o mundo que estão em estado de fazer o jejum» | concordância plural da edição mantida | confiança: média
- v27-§8-03 | vocabulário | FR: «fléau» | PT: «flagelos» | precedente: v08 §23 (conferido) | confiança: alta
- v27-§8-04 | vocabulário | FR: «toute sorte de bénédictions» | PT: «toda sorte de bênçãos» | precedente: v24 §12 (conferido) | confiança: alta
- v27-§8-05 | pontuação | FR: «; en effet» | PT: «; com efeito» | confiança: alta

#### §9

- v27-§9-01 | estrutura | FR: «II. – En second lieu» | PT: «II. – Em segundo lugar» | confiança: alta
- v27-§9-02 | vocabulário | FR: «Saint-Sacrement» | PT: «Santíssimo Sacramento» | precedente: v16 PT:50, PT:71 (conferido; o grep do francês correspondente não foi pareado) | confiança: média
- v27-§9-03 | interjeição | FR: «Oh ! de quel respect» | PT: «Oh! de que respeito» | confiança: alta
- v27-§9-04 | interjeição | FR: «Hélas ! si nous voyons tant d'indifférence» | PT: «Ai, se vemos tanta indiferença» | confiança: alta
- v27-§9-05 | vírgula | FR: «Avec quelle piété, M.F., et avec quel respect assisteriez-vous» | PT: «Com que piedade, meus irmãos, e com que respeito assistiríeis a ela?» | sem vírgula depois do adjunto antecipado | confiança: alta
- v27-§9-06 | tratamento | FR: «Dites-moi» | PT: «Dizei-me» | vós | confiança: alta
- v27-§9-07 | erro da edição | FR: «Si vous aviez bien réfléchi… que la procession» | PT: «se tivésseis bem refletido aos domingos que a procissão…» | a oração longa da edição mantém a ordem | confiança: média
- v27-§9-08 | nota | [^6] após «Missa» | igual | confiança: alta

#### §10

- v27-§10-01 | vocabulário | FR: «que le bon Dieu… se laisse fléchir» | PT: «se deixe abrandar» | confiança: alta
- v27-§10-03 | parêntese | FR: «(notre) modèle» | PT: «(nosso) modelo» | confiança: alta
- v27-§10-04 | parêntese | FR: «(à ces processions)» | PT: «(a essas procissões)» | o parêntese envolve a preposição e o demonstrativo, como a edição | confiança: alta
- v27-§10-05 | erro da edição | FR: «son image… a passée», «nous sommes surs» | PT: «passou», «seguros» | «a passée» (concordância com «image») e «surs» sem acento lidos pelo sentido | precedente: INSTRUCOES §5 | confiança: média
- v27-§10-07 | erro da edição | FR: «Tel est… la victoire» | PT: «Tal é… a vitória» | «Tel» por «Telle» na edição; traduzi o sentido | confiança: média
- v27-§10-08 | referência | FR: «Josué» | PT: «Josué» | confiança: alta
- v27-§10-09 | vocabulário | FR: «trompettes» | PT: «trombetas» | sem precedente (grep trompettes → nada) | confiança: média
- v27-§10-10 | nota | [^7] e [^8] nas posições do francês | igual | confiança: alta

#### §11

- v27-§11-01 | estrutura | FR: «III. – En troisième lieu» | PT: «III. – Em terceiro lugar» | confiança: alta
- v27-§11-02 | interjeição | FR: «Hélas ! quel mépris Jésus-Christ ne reçoit-il pas» | PT: «Ai, que desprezo Jesus Cristo não recebe nas procissões?» | confiança: alta
- v27-§11-03 | parêntese | FR: «(ils y vont)» | PT: «(vão lá)» | confiança: média
- v27-§11-04 | parêntese | FR: «(et nous efforcer)» | PT: «(e esforçar-nos)» | confiança: média
- v27-§11-05 | interjeição | FR: «Hélas ! si j'osais le dire» | PT: «Ai, se eu ousasse dizê-lo» | confiança: alta
- v27-§11-06 | interjeição | FR: «Mon Dieu, que de grâces méprisées !» | PT: «Meu Deus, quantas graças desprezadas!» | confiança: alta
- v27-§11-07 | erro da edição | FR: «et qui… sont… criminels» (sujeito ambíguo) | PT: «e que, no fim da procissão, são muito mais criminosos» | mantida a ambiguidade | confiança: média
- v27-§11-08 | sintaxe | FR: «les accompagner» | PT: «por acompanhá-las» | o antecedente «as procissões» (feminino) | confiança: média

#### §12

- v27-§12-01 | parêntese | FR: «(L'ordre)» | PT: «(A ordem)» | confiança: alta
- v27-§12-02 | pontuação | FR: dois-pontos antes de «(L'ordre)» e maiúscula | PT: «: (A ordem) consiste» | como a edição | confiança: média
- v27-§12-03 | como a edição dá | FR: «pour donner combien de distractions aux autres» | PT: «para dar quantas distrações aos outros» | a edição tem «combien de» sem «!» e sem valor interrogativo; traduzo «quantas» mantendo o sentido enfático | precedente: nenhum | confiança: baixa

#### §13

- v27-§13-01 | interjeição | FR: «eh bien ! vous dites votre chapelet» | PT: «pois bem, rezais o vosso terço» | minúscula como no francês | precedente: Escolhas gerais; v06 | confiança: alta
- v27-§13-02 | parêntese | FR: «(Il faut)» | PT: «(É preciso)» | locução inteira | precedente: v25 | confiança: média
- v27-§13-03 | parêntese | FR: «(pardon)» | PT: «(perdão)» | confiança: alta
- v27-§13-04 | vocabulário | FR: «arrête sa miséricorde sur nous» | PT: «fixe a sua misericórdia sobre nós» | «detenha» inverteria o sentido | confiança: média
- v27-§13-05 | interjeição | FR: «Hélas ! depuis combien d'années» | PT: «Ai, há quantos anos» | confiança: alta
- v27-§13-06 | vocabulário | FR: «par habitude, par coutume» | PT: «por hábito, por costume» | distingo as duas palavras | confiança: média
- v27-§13-07 | interjeição | FR: «Quelle bonté… de nous souffrir» | PT: «Que bondade da parte do bom Deus tolerar-nos» | «souffrir» → «tolerar» | precedente: v25 (conferido) | confiança: média

#### §14

- v27-§14-01 | sintaxe | FR: «Mais voyons maintenant un mot» | PT: «Mas vejamos agora uma palavra» | confiança: alta
- v27-§14-02 | vocabulário | FR: «assez intéressant» | PT: «bastante interessante» | confiança: média
- v27-§14-03 | vocabulário | FR: «saint Marc» | PT: «São Marcos» | confiança: alta

#### §15

- v27-§15-01 | erro da edição | FR: «des processions solennelles et des jeunes» | PT: «procissões solenes e jejuns» | «jeunes» sem acento na edição; lido «jeûnes» pelo sentido (a mesma frase fala do jejum rigoroso) | precedente: INSTRUCOES §5 | confiança: média
- v27-§15-02 | vocabulário | FR: «Saint Mamert» | PT: «São Mamerto» | sem precedente (grep Mamert → nada) | confiança: média
- v27-§15-03 | vocabulário | FR: «Vienne en Dauphiné» | PT: «Viena do Delfinado» | sem precedente | confiança: média
- v27-§15-04 | vocabulário | FR: «épouvantés», «effrayés» | PT: «apavorados», «assustados» | confiança: média
- v27-§15-05 | vocabulário | FR: «maison de ville» | PT: «paço municipal» | pergunta ao revisor | confiança: baixa
- v27-§15-06 | vocabulário | FR: «cendres» | PT: «cinzas» | segunda leitura: o rascunho trazia «cinza» e corrigi, porque o francês tem o plural | precedente: v14 «cinza» (singular, sentido de penitência) | confiança: alta
- v27-§15-07 | vocabulário | FR: «cilice» | PT: «cilício» | precedente: v13, v14 | confiança: alta
- v27-§15-08 | parêntese | FR: «(en firent de même)», «(ces processions)», «(à prier)» | PT: «(fizeram o mesmo)», «(essas procissões)», «(em rezar)» | confiança: média
- v27-§15-09 | sintaxe | FR: «ordonna de continuer» | PT: «ordenou continuar» | confiança: média

#### §16

- v27-§16-01 | vocabulário | FR: «Saint Grégoire» | PT: «São Gregório Magno» | precedente: v15, v17, v24 | confiança: alta
- v27-§16-02 | vocabulário | FR: «litanies» | PT: «ladainhas» | sem precedente | confiança: média
- v27-§16-03 | vocabulário | FR: «réclame» | PT: «implora» | confiança: média
- v27-§16-04 | vocabulário | FR: «pressée» | PT: «premida» | confiança: média
- v27-§16-05 | parêntese | FR: «(l'Église)» | PT: «(a Igreja)» | confiança: alta
- v27-§16-06 | vocabulário | FR: «vues» | PT: «desígnios» | ver v27-§3-01 | confiança: média
- v27-§16-07 | vocabulário | FR: «sur-le-champ» | PT: «no mesmo instante» | precedente: v21 §9 (conferido) | confiança: média

#### §17

- v27-§17-01 | vocabulário | FR: «intention» | PT: «intenção» | confiança: alta
- v27-§17-02 | vocabulário | FR: «avec instance» | PT: «com instância» | confiança: média
- v27-§17-03 | interjeição | FR: «Mais, hélas ! des devoirs si nécessaires» | PT: «Mas, ai, deveres tão necessários» | confiança: alta
- v27-§17-04 | vocabulário | FR: «intéressants» | PT: «interessantes» | sentido clássico de «que importam»; pergunta ao revisor | confiança: baixa
- v27-§17-05 | vocabulário | FR: «vogues» | PT: «vogues» | mantido; a nota 10 o explica | confiança: média
- v27-§17-06 | erro da edição | FR: «des châtiments qu'ils mentent» | PT: «os castigos que merecem» (no texto: «os males que merecem os nossos pecados») | «mentent» por «méritent» na edição; lido pelo sentido | precedente: INSTRUCOES §5 | confiança: média
- v27-§17-07 | sintaxe | FR: «nous nous ferions une peine d'y assister» | PT: «nos custaria assistir a elas» | sem precedente; pergunta | confiança: baixa
- v27-§17-08 | pontuação | FR: «Eh quoi !» | PT: «Como!» | confiança: média

#### §18

- v27-§18-01 | interjeição | FR: «Eh bien ! M.F., voilà ce que nous faisons» | PT: «Pois bem, meus irmãos, eis o que fazemos» | «Voilà, M.F.» → «Eis, meus irmãos» | precedente: v05 FR:61/PT:61; v06 FR:23/PT:24 (conferido) | confiança: alta
- v27-§18-02 | interjeição | FR: «Mon Dieu, quel don !» | PT: «Meu Deus, que dom!» | confiança: alta
- v27-§18-03 | interjeição | FR: «Hélas ! M.F., que le bon Dieu se contente de peu» | PT: «Ai, meus irmãos, como o bom Deus se contenta com pouca coisa» | confiança: alta
- v27-§18-04 | interjeição | FR: «mais, hélas ! combien d'années de larmes» | PT: «mas, ai, quantos anos de lágrimas» | confiança: alta
- v27-§18-05 | vocabulário | FR: «saint Hilarion», «saint Arsène», «saint Clément» | PT: «Santo Hilarião», «Santo Arsênio», «São Clemente» | precedente: v14 §34, v17 §14 (Hilarião); v17 (Arsênio); São Clemente sem precedente | confiança: média
- v27-§18-06 | parêntese | FR: «(mère)» | PT: «(mãe)» | confiança: alta
- v27-§18-07 | tratamento | FR: «Seigneur, … vous avertir… vos dieux» | PT: «Cremos, Senhor, (dever) avisá-lo… os deuses do senhor» | deferência a um imperador: «o senhor», não «vós»; os sacerdotes falam a um só; pergunta ao revisor | confiança: baixa
- v27-§18-08 | parêntese | FR: «(devoir)» | PT: «(dever)» | confiança: alta
- v27-§18-09 | tratamento | Felicidade e o prefeito | «Não esperes, Públio, que me ganhes pelas tuas súplicas»; «Tem ao menos piedade dos teus filhos»; «Guarda a tua compaixão» | «vous» a uma só pessoa em narrativa → «tu» (INSTRUCOES §6); o «tu» do próprio francês («si tu savais») se mantém | precedente: v26 | confiança: média
- v27-§18-10 | tratamento | Felicidade aos filhos | «Vedes, meus filhos… combatei… vede o céu… vos espera» | plural → «vós» | confiança: alta
- v27-§18-11 | parêntese | FR: «au (moins)» | PT: «ao (menos)» | confiança: alta
- v27-§18-12 | parêntese | FR: «lui (dit)» | PT: «lhe (disse)» | confiança: alta
- v27-§18-13 | erro da edição | FR: «qui sont tes dieux» | PT: «que são os teus deuses» | demônio singular, verbo plural; mantido | confiança: média
- v27-§18-14 | erro da edição | FR: «combien celte sainte savait» | PT: «quanto essa santa sabia» | «celte» por «cette» | precedente: INSTRUCOES §5 | confiança: alta
- v27-§18-15 | erro da edição | FR: «les ayant fait passer… le dernier» | PT: «tendo-os feito passar… o último» | minúscula depois das aspas como a edição | confiança: média
- v27-§18-16 | sintaxe | FR: «Rien ne put le gagner» | PT: «Nada pôde ganhá-lo» | «le» ambíguo mantido | confiança: média
- v27-§18-17 | interjeição | FR: «Ah ! préfet, si tu savais» e «Ah ! si tu savais» | PT: «Ah! prefeito» / «Ah! se soubesses» | confiança: alta
- v27-§18-18 | pontuação | aspas fechadas separadas em linhas | as aspas ficam | a ferramenta soma frases a mais | confiança: média
- v27-§18-19 | vocabulário | FR: «fierté» | PT: «altivez» | confiança: média
- v27-§18-20 | vocabulário | FR: «engageait» | PT: «exortava» | confiança: média

#### §19

- v27-§19-01 | interjeição | FR: «Eh bien ! voilà des saints» | PT: «Pois bem, eis santos» | confiança: alta
- v27-§19-02 | interjeição | FR: «Hélas ! M.F., ils ne se sont pas contentés» | PT: «Ai, meus irmãos, não se contentaram» | confiança: alta
- v27-§19-03 | parêntese | FR: «(pour sauver)» | PT: «(para salvar)» | confiança: alta
- v27-§19-04 | tratamento | FR: «Heureux, M.F.» | PT: «Felizes, meus irmãos» | confiança: alta
- v27-§19-05 | vocabulário | FR: «ces petites pratiques de piété» | PT: «essas pequenas práticas de piedade» | confiança: alta

#### Notas

- v27-not-01 | nota | n.º 1 (1893): «(I REG., I-IV)», «(I PARAL. XIII, 5)» | PT: «(1Rs 1-4)», «(1Cr 13,5)» | abreviações brasileiras; «Paral.» → «1Cr» (alternativa Vulgata «1Par»); pergunta ao revisor | precedente: «Jos. x.» → «Js 10.» (v10 FR:86 / PT:87, conferido) | confiança: média
- v27-not-02 | nota | n.º 1: «Cariathiarim» | PT: «Cariatiarim» | sem precedente | confiança: média
- v27-not-03 | nota | n.os 2, 3, 4 e 7 (1883) | «Rodriguez, t. IV, p. 519. (Nota do Venerável.)» etc. | autor não se traduz; «t.» e «p.» como em v05; «tome» → «tomo» e «page» → «página» (v06 «página 89», v09 «página 335», conferidos); «tomo» sem precedente | precedente: v05 «t. III, p. 127»; v06; v08, v09, v21 «(Nota do Venerável.)» | confiança: média
- v27-not-04 | nota | n.º 5 (1893) | «Zacarias», «(Zc 8,19)», «Bible de Carrières et Ménochius» mantido como título | o título de obra não se traduz; alternativa «Bíblia de Carrières e Ménochius» (pergunta) | confiança: baixa
- v27-not-05 | nota | n.º 6 (1893) | «Santo Ambrósio… “Aonde vais? – Vou à igreja. – Vai, infeliz, para ali chorar…” (Nota do Santo)» | o espaço duplo da edição antes do parêntese foi normalizado; «(Note du Saint)» sem ponto como a edição; «Vai, infeliz» (v18 linha 20, conferido) | precedente: v13, v14 «Santo Ambrósio» | confiança: média
- v27-not-06 | nota | n.º 8 (1893): «Jos. VI» | PT: «Js 6» | sem ponto, como a edição | precedente: v10 | confiança: média
- v27-not-07 | nota | n.º 9 (1893) | texto sobre o indulto e os diocesanos | confiança: média
- v27-not-08 | nota | n.º 10: «vogues» | PT: «vogues» | o termo da nota fica; «região lionesa» | confiança: média

### C. Segunda leitura

Reli os dezenove parágrafos e as dez notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida e nenhuma foi acrescentada em nenhum parágrafo; as diferenças de contagem de frases (D) vêm das interjeições unidas. Mudanças feitas na segunda leitura:

- v27-C-01 | §3: última frase, «só aqueles que verdadeiramente não o podem estão dela isentos» (antes a ordem seguia o francês palavra por palavra); precedente v05 §13 («il n'y a que» → «só»).
- v27-C-02 | §4: «hábito» no lugar de «costume» em «é o hábito», para deixar «costume» ao §13 («por hábito, por costume»), onde o francês dá as duas palavras.
- v27-C-03 | §3: «; puisque» posposta passou a «; pois» (v07 FR:44 / PT:45).
- v27-C-04 | §6: «A Igreja nos avisa de pedirmos» passou a «A Igreja nos adverte de que peçamos».
- v27-C-05 | §15: «cinza» passou a «cinzas» (o francês traz «cendres»).

Por parágrafo, só para registrar que cada um foi relido: §1 a §19 conferidos; os trechos com tratamento (§4, §18), parênteses (23) e interjeições (14 «Hélas», 3 «Eh bien») foram conferidos um a um contra o log B.

### D. Medida e avisos

`medir-rascunho v27`: 19 parágrafos; erros 0; avisos 5. Palavras nos parágrafos: francês 5466, português 5192 (0,95).

Exame dos avisos de frases (cada chave é a mesma da especificação):

- §4, frases 38/30: o francês conta como frases separadas cada «Hélas !», «Oh !», «Ah !», «Eh !», «M.F. !» (com o espaço da edição, «M.F.» e «!» contam duas) e «Mais, hélas !»; o português une «Ai,» e as interjeições à frase seguinte. Nenhuma frase omitida.
- §11, frases 19/17: dois «Hélas !» unidos a «Ai, que desprezo…?» e «Ai, se eu ousasse…». Nenhuma frase omitida.
- §13, frases 12/10: «eh bien !» virou «pois bem,» e «Hélas !» virou «Ai,». Nenhuma frase omitida.
- §18, frases 40/37: «Eh bien !» e dois «Hélas !» unidos; além disso, o francês tem aspas de fechamento em linha própria que a ferramenta conta como frases (F23, F27–F30, F32, F35, F40–F41). Nenhuma frase omitida.
- §19, frases 7/5: «Eh bien !» e «Hélas !» unidos. Nenhuma frase omitida.

Diferença de 1 em §7, §9 e §17, abaixo do limite de aviso.

### E. Precedentes conferidos

Confirmados por grep: «Voilà, M.F.» → «Eis, meus irmãos» (v05 FR:61/PT:61; v06 FR:23/PT:24); «étendard» → «estandarte» (v05:55); «puisque» antecipada → «Visto que» (v19 §15, v23 §2, v23 §7); «puisque» posposta → «pois» (v05 §13; v07 FR:44/PT:45); «; parce que» → «; porque» (v05 FR:52,55); «ressouvenir» → «lembrar» (v14 §16); «Vous conviendrez avec moi» → «Haveis de convir comigo» (v05 §16); «Cependant» → «Contudo,» (v05 §10, §11); «nourriture» → «alimento» (v05 §12–13); «fléaux» → «flagelos» (v08 §23); «colère de Dieu» → «cólera de Deus» (v09, v10); «toute sorte» → «toda sorte» (v24 §12); «Eh ! quoi, ma fille» → «Como, minha filha» (v06 FR:47/PT:48); «regretter» → «lamentar» (v11 §17); «que l'on se moque de vous» → «que zombem de vós» (v25 §11); «les enfers» → «os infernos» (v09 §9); «n'est autre chose que» → «não é outra coisa senão» (v10 §1); «Les uns… les autres» → «Uns… outros» (v05 §12); «sur-le-champ» → «no mesmo instante» (v21 §9); «faire mourir» → «fazer morrer» (v08 §15, v10 §17); «Saint Hilarion» → «Santo Hilarião» (v14 §34, v17 §14); «Santo Ambrósio» (v13, v14); «São Gregório (Magno)» (v15, v17, v24); «São Lucas» (v13); «Santo Arsênio» (v17); «Davi» (v05, v06); «cilício» (v13, v14); «cinza» (v14); «página» (v06, v09); «t. III, p. 127» (v05); «(Nota do Venerável.)» (v08, v09, v21); «Jos. x.» → «Js 10.» (v10 FR:86/PT:87); «Saint-Sacrement» → «Santíssimo Sacramento» (v16 PT:50, PT:71; francês correspondente não pareado); «transgredir as leis da abstinência e do jejum» (v08 FR:35/PT:36); «Quatre-Temps» → «Quatro Têmporas» (v16 FR:25/PT:26); «tourner contre» (francês v49:69, v80:44, v84:22 e a entrada de v26); «sacerdote» (v08, v09, v22); «croupir» → «apodrecer» (entrada de v24); «souffrir les tyrans» → «tolerava os tiranos» (entrada de v25); «Vai, infeliz» (v18 linha 20).

Conferidos e que NÃO deram precedente (limitação): Rogations/Rogações; Litanies/Ladainhas; Silo; Jéricho/Jericó; levitas; Cariathiarim/Cariatiarim; Paral./1Cr; Zach./Zc; Mamert/Mamerto; Vienne en Dauphiné/Viena do Delfinado; sainte Félicité/Santa Felicidade; Antonin/Antonino; Janvier/Januário; Publius/Públio; bannières/bandeiras; trompettes/trombetas; vogues; (Note du Saint); tome/tomo; se faire une peine de; maison de ville/paço municipal; Saint Clément/São Clemente; Babylone em v22 e v23 (nenhuma linha). Os nomes de livros da Bíblia de hoje (2 Samuel por «II Liv. des Rois», o versículo 6,2; 1Cr 13,5; Zc 8,19; Js 6) não foram conferidos contra texto bíblico.

Nas linhas do log B marcadas «Escolhas gerais (grep específico não feito)», a regra vem das Escolhas gerais e não de um grep próprio; fica registrado como limitação.

### F. Rascunho da entrada do diário oficial

**v27 — Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas.** Sermão do tomo 2, em dezenove parágrafos e dez notas, sobre as quatro razões das Quatro Têmporas, as procissões e a história das Rogações e de São Marcos, com o exemplo de Santa Felicidade. Traduzido do francês, relido ao lado do original e medido com a ferramenta (erros 0; cinco avisos de contagem de frases, todos explicados pela união de interjeições).

**Cabeçalho e epígrafe.** O cabeçalho tem duas linhas de título e nenhuma linha de ocasião. A epígrafe mantém o latim idêntico; a referência «(II Liv. des Rois, VI, 2).» ficou «(2Rs 6,2)», só o parêntese, sem o ponto de fora. «Quatre-Temps» é «Quatro Têmporas» (v16); «Rogations» é «Rogações» (sem precedente).

**Tratamento.** «Vós» em todo o sermão. Em §4 o pregador interpela um único ouvinte («mon ami», «malheureux»): «tu» nos verbos dirigidos a ele, «vós» de volta a «M.F.» e quando a edição passa ao plural; a mistura «sois ingratos» ficou como a edição dá. Em §18, no relato de Santa Felicidade, o «vous» dirigido a uma só pessoa vira «tu»; os sacerdotes ao imperador usam «o senhor».

**Parênteses de 1883.** Vinte e três nos parágrafos: «(de exército)», três «(a) carne», «(fazer)», «(que se digne)», «(devemos)», «(nosso)», «(a essas procissões)», «(vão lá)», «(e esforçar-nos)», «(A ordem)», «(É preciso)», «(perdão)», «(fizeram o mesmo)», «(essas procissões)», «(em rezar)», «(a Igreja)», «(mãe)», «(dever)», «ao (menos)», «lhe (disse)», «(para salvar)». Em cada um, o parêntese envolve a palavra portuguesa que corresponde à palavra acrescentada pelo editor.

**O que ficou como a edição dá.** Pergunta terminada em ponto (§1, §7), «Oh!… carne.» (§4), mistura de número em §4, anacoluto «Olhai, pois, o vosso modelo… temeu ele», plural «as conserve» para «a colheita» (§6), «a todo o mundo que estão» (§8), minúscula depois de aspas em §18.

**Erros da edição lidos pelo sentido.** «II» por «Il» (§1); «a passée», «surs» (§10); «des jeunes» por «jeûnes» (§15); «mentent» por «méritent» (§17); «celte» por «cette» (§18); «Tel» por «Telle» (§10).

**Pontuação.** Saem as vírgulas entre sujeito e verbo e antes de «que» nas clivadas; «pois» posposto entre vírgulas; ponto e vírgula mantido diante de «pois» e «porque» pospostos.

**Vocabulário.** «Sacerdotes» para o Antigo Testamento e os ídolos, «padre» para a Igreja; «estandarte», «flagelo», «cólera de Deus», «paço municipal» (pergunta), «Viena do Delfinado», «Ladainhas».

**Notas.** Dez notas; autores e título «Bible de Carrières et Ménochius» mantidos; referências bíblicas em forma brasileira; «tome» → «tomo».

**Segunda leitura.** Cinco mudanças (ver C); nenhuma frase omitida.

**Avisos.** Cinco avisos de contagem de frases, todos pela união de interjeições (D).

### G. Perguntas ao revisor

- v27-G-01 | §4 «sois ingratos»: mantive o número da edição (singular até «vai, infeliz», plural em «sois ingratos»). Alternativa: «és ingrato». Apliquei a primeira por fidelidade à edição.
- v27-G-02 | §18 sacerdotes ao imperador: «Senhor… avisá-lo… os deuses do senhor» (deferência). Alternativas: «vós» ou «tu». Apliquei «o senhor».
- v27-G-03 | §17 «nous nous ferions une peine d'y assister» → «nos custaria assistir a elas». Sem precedente.
- v27-G-04 | §10 «avec beaucoup de religion» → «com muita religião» (sentido de devoção). Alternativa «com muita devoção».
- v27-G-05 | §15 «maison de ville» → «paço municipal». Alternativa «prefeitura».
- v27-G-06 | §17 «intéressants» → «interessantes» (sentido clássico «que importam»). Alternativa «importantes».
- v27-G-07 | notas 2, 3, 4, 7 «tome» → «tomo».
- v27-G-08 | nota 1 «Paral.» → «1Cr» (alternativa «1Par»).
- v27-G-09 | nota 5 «Bible de Carrières et Ménochius» mantido como título (alternativa «Bíblia de Carrières e Ménochius»).
- v27-G-10 | §3 «mêmement» → «igualmente» (alternativa «outrossim»).
- v27-G-11 | §6 «fâcheux» → «funestos».
- v27-G-12 | §11 «les accompagner» → «acompanhá-las» (antecedente «procissões»).
- v27-G-13 | §15 «Vienne en Dauphiné» → «Viena do Delfinado».
- v27-G-14 | nota 6: espaço duplo antes de «(Nota do Santo)» normalizado para um.
- v27-G-15 | §17 «vogues» mantido no texto (a nota 10 o define).
- v27-G-16 | §18 «Rien ne put le gagner» → «Nada pôde ganhá-lo» (o «le» ambíguo da edição mantido).
- v27-G-17 | cabeçalho: «Rogações» sem precedente.
- v27-G-18 | epígrafe: «(2Rs 6,2)» segue as Escolhas gerais; o versículo não foi conferido contra texto bíblico.

### H. Entrega

- `verificar-espec v27`: «especificação com 0 problema(s)» (34 dúvidas, 2 mudanças, 5 exames).
- `medir-rascunho v27`: erros 0; avisos 5, todos examinados (D).
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 601, fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Limitações: precedentes não encontrados e nomes bíblicos não conferidos contra texto bíblico, listados em E; linhas do log com «grep específico não feito» seguem as Escolhas gerais.
- Entregue para revisão.
- Commit de entrega: 3b37095 no ramo claude/vianney-etapa2 (local e remoto iguais).
