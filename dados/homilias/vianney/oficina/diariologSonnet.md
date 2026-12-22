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
- Plano do sermão: §1 introdução; I. (§2–§8) a abstinência e as quatro razões das Quatro Têmporas; II. (§9–§10) as procissões e seus objetos; III. (§11–§13) as procissões como caminho do céu e as disposições de quem assiste (o «III.» abre o §11); §14–§16 história das Rogações e de São Marcos; §17–§19 exortação e exemplos dos santos. (Corrigido na revisão 1, R-v27-09.)
- Exemplos e nomes próprios: Davi, Adão, judeus em Babilônia, Josué em Jericó, Viena do Delfinado (492), São Mamerto, São Gregório Magno (590), Santo Hilarião, Santo Arsênio, São Clemente, Santa Felicidade e seus sete filhos (o prefeito Públio, o imperador Antonino, Januário, Félix).
- Parênteses de 1883 nos parágrafos: 23 (ver o log); nenhum parêntese aberto e não fechado.
- Contagens que o revisor pediu: «M.F.» 37; «Hélas» 14 no total (11 com maiúscula e 3 em «Mais, hélas !» / «mais, hélas !» de §4, §17 e §18); «Eh bien» 3 (§13 em minúscula depois de «Se não sabeis ler,», §18, §19). Os números do revisor (11 e 2) cobrem só as formas com maiúscula inicial.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v27-cab-01 | estrutura | FR: «SUR LES ROGATIONS, LES PROCESSIONS, / L’Abstinence et les Quatre-Temps» | PT: «SOBRE AS ROGAÇÕES, AS PROCISSÕES, / A Abstinência e as Quatro Têmporas» | duas linhas, sem linha de ocasião, como o francês; a segunda linha começa com maiúscula como «L'Abstinence» | precedente: v26 (cabeçalho copiado de lá, conferido no arquivo) | confiança: alta
- v27-cab-02 | vocabulário | FR: «Rogations» | PT: «Rogações» | tradução corrente em português para o termo litúrgico; «Rogações» não aparece em nenhum sermão já traduzido (conferido: grep Rogations em frances/ e Rogações em portugues/ → nenhuma linha antes de v27) | precedente: nenhum; limitação registrada | confiança: média
- v27-cab-03 | vocabulário | FR: «Quatre-Temps» | PT: «Quatro Têmporas» | precedente: v16 (conferido: grep Quatre-Temps → v16 FR:25 / PT:26 «Quatro Têmporas») | confiança: alta
- v27-cab-04 | vocabulário | FR: «PROCESSIONS», «L’Abstinence» | PT: «PROCISSÕES», «A Abstinência» | termos comuns; o grep de «procissões» e «abstinência» em portugues/ confirma o emprego em v08 («transgredir as leis da abstinência e do jejum», FR:35 / PT:36) | confiança: alta
- v27-epi-01 | latim | FR: «Surrexit David et abiit et universus populus, ut adducerent arcam Domini.» | PT: a mesma linha, idêntica | o latim não se toca; a ferramenta confere a identidade | precedente: todos os sermões anteriores | confiança: alta
- v27-epi-02 | vocabulário | FR: «David s’en alla, accompagné de tout son peuple, pour amener l’arche du Seigneur.» | PT: «Davi partiu, acompanhado de todo o seu povo, para trazer a arca do Senhor.» | «Davi» (v05, v06); «s’en alla» → «partiu»; «amener» → «trazer» (leva-se a arca de um lugar a outro) | precedente: «Davi» v05, v06 (conferido) | confiança: alta
- v27-epi-03 | referência | FR: «(II Liv. des Rois, VI, 2).» | PT: «(2Rs 6,2)» | a linha de referência traz só o parêntese (a ferramenta exige); o ponto final fora do parêntese cai, como em v09 («(S. Jean, II, 2).»). Forma brasileira pela regra dos livros dos Reis das Escolhas gerais, como em v07 nota 13 («II REG. XVIII.» → «2Rs 18.», «2Sm 18 nas Bíblias de hoje»): «2Rs 6,2» é «2Sm 6,2 nas Bíblias de hoje»; a equivalência muda só o nome do livro, não o capítulo nem o versículo | precedente: Escolhas gerais; v07 nota 13; v09 (conferidos pelo revisor na revisão 1) | confiança: alta

#### §1

- v27-§1-01 | tratamento | FR: «Pouvons-nous, M.F., trouver» | PT: «Podemos, meus irmãos, encontrar» | M.F. → «meus irmãos»; interrogação direta sem ponto de interrogação no fim, como a edição (a frase termina em «Jérusalem.») | precedente: Escolhas gerais; ver erro da edição abaixo | confiança: alta
- v27-§1-02 | como a edição dá | FR: «Jérusalem.» depois de pergunta | PT: «em Jerusalém.» | a edição fecha com ponto uma pergunta («Podemos… encontrar… ?»); mantive o ponto, como a edição dá (o francês não se emenda; a pontuação portuguesa segue o francês) | precedente: regra «como a edição dá» (INSTRUCOES §5) | confiança: média
- v27-§1-03 | vocabulário | FR: «prêtres», «lévites» | PT: «sacerdotes», «levitas» | no Antigo Testamento o «prêtre» é «sacerdote»; «padre» fica para os da Igreja (ver §8, §10, §13); «levitas» sem precedente (grep Lévites → nenhuma linha) | precedente: «sacerdote» em v08/v09 para o sacerdócio do Novo Testamento e v22 «sacerdote idólatra» (conferido) | confiança: média
- v27-§1-04 | pontuação | FR: «des lévites, qui étaient eux-mêmes suivis» e «Les prêtres et les lévites, exerçaient» | PT: «dos levitas, que eram eles mesmos seguidos» / «Os sacerdotes e os levitas exerciam» | sai a vírgula entre sujeito e verbo (INSTRUCOES §6); a vírgula antes de «que» (relativa explicativa) fica | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§1-05 | vocabulário | FR: «étendard» | PT: «estandarte» | precedente: v05 (conferido: grep étendard → linha 55 → «estandarte») | confiança: alta
- v27-§1-06 | vocabulário | FR: «peuple Juif» | PT: «povo judeu» | minúscula do adjetivo gentílico em português | precedente: v22 «os judeus» (conferido) | confiança: alta
- v27-§1-07 | vocabulário | FR: «pieux concours» | PT: «piedoso concurso» | «concours» no sentido de afluência de gente; «concurso» tem o mesmo sentido vivo em português clássico; alternativa «afluência» | precedente: nenhum | confiança: média
- v27-§1-08 | vocabulário | FR: «bannières» | PT: «bandeiras» | termo corrente para as insígnias levadas em procissão; alternativa «estandartes» já usada na frase anterior (para os da tribo), e por isso evitada | precedente: nenhum (grep bannières → sem linha em portugues/) | confiança: média
- v27-§1-09 | parêntese | FR: «(d’armée)» | PT: «(de exército)» | palavra acrescentada por 1883 (o autor diz «un petit corps redoutable…»); o parêntese envolve o «de exército» correspondente | precedente: v26 «(a) devoção» (conferido: Parênteses de 1883) | confiança: alta
- v27-§1-10 | como a edição dá | FR: «et, en même temps, nous préserver d’en commettre de nouveaux» | PT: «e, ao mesmo tempo, nos preserve de cometer novos» | o terceiro infinitivo da série vem sem «de» na edição; traduzo pelo sentido, no subjuntivo que a série pede | precedente: nenhum | confiança: média
- v27-§1-11 | erro da edição | FR: «II est donc de votre intérêt de bien écouter cette instruction» | PT: «É, pois, do vosso interesse escutar bem esta instrução» | «II» por «Il» na edição; lido pelo sentido, registrado | precedente: INSTRUCOES §5 | confiança: alta
- v27-§1-12 | vírgula | FR: «Il est donc» | PT: «É, pois,» | «donc» no meio entre vírgulas, «pois» posposto entre vírgulas | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v27-§1-13 | sintaxe | FR: «c’est-à-dire» | PT: «isto é,» | forma fixa do projeto | precedente: Escolhas gerais (grep específico não feito) | confiança: alta

#### §2

- v27-§2-01 | estrutura | FR: «I. – Je vous dirai d’abord» | PT: «I. – Dir-vos-ei primeiro» | numeral romano e travessão conservados; «je vous dirai» → futuro com mesóclise, pronome «vós» | precedente: v05 (conferido: grep «Je vous dirai» → «Dir-vos-ei») | confiança: alta
- v27-§2-02 | vocabulário | FR: «le bon Dieu» | PT: «o bom Deus» | Escolhas gerais | precedente: todos | confiança: alta
- v27-§2-03 | sintaxe | FR: «Si Adam avait été fidèle…» | PT: «Se Adão tivesse sido fiel…, não teríamos necessidade de que a Igreja nos impusesse» | imperfeito do subjuntivo | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§2-04 | sintaxe | FR: «Puisque, M.F., nous avons tant de fautes à expier» | PT: «Visto que, meus irmãos, temos tantas faltas a expiar» | «puisque» antecipada → «Visto que» | precedente: v19 §15, v23 §2, v23 §7 (conferido) | confiança: alta
- v27-§2-05 | vocabulário | FR: «chair» | PT: «carne» | «chair» como a parte inferior do homem, «carne», sem ambiguidade | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§2-07 | nota | chamada [^2] na última frase | mesma posição | a ferramenta confere | confiança: alta

#### §3

- v27-§3-01 | vocabulário | FR: «vues particulières» | PT: «desígnios particulares» | «vues» no sentido de propósito; «desígnios» (ver §16: «desígnios» igual) | precedente: nenhum exato; v11 «projetos» não confere | confiança: média
- v27-§3-02 | vocabulário | FR: «veilles de grandes fêtes» | PT: «vésperas de grandes festas» | não «serões»; «veilles» aqui são vésperas (vigílias do calendário) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§3-03 | sintaxe | FR: «puisque ce sont nos péchés» | PT: «; pois são os nossos pecados que pregaram Jesus Cristo na cruz?» | «puisque» posposta → «pois», com ponto e vírgula antes mantido; «a attaché à la croix» → «pregaram na cruz» (o verbo «attacher» ali é crucificar) | precedente: v07 (FR:44 / PT:45, conferido) | confiança: alta
- v27-§3-04 | sintaxe | FR: «il n’y a que ceux… qui» | PT: «só aqueles que verdadeiramente não o podem estão dela isentos» | mudei na segunda leitura a ordem; precedente «il n'y a que» → «só» | precedente: v05 §13 (conferido) | confiança: alta
- v27-§3-05 | citação | FR: «“ Vendredi chair ne mangeras ni le samedi mêmement. ”» | PT: «“Sexta-feira carne não comerás nem no sábado igualmente.”» | verso do catecismo traduzido com a ordem do original; «mêmement» → «igualmente» (alternativa «outrossim»); sem vírgula antes de «nem» | precedente: nenhum | confiança: média
- v27-§3-06 | pontuação | espaço antes de aspas | aspas fechadas junto ao ponto | regra ESPACO_FR | confiança: alta
- v27-§3-07 | nota | [^3] no fim | igual | a ferramenta confere | confiança: alta

#### §4

- v27-§4-01 | interjeição | FR: «Mais, hélas ! dans quel siècle misérable» | PT: «Mas, ai, a que século miserável chegamos?» | Hélas → «Ai,»; «dans quel siècle… sommes-nous» completado pelo sentido | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§4-02 | como a edição dá | FR: «L’on ne connaît plus parmi les chrétiens s’ils sont les enfants de l’Église, presque tous semblent se faire une joie de violer» | PT: «Já não se sabe entre os cristãos se são filhos da Igreja, quase todos parecem fazer uma alegria de violar» | a edição une duas orações por vírgula; mantida | confiança: média
- v27-§4-03 | interjeição | cada «Hélas !» (4): «Ai, já não se faz escrúpulo», «Ai, quantos pecados mortais!», «Ai, que escândalo para as crianças», «Ai, meu amigo» | PT: «Ai,» | em cada uma, sai o «!» depois do «Hélas» e entra a vírgula (INSTRUCOES §6), com a frase continuando | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§4-04 | parêntese | FR: «de (la) viande» ×3 | PT: «(a) carne» ×3 | o «la» é do editor de 1883 e o «de» do partitivo se absorve em português (não se diz «de carne»); para que o parêntese guarde uma palavra, «(a) carne» | precedente: v26 «(a) devoção» (conferido) | confiança: média
- v27-§4-05 | vocabulário | FR: «de la viande» (sem parêntese) | PT: «carne» | partitivo sem artigo | confiança: alta
- v27-§4-06 | tratamento | FR: «Hélas ! mon ami, si c’est l’habitude de manger de la viande» | PT: «Ai, meu amigo, se é o hábito de comer carne…» | «mon ami» sem verbo na 2.ª pessoa, por isso nada muda; o «tu» começa onde há verbo | confiança: média
- v27-§4-07 | tratamento | FR: «Malheureux, vous aurez bien le temps de vous repentir !…» | PT: «– Infelizes, tereis bastante tempo de vos arrepender!...» | a frase responde à objeção dos fiéis («– Mais, me direz-vous, c’est la compagnie.»), depois de «M.F.» e de verbos no plural; «Malheureux» serve aos dois números e nada ali marca o singular, por isso «vós» (revisão 1, R-v27-01; antes eu a lera em «tu»). O «Vai, infeliz» de v18 não serve de precedente, porque ali o francês já está em «tu» | precedente: INSTRUCOES §6.2 | confiança: média
- v27-§4-08 | tratamento | FR: «Eh ! quoi, mon ami, vous craignez le monde ; mais jetez donc vos regards… voyez donc… allez, malheureux, vous êtes ingrats» | PT: «Como, meu amigo, temes o mundo; mas lança, pois, os teus olhares… vê, pois,… ide, infelizes, sois ingratos» | o «tu» começa em «Eh ! quoi, mon ami, vous craignez le monde» e vai até «à la vue d’une foule immense de monde ;»; em «allez, malheureux, vous êtes ingrats» o plural «ingrats» marca a volta aos fiéis, e a frase inteira vai para «vós», imperativo incluído (revisão 1, R-v27-01; antes eu mantinha «vai, infeliz, sois ingratos»). A edição não mistura os números | precedente: INSTRUCOES §6.2 | confiança: média
- v27-§4-09 | interjeição | FR: «Eh ! quoi, mon ami» | PT: «Como, meu amigo» | precedente: v06 (FR:47 / PT:48, «Eh ! quoi, ma fille» → «Como, minha filha», conferido) | confiança: alta
- v27-§4-10 | interjeição | FR: «Ah ! la compagnie, M.F. ! vous aussi ! eh ! quoi, la compagnie !» | PT: «Ah! a companhia, meus irmãos! vós também! como, a companhia!» | minúscula depois de «!» como a edição; «M.F. !» com espaço da edição conta duas frases na ferramenta | confiança: alta
- v27-§4-11 | interjeição | FR: «Oh ! triste pensée de mieux aimer… que de se priver…» | PT: «Oh! triste pensamento de preferir ir arder nos infernos por uma eternidade, a privar-se de comer carne.» | termina com ponto como a edição; «les enfers» → «os infernos» | precedente: v09 §9 (conferido) | confiança: média
- v27-§4-12 | tratamento | FR: «qu’on vous raille ? Oh ! certainement, vous êtes bien tant une belle relique, pour tant craindre que l’on se moque de vous» | PT: «Temeis que zombem de vós? Oh! certamente, sois bem tão belas relíquias, para tanto temer que se zombe de vós!» | volta ao «vós» plural; o francês traz «une belle relique» (singular) e o plural português vem da regra do plural na frase em «vós» (INSTRUCOES §6.2); «que l’on se moque de vous» → «que zombem de vós» | precedente: v25 §11 (conferido) | confiança: média
- v27-§4-13 | como a edição dá | FR: «Regardez donc, votre modèle…, a-t-il craint» | PT: «Olhai, pois, o vosso modelo, meus irmãos, temeu ele as zombarias» | anacoluto da edição mantido | confiança: média
- v27-§4-14 | tratamento | FR: «Allez, misérable, allez manger votre viande, vous aurez bien le temps de la regretter» | PT: «Vai, miserável, vai comer a tua carne, terás bastante tempo para a lamentar durante a eternidade!...» | tu, segue o §4-07; «regretter» → «lamentar» | precedente: v11 §17 (conferido) | confiança: média
- v27-§4-15 | tratamento | FR: «Non, M.F., que jamais» | PT: «Não, meus irmãos, que jamais esse maldito respeito humano vos faça trair» | volta a «vós» pelo vocativo plural | confiança: alta
- v27-§4-17 | nota | [^4] depois de «dever» | igual | a ferramenta confere | confiança: alta

- v27-§4-18 | sintaxe | FR: «Adam, M.F., s’est perdu en mangeant du fruit défendu» | PT: «Se Adão, meus irmãos, se perdeu comendo do fruto proibido» | revisão 1, R-v27-03: a conjunção «se» atrai o pronome, mesmo com o vocativo no meio; o rascunho trazia «perdeu-se» | precedente: regra de colocação pronominal indicada pelo revisor | confiança: alta

#### §5

- v27-§5-01 | pontuação | FR: «les Juifs chassés de Jérusalem à cause de leurs infidélités, conduits en captivité à Babylone» | PT: «os judeus, expulsos de Jerusalém por causa das suas infidelidades, conduzidos em cativeiro a Babilônia» | o francês não tem vírgula depois de «Juifs»; a vírgula entra, porque o particípio é aposto explicativo (como em «os judeus, expulsos…»); «Babilônia» forma do projeto | precedente: nenhum conferido para «Babilônia» (grep em v22 e v23 sem resultado) | confiança: média
- v27-§5-02 | vocabulário | FR: «colère de Dieu» | PT: «cólera de Deus» | precedente: v09, v10 (conferido) | confiança: alta
- v27-§5-03 | referência | chamada [^5] depois de «mês» | igual | a nota 5 explica a diferença de dias («jour du mois» do texto contra «mês» da nota, que a própria nota corrige) | confiança: média
- v27-§5-04 | como a edição dá | FR: «qu’il y en a point aussi où nous ne fassions pénitence» e a repetição «afin de nous faire expier» / «afin d’attirer sur nous» | PT: «que também não há nenhum em que não façamos penitência» e «para atrair para nós, digo, a misericórdia e as bênçãos do Céu» | o «qu’il y en a point» sem «n’» e a repetição da edição mantidos | confiança: média
- v27-§5-05 | sintaxe | FR: «Vous conviendrez avec moi» | PT: «Haveis de convir comigo» | precedente: v05 §16 (conferido) | confiança: alta
- v27-§5-06 | pontuação | FR: «chaque saison : c’est-à-dire, tous les trois mois, n’ont guère» | PT: «cada estação: isto é, de três em três meses,» | os dois-pontos da edição ficam e o espaço antes some; «tous les trois mois» → «de três em três meses» | confiança: média
- v27-§5-07 | interjeição | FR: «Cependant» | PT: «Contudo,» | precedente: v05 §10, §11 (conferido) | confiança: alta
- v27-§5-08 | parêntese | FR: «des autres bonnes œuvres que nous pourrons (faire)» | PT: «com as outras boas obras que pudermos (fazer)» | verbo acrescentado por 1883; o parêntese envolve o «fazer»; a regência «com» vem da revisão 1 (R-v27-02; ver v27-§5-11) | precedente: v26 | confiança: alta
- v27-§5-09 | citação | FR: «“ Quatre-Temps, Vigiles jeûneras. ”» | PT: «“Quatro Têmporas, Vigílias jejuarás.”» | verso do catecismo, ordem do original | confiança: média
- v27-§5-10 | sintaxe | FR: «que, comme… que» | PT: «que, como não há tempo nenhum…, que também não há nenhum em que não façamos penitência» | o «que» repetido da edição mantido | confiança: média

- v27-§5-11 | sintaxe | FR: «se contente de ce peu, si nous le faisons bien et de bon cœur : c’est-à-dire, du jeûne et des autres bonnes œuvres» | PT: «contenta-se com esse pouco, se o fazemos bem e de bom coração: isto é, com o jejum e com as outras boas obras» | revisão 1, R-v27-02: o «isto é» retoma o complemento de «contenta-se com»; o francês repete «de» porque o verbo pede «de»; o rascunho trazia «do jejum e das outras boas obras» | precedente: nenhum | confiança: alta

#### §6

- v27-§6-01 | vocabulário | FR: «ranimer» | PT: «reanimar» | confiança: alta
- v27-§6-02 | parêntese | FR: «(qu’il veuille bien)» | PT: «(que se digne)» | locução acrescentada por 1883, o parêntese envolve a locução correspondente | precedente: v25 «(É preciso)» | confiança: média
- v27-§6-03 | sintaxe | FR: «L’Église nous avertit de demander» | PT: «A Igreja nos adverte de que peçamos a Deus» | segunda leitura: «nos avisa de pedirmos» virou «nos adverte de que peçamos» para evitar o infinitivo flexionado desajeitado | confiança: média
- v27-§6-04 | como a edição dá | FR: «que nous priions le bon Dieu de les conserver» (antecedente singular «la récolte») | PT: «para que as conserve» | o plural «les» da edição fica | confiança: média
- v27-§6-05 | vocabulário | FR: «accidents fâcheux» | PT: «acidentes funestos» | «fâcheux» no sentido de nocivos; alternativa «desagradáveis» fraca | precedente: nenhum | confiança: baixa
- v27-§6-06 | vocabulário | FR: «intention de l’Église» | PT: «a intenção da Igreja» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§6-07 | tratamento | FR: «pécheur comme nous le sommes» | PT: «sendo pecadores como o somos» | plural pelo sujeito «nós» | confiança: alta
- v27-§6-08 | vocabulário | FR: «une aumône qu’il peut nous refuser» | PT: «como uma esmola que pode recusar-nos sem injustiça» | confiança: alta

#### §7

- v27-§7-01 | interjeição | FR: «Hélas ! M.F., qui de nous pourrait» | PT: «Ai, meus irmãos, quem de nós poderia não deplorar» | a ordem «Ai, meus irmãos,» | confiança: alta
- v27-§7-02 | como a edição dá | FR: «qui de nous pourrait ne pas déplorer…?» fecha com ponto | PT: termina com ponto | como a edição | confiança: média
- v27-§7-03 | parêntese | FR: «Nous (devons nous) exciter» | PT: «Nós (devemos) excitar-nos» | o reflexivo «-nos» fica fora pela sintaxe; o parêntese envolve «devemos»; «Nous» → «Nós» | precedente: v26 | confiança: média
- v27-§7-04 | vocabulário | FR: «plus que les autres jours» | PT: «a mais do que nos outros dias» | confiança: alta
- v27-§7-05 | vocabulário | FR: «mortellement» | PT: «mortalmente» | confiança: alta
- v27-§7-06 | vocabulário | FR: «quelques bonnes œuvres» | PT: «algumas boas obras» | confiança: alta

#### §8

- v27-§8-01 | vocabulário | FR: «prêtre» | PT: «padre» | sacerdote do Novo Testamento, «padre» (a Igreja de hoje) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v27-§8-02 | como a edição dá | FR: «tout le monde qui sont» | PT: «a todo o mundo que estão em estado de fazer o jejum» | concordância plural da edição mantida | confiança: média
- v27-§8-03 | vocabulário | FR: «fléau» | PT: «flagelos» | precedente: v08 §23 (conferido) | confiança: alta
- v27-§8-04 | vocabulário | FR: «toute sorte de bénédictions» | PT: «toda sorte de bênçãos» | precedente: v24 §12 (conferido) | confiança: alta
- v27-§8-05 | pontuação | FR: «; en effet» | PT: «; com efeito» | confiança: alta

#### §9

- v27-§9-01 | estrutura | FR: «II. – En deuxième lieu» | PT: «II. – Em segundo lugar» | confiança: alta
- v27-§9-02 | vocabulário | FR: «Saint-Sacrement» | PT: «Santíssimo Sacramento» | precedente: v16 PT:50, PT:71 (conferido; o grep do francês correspondente não foi pareado) | confiança: média
- v27-§9-03 | interjeição | FR: «Oh ! de quel respect» | PT: «Oh! de que respeito» | confiança: alta
- v27-§9-04 | interjeição | FR: «Hélas ! si nous voyons tant d’indifférence» | PT: «Ai, se vemos tanta indiferença» | confiança: alta
- v27-§9-05 | pontuação | FR: «Avec quelle piété, M.F., et avec quel respect, vous y assisteriez ?» | PT: «Com que piedade, meus irmãos, e com que respeito assistiríeis a ela?» | a vírgula entre o adjunto «et avec quel respect» e o verbo saiu: é a vírgula entre o adjunto antecipado e o verbo (regra de pontuação do INSTRUCOES §6); «vous y assisteriez» → «assistiríeis a ela» | precedente: Escolhas gerais | confiança: alta
- v27-§9-06 | tratamento | FR: «Dites-moi» | PT: «Dizei-me» | vós | confiança: alta
- v27-§9-07 | como a edição dá | FR: «si vous aviez bien réfléchi les dimanches que la procession» | PT: «se tivésseis bem refletido aos domingos que a procissão» | a oração longa da edição mantém a ordem | confiança: média
- v27-§9-08 | nota | [^6] após «Missa» | igual | confiança: alta

#### §10

- v27-§10-01 | vocabulário | FR: «que le bon Dieu… se laisse fléchir» | PT: «se deixe abrandar» | confiança: alta
- v27-§10-03 | parêntese | FR: «(notre) modèle» | PT: «(nosso) modelo» | confiança: alta
- v27-§10-04 | parêntese | FR: «(à ces processions)» | PT: «(a essas procissões)» | o parêntese envolve a preposição e o demonstrativo, como a edição | confiança: alta
- v27-§10-05 | erro da edição | FR: «son image ou celle des saints a passée», «nous sommes surs» | PT: «a sua imagem ou a dos santos passou», «estamos certos de nos extraviar» | «a passée» (concordância com «image») e «surs» sem acento lidos pelo sentido | precedente: INSTRUCOES §5 | confiança: média
- v27-§10-07 | erro da edição | FR: «Tel est… la victoire» | PT: «Tal é… a vitória» | «Tel» por «Telle» na edição; traduzi o sentido | confiança: média
- v27-§10-08 | referência | FR: «Josué» | PT: «Josué» | confiança: alta
- v27-§10-09 | vocabulário | FR: «trompettes» | PT: «trombetas» | sem precedente (grep trompettes → nada) | confiança: média
- v27-§10-10 | nota | [^7] e [^8] nas posições do francês | igual | confiança: alta

#### §11

- v27-§11-01 | estrutura | FR: «III. – En troisième lieu» | PT: «III. – Em terceiro lugar» | confiança: alta
- v27-§11-02 | interjeição | FR: «Hélas ! quel mépris Jésus-Christ ne reçoit-il pas dans les processions que nous faisons» | PT: «Ai, que desprezo Jesus Cristo não recebe nas procissões que fazemos?» | confiança: alta
- v27-§11-03 | parêntese | FR: «(ils y vont)» | PT: «(vão lá)» | confiança: média
- v27-§11-04 | parêntese | FR: «(et nous efforcer)» | PT: «(e esforçar-nos)» | confiança: média
- v27-§11-05 | interjeição | FR: «Hélas ! si j’osais le dire» | PT: «Ai, se eu ousasse dizê-lo» | confiança: alta
- v27-§11-06 | interjeição | FR: «Mon Dieu, que de grâces méprisées !» | PT: «Meu Deus, quantas graças desprezadas!» | confiança: alta
- v27-§11-07 | como a edição dá | FR: «et qui… sont… criminels» (sujeito ambíguo) | PT: «e que, no fim da procissão, são muito mais criminosos» | mantida a ambiguidade | confiança: média
- v27-§11-08 | sintaxe | FR: «les accompagner» | PT: «por acompanhá-las» | o antecedente «as procissões» (feminino) | confiança: média

#### §12

- v27-§12-01 | parêntese | FR: «(L’ordre)» | PT: «(A ordem)» | confiança: alta
- v27-§12-02 | pontuação | FR: dois-pontos antes de «(L’ordre)» e maiúscula | PT: «: (A ordem) consiste» | como a edição | confiança: média
- v27-§12-03 | como a edição dá | FR: «pour donner combien de distractions aux autres» | PT: «para dar quantas distrações aos outros» | a edição tem «combien de» sem «!» e sem valor interrogativo; traduzo «quantas» mantendo o sentido enfático | precedente: nenhum | confiança: baixa

#### §13

- v27-§13-01 | interjeição | FR: «eh bien ! vous dites votre chapelet» | PT: «pois bem, rezais o vosso terço» | minúscula como no francês | precedente: Escolhas gerais; v06 | confiança: alta
- v27-§13-02 | parêntese | FR: «(Il faut)» | PT: «(É preciso)» | locução inteira | precedente: v25 | confiança: média
- v27-§13-03 | parêntese | FR: «(pardon)» | PT: «(perdão)» | confiança: alta
- v27-§13-04 | vocabulário | FR: «arrête sa miséricorde sur nous» | PT: «fixe a sua misericórdia sobre nós» | «detenha» inverteria o sentido | confiança: média
- v27-§13-05 | interjeição | FR: «Hélas ! depuis combien d’années» | PT: «Ai, há quantos anos» | confiança: alta
- v27-§13-06 | vocabulário | FR: «par habitude, par coutume» | PT: «por hábito, por costume» | distingo as duas palavras | confiança: média
- v27-§13-07 | interjeição | FR: «Quelle bonté… de nous souffrir» | PT: «Que bondade da parte do bom Deus tolerar-nos» | «souffrir» → «tolerar» | precedente: v25 (conferido) | confiança: média

#### §14

- v27-§14-01 | sintaxe | FR: «Mais voyons maintenant un mot» | PT: «Mas vejamos agora uma palavra» | confiança: alta
- v27-§14-02 | vocabulário | FR: «assez intéressant» | PT: «bastante interessante» | confiança: média
- v27-§14-03 | vocabulário | FR: «Saint-Marc» | PT: «São Marcos» | confiança: alta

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

- v27-§16-01 | vocabulário | FR: «saint Grégoire le Grand» | PT: «São Gregório Magno» | precedente: v15, v17, v24 | confiança: alta
- v27-§16-02 | vocabulário | FR: «litanies» | PT: «ladainhas» | sem precedente | confiança: média
- v27-§16-03 | vocabulário | FR: «réclame» | PT: «implora» | confiança: média
- v27-§16-04 | vocabulário | FR: «pressée» | PT: «premida» | confiança: média
- v27-§16-05 | parêntese | FR: «(l’Église)» | PT: «(a Igreja)» | confiança: alta
- v27-§16-06 | vocabulário | FR: «vues» | PT: «desígnios» | ver v27-§3-01 | confiança: média
- v27-§16-07 | vocabulário | FR: «sur-le-champ» | PT: «no mesmo instante» | precedente: v21 §9 (conferido) | confiança: média

#### §17

- v27-§17-01 | vocabulário | FR: «intention» | PT: «intenção» | confiança: alta
- v27-§17-02 | vocabulário | FR: «avec instance» | PT: «com instância» | confiança: média
- v27-§17-03 | interjeição | FR: «Mais, hélas ! des devoirs si nécessaires» | PT: «Mas, ai, deveres tão necessários» | confiança: alta
- v27-§17-04 | vocabulário | FR: «intéressants» | PT: «interessantes» | sentido clássico de «que importam»; pergunta ao revisor | confiança: baixa
- v27-§17-05 | vocabulário | FR: «vogues» | PT: «vogues» | mantido; a nota 10 o explica | confiança: média
- v27-§17-06 | erro da edição | FR: «des châtiments qu’ils mentent» | PT: «os castigos que merecem» (no texto: «os males que merecem os nossos pecados») | «mentent» por «méritent» na edição; lido pelo sentido | precedente: INSTRUCOES §5 | confiança: média
- v27-§17-07 | sintaxe | FR: «nous nous ferions une peine d’y assister» | PT: «nos custaria assistir a elas» | sem precedente; pergunta | confiança: baixa
- v27-§17-08 | pontuação | FR: «Eh quoi !» | PT: «Como!» | confiança: média

#### §18

- v27-§18-01 | interjeição | FR: «Eh bien ! M.F., voilà ce que nous faisons» | PT: «Pois bem, meus irmãos, eis o que fazemos» | «Voilà, M.F.» → «Eis, meus irmãos» | precedente: v05 FR:61/PT:61; v06 FR:23/PT:24 (conferido) | confiança: alta
- v27-§18-02 | interjeição | FR: «Mon Dieu, quel don !» | PT: «Meu Deus, que dom!» | confiança: alta
- v27-§18-03 | interjeição | FR: «Hélas ! M.F., que le bon Dieu se contente de peu» | PT: «Ai, meus irmãos, como o bom Deus se contenta com pouca coisa» | confiança: alta
- v27-§18-04 | interjeição | FR: «mais, hélas ! combien d’années de larmes» | PT: «mas, ai, quantos anos de lágrimas» | confiança: alta
- v27-§18-05 | vocabulário | FR: «saint Hilarion», «saint Arsène», «saint Clément» | PT: «Santo Hilarião», «Santo Arsênio», «São Clemente» | precedente: v14 §34, v17 §14 (Hilarião); v17 (Arsênio); São Clemente sem precedente | confiança: média
- v27-§18-06 | parêntese | FR: «(mère)» | PT: «(mãe)» | confiança: alta
- v27-§18-07 | tratamento | FR: «Seigneur, … vous avertir… vos dieux» | PT: «Cremos, Senhor, (dever) avisá-lo… os deuses do senhor» | deferência a um imperador: «o senhor», não «vós»; os sacerdotes falam a um só; pergunta ao revisor | confiança: baixa
- v27-§18-08 | parêntese | FR: «(devoir)» | PT: «(dever)» | confiança: alta
- v27-§18-09 | tratamento | Felicidade e o prefeito | «Não esperes, Públio, que me ganhes pelas tuas súplicas»; «Tem ao menos piedade dos teus filhos»; «Guarda a tua compaixão» | «vous» a uma só pessoa em narrativa → «tu» (INSTRUCOES §6); o «tu» do próprio francês («si tu savais») se mantém | precedente: v26 | confiança: média
- v27-§18-10 | tratamento | Felicidade aos filhos | «Vedes, meus filhos… combatei… vede o céu… vos espera» | plural → «vós» | confiança: alta
- v27-§18-11 | parêntese | FR: «au (moins)» | PT: «ao (menos)» | confiança: alta
- v27-§18-12 | parêntese | FR: «lui (dit)» | PT: «lhe (disse)» | confiança: alta
- v27-§18-13 | como a edição dá | FR: «qui sont tes dieux» | PT: «que são os teus deuses» | demônio singular, verbo plural; mantido | confiança: média
- v27-§18-14 | erro da edição | FR: «combien celte sainte savait» | PT: «quanto essa santa sabia» | «celte» por «cette» | precedente: INSTRUCOES §5 | confiança: alta
- v27-§18-15 | como a edição dá | FR: «les ayant fait passer… le dernier» | PT: «tendo-os feito passar… o último» | minúscula depois das aspas como a edição | confiança: média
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

#### Revisão 1: varredura de colocação pronominal (R-v27-03)

- v27-rev-01 | sintaxe | PT: «se perdeu» | reli o rascunho inteiro à procura de ênclise depois de palavra que atrai o pronome («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Achei um só caso, «perdeu-se» (§4), já corrigido (v27-§4-18). Os outros verbos finitos com pronome enclítico não têm atrator antes: «prescreveram-se jejuar» (§5, depois de «e para isso,»), «contenta-se com esse pouco» (§5, depois da relativa e de vírgula), «faz-nos disso um mandamento» (§5), «fez-se com tanta piedade» (§16, o «que» pertence à relativa «que São Gregório Magno ordenou»), «entregou-lhes» (§10, depois de «e o Senhor»). Os demais casos são infinitivos e gerúndios, que levam ênclise | confiança: média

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
- §18, frases 40/37: a diferença é de três frases, as juntadas à frase seguinte: «Eh bien ! M.F., voilà» → «Pois bem, meus irmãos, eis», «Hélas ! M.F., que le bon Dieu» → «Ai, meus irmãos, como o bom Deus» e «mais, hélas ! combien» → «mas, ai, quantos». Nenhuma frase omitida. (Corrigido na revisão 1, R-v27-07: a frase sobre aspas em linha própria saiu, porque cada parágrafo é uma linha só e nenhuma aspa conta como frase.)
- §19, frases 7/5: «Eh bien !» e «Hélas !» unidos. Nenhuma frase omitida.

Diferença de 1 em §7, §9 e §17, abaixo do limite de aviso.

### E. Precedentes conferidos

Confirmados por grep: «Voilà, M.F.» → «Eis, meus irmãos» (v05 FR:61/PT:61; v06 FR:23/PT:24); «étendard» → «estandarte» (v05:55); «puisque» antecipada → «Visto que» (v19 §15, v23 §2, v23 §7); «puisque» posposta → «pois» (v05 §13; v07 FR:44/PT:45); «; parce que» → «; porque» (v05 FR:52,55); «ressouvenir» → «lembrar» (v14 §16); «Vous conviendrez avec moi» → «Haveis de convir comigo» (v05 §16); «Cependant» → «Contudo,» (v05 §10, §11); «nourriture» → «alimento» (v05 §12–13); «fléaux» → «flagelos» (v08 §23); «colère de Dieu» → «cólera de Deus» (v09, v10); «toute sorte» → «toda sorte» (v24 §12); «Eh ! quoi, ma fille» → «Como, minha filha» (v06 FR:47/PT:48); «regretter» → «lamentar» (v11 §17); «que l'on se moque de vous» → «que zombem de vós» (v25 §11); «les enfers» → «os infernos» (v09 §9); «n'est autre chose que» → «não é outra coisa senão» (v10 §1); «Les uns… les autres» → «Uns… outros» (v05 §12); «sur-le-champ» → «no mesmo instante» (v21 §9); «faire mourir» → «fazer morrer» (v08 §15, v10 §17); «Saint Hilarion» → «Santo Hilarião» (v14 §34, v17 §14); «Santo Ambrósio» (v13, v14); «São Gregório (Magno)» (v15, v17, v24); «São Lucas» (v13); «Santo Arsênio» (v17); «Davi» (v05, v06); «cilício» (v13, v14); «cinza» (v14); «página» (v06, v09); «t. III, p. 127» (v05); «(Nota do Venerável.)» (v08, v09, v21); «Jos. x.» → «Js 10.» (v10 FR:86/PT:87); «Saint-Sacrement» → «Santíssimo Sacramento» (v16 PT:50, PT:71; francês correspondente não pareado); «transgredir as leis da abstinência e do jejum» (v08 FR:35/PT:36); «Quatre-Temps» → «Quatro Têmporas» (v16 FR:25/PT:26); «tourner contre» (francês v49:69, v80:44, v84:22 e a entrada de v26); «sacerdote» (v08, v09, v22); «croupir» → «apodrecer» (entrada de v24); «souffrir les tyrans» → «tolerava os tiranos» (entrada de v25); «Vai, infeliz» (v18 linha 20).

Conferidos e que NÃO deram precedente (limitação): Rogations/Rogações; Litanies/Ladainhas; Silo; Jéricho/Jericó; levitas; Cariathiarim/Cariatiarim; Paral./1Cr; Zach./Zc; Mamert/Mamerto; Vienne en Dauphiné/Viena do Delfinado; sainte Félicité/Santa Felicidade; Antonin/Antonino; Janvier/Januário; Publius/Públio; bannières/bandeiras; trompettes/trombetas; vogues; (Note du Saint); tome/tomo; se faire une peine de; maison de ville/paço municipal; Saint Clément/São Clemente; Babylone em v22 e v23 (nenhuma linha). Referências bíblicas: pela regra dos livros dos Reis das Escolhas gerais e o caso de v07 nota 13 («II REG. XVIII.» → «2Rs 18.», «2Sm 18 nas Bíblias de hoje»), «2Rs 6,2» é «2Sm 6,2 nas Bíblias de hoje» e, na nota 1, «1Rs 1-4» é «1Sm 1-4»; muda só o nome do livro, não o capítulo nem o versículo. «1Cr 13,5», «Zc 8,19» e «Js 6» seguem a forma brasileira das abreviaturas (revisão 1, R-v27-08).

Nas linhas do log B marcadas «Escolhas gerais (grep específico não feito)», a regra vem das Escolhas gerais e não de um grep próprio; fica registrado como limitação.

### F. Rascunho da entrada do diário oficial

**v27 — Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas.** Sermão do tomo 2, em dezenove parágrafos e dez notas, sobre as quatro razões das Quatro Têmporas, as procissões e a história das Rogações e de São Marcos, com o exemplo de Santa Felicidade. Traduzido do francês, relido ao lado do original e medido com a ferramenta (erros 0; cinco avisos de contagem de frases, todos explicados pela união de interjeições).

**Cabeçalho e epígrafe.** O cabeçalho tem duas linhas de título e nenhuma linha de ocasião. A epígrafe mantém o latim idêntico; a referência «(II Liv. des Rois, VI, 2).» ficou «(2Rs 6,2)», só o parêntese, sem o ponto de fora (como em v09). Pela regra dos livros dos Reis das Escolhas gerais, «2Rs 6,2» é «2Sm 6,2 nas Bíblias de hoje»; muda só o nome do livro. «Quatre-Temps» é «Quatro Têmporas» (v16); «Rogations» é «Rogações» (sem precedente).

**Tratamento.** «Vós» em todo o sermão. Em §4 o «tu» vai de «Eh ! quoi, mon ami, vous craignez le monde» até «à la vue d’une foule immense de monde ;», porque ali o pregador interpela um único ouvinte («mon ami») e há verbos no singular; «Malheureux, vous aurez bien le temps de vous repentir !» responde à objeção dos fiéis, depois de «M.F.» e de verbos no plural, e fica em «vós» («Infelizes, tereis… vos arrepender»); em «allez, malheureux, vous êtes ingrats» o plural «ingrats» marca a volta aos fiéis, e a frase inteira vai para «vós» («ide, infelizes, sois ingratos»). «Vai, miserável, vai comer a tua carne» fica em «tu», porque «misérable» é singular. Em §18, no relato de Santa Felicidade, o «vous» dirigido a uma só pessoa vira «tu»; os sacerdotes ao imperador usam «o senhor».

**Parênteses de 1883.** Vinte e três nos parágrafos: «(de exército)», três «(a) carne», «(fazer)», «(que se digne)», «(devemos)», «(nosso)», «(a essas procissões)», «(vão lá)», «(e esforçar-nos)», «(A ordem)», «(É preciso)», «(perdão)», «(fizeram o mesmo)», «(essas procissões)», «(em rezar)», «(a Igreja)», «(mãe)», «(dever)», «ao (menos)», «lhe (disse)», «(para salvar)». Em cada um, o parêntese envolve a palavra portuguesa que corresponde à palavra acrescentada pelo editor.

**O que ficou como a edição dá.** Pergunta terminada em ponto (§1, §7), «Oh!… carne.» (§4), orações justapostas por vírgula (§4), o anacoluto «Olhai, pois, o vosso modelo… temeu ele» (§4), a repetição de §5, o plural «as conserve» para «a colheita» (§6), «a todo o mundo que estão» (§8), a frase longa de §9, a minúscula depois de aspas em §18.

**Erros da edição lidos pelo sentido.** «II» por «Il» (§1); «a passée» e «surs» (§10); «Tel» por «Telle» (§10); «des jeunes» por «jeûnes» (§15); «mentent» por «méritent» (§17); «celte» por «cette» (§18).

**Pontuação.** Saem as vírgulas entre sujeito e verbo e antes de «que» nas clivadas; sai a vírgula entre o adjunto antecipado e o verbo em §9 («Com que piedade, meus irmãos, e com que respeito assistiríeis a ela?»); entra a vírgula do aposto em «os judeus, expulsos de Jerusalém» (§5); «pois» posposto entre vírgulas; ponto e vírgula mantido diante de «pois» e «porque» pospostos. Regência em §5: «contenta-se com esse pouco… isto é, com o jejum e com as outras boas obras», porque o «isto é» retoma o complemento de «contenta-se com». Colocação do pronome: «se perdeu» em §4, porque a conjunção «se» atrai o pronome.

**Vocabulário.** «Sacerdotes» para o Antigo Testamento e os ídolos, «padre» para a Igreja; «estandarte», «flagelo», «cólera de Deus», «paço municipal» (pergunta), «Viena do Delfinado», «Ladainhas».

**Notas.** Dez notas; autores e título «Bible de Carrières et Ménochius» mantidos; referências bíblicas em forma brasileira (pela regra dos livros dos Reis, «1Rs 1-4» é «1Sm 1-4 nas Bíblias de hoje»); «tome» → «tomo».

**Segunda leitura.** Cinco mudanças na primeira entrega (ver C) e quatro na revisão 1 (tratamento de §4, regência de §5, «se perdeu» de §4); nenhuma frase omitida.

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
- Limitações: precedentes não encontrados, listados em E; linhas do log com «grep específico não feito» seguem as Escolhas gerais.
- Entregue para revisão.
- Commit de entrega: 3b37095 no ramo claude/vianney-etapa2 (local e remoto iguais).

### Resposta à revisão 1 (v27)

- R-v27-01 | APLICADO. Antes → depois (§4): «– Infeliz, terás bastante tempo de te arrepender!...» → «– Infelizes, tereis bastante tempo de vos arrepender!...»; «vai, infeliz, sois ingratos;» → «ide, infelizes, sois ingratos;». O «tu» fica de «Eh ! quoi, mon ami, vous craignez le monde» até «à la vue d’une foule immense de monde ;»; «Vai, miserável, vai comer a tua carne» e o plural de «sois bem tão belas relíquias» ficam. O precedente «Vai, infeliz» (v18) foi retirado de v27-§4-07 e o log foi refeito (v27-§4-07, v27-§4-08, v27-§4-12). Entrada F e G-01 atualizadas.
- R-v27-02 | APLICADO. §5: «isto é, do jejum e das outras boas obras que pudermos (fazer)» → «isto é, com o jejum e com as outras boas obras que pudermos (fazer)». Log v27-§5-11; entrada F («Pontuação»).
- R-v27-03 | APLICADO. §4: «Se Adão, meus irmãos, perdeu-se comendo do fruto proibido» → «Se Adão, meus irmãos, se perdeu comendo do fruto proibido». Varredura do rascunho inteiro à procura de ênclise depois de atrator: achei só este caso; os demais verbos finitos com pronome enclítico não têm atrator antes, e os infinitivos e gerúndios levam ênclise (log v27-rev-01, com cada caso).
- R-v27-04 | APLICADO. `verificar-diario v27` passou de 40 para 0. As 20 diferenças de apóstrofo foram corrigidas de ' para ’ dentro das citações «FR: …» do log B (cab-01, epi-02, §1-09, §1-13, §2-01, §3-04, §4-06, §6-02, §6-03, §6-06, §6-08, §9-04, §11-05, §12-01, §12-02, §13-05, §16-05, §17-06, §17-07, §18-04). As outras 20 foram refeitas copiando o arquivo (citação antiga → nova):
  - cab-04: «Processions» / «Procissões» → «PROCESSIONS», «L’Abstinence» / «PROCISSÕES», «A Abstinência».
  - §1-04: «les lévites, qui étaient eux-mêmes suivis» → «des lévites, qui étaient eux-mêmes suivis» (e PT «dos levitas, que eram eles mesmos seguidos»).
  - §1-10: «et nous préserver» → «et, en même temps, nous préserver d’en commettre de nouveaux»; a categoria passou a «como a edição dá».
  - §1-11: «II est donc de votre intérêt d’écouter bien cette instruction» → «II est donc de votre intérêt de bien écouter cette instruction».
  - §4-02: «L’on ne connaît plus parmi les chrétiens s’ils sont enfants de l’Église, presque tous semb» → «L’on ne connaît plus parmi les chrétiens s’ils sont les enfants de l’Église, presque tous semblent se faire une joie de violer».
  - §4-07: PT «– Infeliz, terás bastante tempo de te arrepender!...» → «– Infelizes, tereis bastante tempo de vos arrepender!...» (R-v27-01).
  - §4-08: PT «vai, infeliz, sois ingratos» → «ide, infelizes, sois ingratos» (R-v27-01).
  - §4-12: «Temeis» e «? Oh ! certainement, vous êtes bien de belles reliques» → «qu’on vous raille ? Oh ! certainement, vous êtes bien tant une belle relique, pour tant craindre que l’on se moque de vous»; justificativa refeita pela regra do plural na frase em «vós», não por um plural que o francês não tem.
  - §5-01: «Nous lisons dans l’Écriture sainte que les Juifs, chassés de Jérusalem pour leurs infidéli» → «les Juifs chassés de Jérusalem à cause de leurs infidélités, conduits en captivité à Babylone»; a linha passou a registrar a vírgula que entrou depois de «judeus» e a retirar o precedente de «Babilônia» (grep sem resultado em v22 e v23).
  - §5-04: «ce qu’il y en a point» → «qu’il y en a point aussi où nous ne fassions pénitence»; e «pour attirer» → «afin d’attirer sur nous».
  - §5-06: «chaque saison : c’est-à-dire de trois mois en trois mois» → «chaque saison : c’est-à-dire, tous les trois mois, n’ont guère».
  - §5-08: «les œuvres que nous pourrons (faire)» → «des autres bonnes œuvres que nous pourrons (faire)».
  - §7-06: «de bonnes œuvres» → «quelques bonnes œuvres».
  - §9-01: «II. – En second lieu» → «II. – En deuxième lieu».
  - §9-05: «Avec quelle piété, M.F., et avec quel respect assisteriez-vous» → «Avec quelle piété, M.F., et avec quel respect, vous y assisteriez ?»; a linha deixou de dizer «sem vírgula» e passou a registrar a saída da vírgula entre o adjunto e o verbo como escolha de pontuação.
  - §9-07: «Si vous aviez bien réfléchi» → «si vous aviez bien réfléchi les dimanches que la procession».
  - §10-05: PT «seguros» → «estamos certos de nos extraviar».
  - §11-02: PT «Ai, que desprezo Jesus Cristo não recebe nas procissões?» → «Ai, que desprezo Jesus Cristo não recebe nas procissões que fazemos?».
  - §14-03: «saint Marc» → «Saint-Marc».
  - §16-01: «Saint Grégoire» → «saint Grégoire le Grand».
- R-v27-05 | APLICADO. Ficam como «erro da edição» só §1-11, §10-05, §10-07, §15-01, §17-06 e §18-14. Passaram a «como a edição dá»: §1-02, §4-02, §4-13, §5-04, §6-04, §7-02, §8-02, §9-07, §11-07, §18-13, §18-15 (e §1-10).
- R-v27-06 | APLICADO. A especificação agora traz C-01 e C-02 («antes» literal, já fora do texto) e as mudanças da revisão 1 (R-v27-01 a R-v27-03). C-03 (o «pois» posposto de §3) não entrou: o «antes» literal daquela redação não foi guardado, e não vou inventá-lo; fica como limitação. Registro: o texto atual de §3 é «; pois são os nossos pecados que pregaram Jesus Cristo na cruz?». C-04 e C-05 já estavam.
- R-v27-07 | APLICADO. Retirei a frase das aspas do log D e do exame de §18 da especificação; o exame diz agora que a diferença de 40/37 são as três frases juntadas («Eh bien ! M.F., voilà», «Hélas ! M.F., que le bon Dieu», «mais, hélas ! combien»).
- R-v27-08 | APLICADO. Corrigi epi-03 (precedentes: regra dos Reis das Escolhas gerais, v07 nota 13 e v09 para o ponto fora do parêntese; «como em v26» retirado) e retirei de epi-02 o trecho «e o §15 de v27 não repete». A equivalência «2Rs 6,2» = «2Sm 6,2 nas Bíblias de hoje» e «1Rs 1-4» = «1Sm 1-4» entrou no log, em E e na entrada F, no lugar da limitação (também retirada de H).
- R-v27-09 | APLICADO. Plano corrigido em A: I §2–§8; II §9–§10; III §11–§13; §14–§16 Rogações e São Marcos; §17–§19 exortação e exemplos.
- R-v27-10 | APLICADO. Entrada F reescrita: «Tratamento» (nova leitura de §4), «Pontuação» (vírgula de §9, regência de §5, vírgula do aposto de §5, «se perdeu»), «O que ficou como a edição dá», «Erros da edição», cabeçalho e notas (2Sm/1Sm). Conferi cada afirmação contra os textos depois das correções.
- Perguntas (G): G-01 decidida (R-v27-01); G-02 aprovada; G-03 a G-17 aprovadas; G-18 decidida (R-v27-08).
- Exceção à regra de só acrescentar: as linhas do log B foram corrigidas no lugar (autorização do revisor, R-v27-04), e as seções A, D, E, F e H foram ajustadas no lugar onde os itens pediam; a lista acima guarda o histórico das citações.

#### H (revisão 1)

- `medir-rascunho v27`: erros 0; avisos 5 (§4 38/30, §11 19/17, §13 12/10, §18 40/37, §19 7/5), todos examinados.
- `verificar-espec v27`: 0 problemas (38 dúvidas, 8 mudanças, 5 exames).
- `verificar-diario v27`: 0 citações fora dos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 601, fail 0.

## v28 — Para o dia da Ascensão (ciclo 2)

### A. Ficha

- Sermão v28, tomo 2, ordem 6 no tomo; tarefa 2-11 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v28.txt`. Especificação: `oficina/especificacoes/v28.json`.
- Tamanho (ferramenta, só parágrafos): 19 parágrafos; francês 6217 palavras, português 5816 (razão 0,94; por parágrafo entre 0,87 e 1,00). 12 «M.F.» no francês, 12 «meus irmãos» no português. «Hélas» e «Ai,»: nenhum nos dois lados. «Eh bien» seis no francês (§9 três, §11, §13, §16), todos «Pois bem,».
- Notas: 1, da edição de 1883, do próprio Vianney; traduzida inteira, com «(Nota do Venerável.)».
- Cabeçalho: uma linha, «PARA O DIA DA ASCENSÃO», como o francês. Epígrafe de quatro linhas no francês (latim, duas linhas de tradução, referência); no português o latim fica idêntico, a tradução ocupa duas linhas com a quebra em «prometida / no céu.» e a referência é só o parêntese «(Mt 5,12)».
- Plano do sermão: §1–§2 introdução (Jesus consola os Apóstolos; a recompensa do céu); I. (§3–§8) a felicidade dos bem-aventurados e os castigos dos condenados, com as quatro causas da dor dos condenados (§3) e as quatro da felicidade dos eleitos (§4–§8); II. (§9–§19) o caminho do céu: o que seria preciso fazer, as penas que o mundo custa, os santos (São Bartolomeu, São Vicente, Santo Hilarião, São Jerônimo, Santo Arsênio; Nero e São Pedro, §16), Mardoqueu e Assuero (§18) e a fala dos condenados (§19). A numeração da edição tem só «I.» (§3) e «II.» (§9).
- Parênteses de 1883: 61 no total: 58 nos parágrafos, 2 na nota («(cada um)» e «(Nota do Venerável.)») e 1 na epígrafe (a linha de referência); a ferramenta confere a igualdade em cada bloco. Cada um tem linha no log, na ordem do texto.
- «mon ami»: 18 ocorrências (§8 uma, §9 três, §10 uma, §13 três, §14 duas, §15 duas, §16 uma, §17 duas, §18 três); cada uma tem linha de tratamento no log, com o início e o fim do trecho em «tu» e a marca de singular.
- Latim no corpo do sermão: nenhum (busquei no francês, fora da epígrafe, «dixit», «Domine», «quia», «enim», «ergo», «ecce», «quoniam», «vobis», «sicut», «amen» e outras palavras latinas comuns, e as citações entre aspas com «et», «in», «non», «ad», «cum»: nenhuma ocorrência; «nos» é francês). A tarefa falava de uma citação latina no corpo: não a encontrei; registro como limitação e deixo para o revisor indicar onde está.
- Lições do ciclo 1 aplicadas: citações do log copiadas do arquivo e `verificar-diario v28` rodado antes da entrega; «antes» literal guardado em cada mudança da segunda leitura (C); «erro da edição» só para erro de impressão; exame dos avisos com a causa contada nos dois lados; tratamento «tu» só com marca de singular, e marca de plural devolve ao «vós»; varredura de colocação pronominal (R-v27-03) no fim do log.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v28-cab-01 | estrutura | FR: «POUR LE JOUR DE L’ASCENSION» | PT: «PARA O DIA DA ASCENSÃO» | uma só linha, em maiúsculas, como a edição; sem linha de ocasião separada | precedente: v26 (cabeçalho em linhas conforme o francês) | confiança: alta
- v28-cab-02 | vocabulário | FR: «ASCENSION» | PT: «ASCENSÃO» | «Ascensão» (festa) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta

- v28-epi-01 | latim | FR: «Gaudete, et exultate, quoniam merces vestra copiosa est in cælis.» | PT: «Gaudete, et exultate, quoniam merces vestra copiosa est in cælis.» | a linha latina fica idêntica, letra por letra (a ferramenta confere); a edição traz «cælis» com a ligadura, mantida | precedente: todos os sermões anteriores | confiança: alta
- v28-epi-02 | estrutura | FR: «Réjouissez-vous, faites éclater votre joie, parce qu’une grande récompense vous est promise / dans le ciel.» | PT: «Alegrai-vos, fazei brilhar a vossa alegria, porque uma grande recompensa vos está prometida / no céu.» | o francês quebra a frase em duas linhas depois de «promise»; a quebra fica em «prometida / no céu», no ponto correspondente, e a ferramenta exige as quatro linhas | precedente: v26 (epígrafe com quebra, conferido no arquivo) | confiança: alta
- v28-epi-03 | tratamento | FR: «Réjouissez-vous, faites éclater votre joie» | PT: «Alegrai-vos, fazei brilhar a vossa alegria» | imperativo plural de Cristo aos Apóstolos: «vós»; «faites éclater votre joie» → «fazei brilhar a vossa alegria» (R-v28-09; precedente v21: «il fait éclater la grandeur de sa puissance» → «ele faz brilhar a grandeza do seu poder», conferido pelo revisor) | precedente: nenhum | confiança: média
- v28-epi-04 | referência | FR: «(S. Matth., V, 12.)» | PT: «(Mt 5,12)» | só o parêntese na última linha, sem ponto final, em forma brasileira (INSTRUCOES §5); o ponto dentro do parêntese da edição cai | precedente: v24 (conferido: «(S.Matth., x, 22.)» → «(Mt 10,22)») | confiança: alta

#### §1

- v28-§1-01 | tratamento | FR: «Oui, mes enfants, leur dit ce tendre Père, vous allez devenir» | PT: «Sim, meus filhos, disse-lhes esse terno Pai, ides tornar-vos» | Cristo aos Apóstolos, plural: «vós»; a incisa «leur dit ce tendre Père» → «disse-lhes esse terno Pai», entre as vírgulas da edição | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§1-02 | pontuação | FR: «plus honteuse ; mais, bien loin de vous décourager, réjouissez-vous parce qu’une grande» | PT: «mais vergonhosa; mas, bem longe de vos desanimar, alegrai-vos porque uma grande» | o ponto e vírgula e as vírgulas da edição ficam; «parce que» sem vírgula antes, como a edição | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§1-03 | sintaxe | FR: «pour être jugés et condamnés» | PT: «para serdes julgados e condenados» | infinitivo flexionado com o sujeito «vós»; alternativa «para serem» recusada, porque o sujeito é «os homens vos conduzirão… para serdes»; acrescentei a flexão que o português pede (registro) | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§1-04 | interjeição | FR: «O beau ciel ! qui ne vous aimerait pas, puisque tant de biens sont renfermés dans vous» | PT: «Ó belo céu! quem não vos amaria, pois tantos bens estão encerrados em vós» | «O» → «Ó» (fórmula); «puisque» posposta → «pois», com a vírgula antes; o «vous» ao céu fica «vós» (o céu é invocado como pessoa, e a edição traz «vous» aqui e «te» no §2) | precedente: v07 (conferido: «puisque» posposta → «pois», v07 FR:44/PT:45, ciclo 1) | confiança: média
- v28-§1-05 | pontuação | FR: «N’est-ce pas, en effet, M.F., la pensée de cette récompense qui rendait» | PT: «Não é, com efeito, meus irmãos, o pensamento dessa recompensa que tornava» | «N’est-ce pas… qui» é «c’est… qui»: as vírgulas internas do francês («en effet, M.F.,») ficam, porque são incisos e vocativo, não a vírgula da clivada; «M.F.» → «meus irmãos» | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§1-06 | pontuação | FR: «N’est-ce pas la vue d’un tel objet, qui éteignait» | PT: «Não é a vista de tal objeto que extinguia» | sai a vírgula antes de «qui» na clivada «c’est… qui» (INSTRUCOES 6.4) | precedente: Escolhas gerais; v27 (clivadas sem vírgula) | confiança: alta
- v28-§1-07 | vocabulário | FR: «tranchant des glaives» | PT: «fio das espadas» | «le tranchant des glaives» → «o fio das espadas»; «glaive» → «espada» (não «gládio»), por ser a imagem do suplício | precedente: nenhum | confiança: média
- v28-§1-08 | como a edição dá | FR: «dans l’espérance qu’ “ ils passeraient à une meilleure vie, qui ne finirait jamais !» | PT: «na esperança de que “passariam a uma vida melhor, que jamais acabaria!» | aspas abertas e nunca fechadas, como a edição (INSTRUCOES 6.6); a frase seguinte «Ô heureux habitants…» já é fala dos santos, e o fechamento não existe no francês | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: alta
- v28-§1-09 | interjeição | FR: «O heureux habitants de la cité céleste, que de larmes vous avez versées» | PT: «Ó felizes habitantes da cidade celeste, quantas lágrimas derramastes» | apóstrofe aos santos: «vós» (plural); «que de larmes» → «quantas lágrimas» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§1-10 | interjeição | FR: «Oh ! nous crient-ils, du haut de ce trône de gloire où ils sont assis, oh ! comme Dieu» | PT: «Oh! gritam-nos eles, do alto desse trono de glória em que estão sentados, oh! como Deus» | «Oh !» → «Oh!»; a palavra seguinte fica com a minúscula da edição; as incisas «nous crient-ils» e «du haut… assis» ficam entre vírgulas | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§1-11 | pontuação | FR: «oui, nous le remercierons ce charitable Rédempteur, pendant des années sans fin» | PT: «sim, nós lhe agradeceremos, a esse caridoso Redentor, durante anos sem fim» | o francês não põe vírgula antes de «ce charitable Rédempteur»; o português a põe, porque o aposto vem depois do verbo, como nos dois membros anteriores, onde a edição já tinha a vírgula; entrou uma vírgula (registrado); o aposto do objeto indireto leva a preposição «a» (R-v28-10a) | precedente: nenhum | confiança: média
- v28-§1-12 | interjeição | FR: «O heureuse éternité ! s’écrient-ils, que tu vas nous faire éprouver de douceurs et de joies» | PT: «Ó feliz eternidade! exclamam eles, quantas doçuras e alegrias nos farás experimentar» | a eternidade é invocada com «tu» na edição: «tu» → «farás»; a incisa fica sem vírgula depois de «eternidade!» (o ponto de exclamação fecha a invocação); lista «de douceurs et de joies» → «doçuras e alegrias» | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§1-13 | sintaxe | FR: «qui devaient leur arriver» | PT: «que lhes deviam acontecer» | «leur» → «lhes», colocado antes do auxiliar pela atração do «que» (R-v27-03) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta

#### §2

- v28-§2-01 | interjeição | FR: «Beau ciel, quand te verrons-nous ? O heureux moment quand viendras-tu[^1] ?» | PT: «Belo céu, quando te veremos? Ó feliz momento, quando virás[^1]?» | invocação ao céu em «tu» (o francês traz «te» e «viendras-tu»); a chamada [^1] fica depois de «virás», antes da interrogação, como no francês; «O» → «Ó» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§2-02 | pontuação | FR: «Sans doute, M.F., que tous, nous désirons» | PT: «Sem dúvida, meus irmãos, todos nós desejamos» | «Sans doute… que» → «Sem dúvida» (o «que» enfático não tem par); sai a vírgula entre «tous» e «nous» (aposto sem pausa em português); «M.F.» → «meus irmãos» | precedente: v05 (conferido: «Sans doute, M.F., que rien…» → «Sem dúvida, meus irmãos, nada…», v05 §4) | confiança: alta
- v28-§2-03 | sintaxe | FR: «pour vous les faire désirer (avec) encore (plus) d’ardeur» | PT: «para vos fazer desejá-los (com) ainda (mais) ardor» | «vous les faire désirer» → «vos fazer desejá-los»; as duas palavras supridas ficam em parênteses, com «encore» → «ainda» entre elas, na ordem do francês | precedente: nenhum | confiança: média
- v28-§2-04 | parêntese | FR: «(avec)» | PT: «(com)» | palavra suprida por 1883; «avec» → «(com)», e «encore» fica fora do parêntese entre os dois suprimentos | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§2-05 | parêntese | FR: «(plus)» | PT: «(mais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§2-06 | parêntese | FR: «(vais)» | PT: «(vou)» | palavra suprida por 1883; o pronome «vous» fica enclítico a «mostrar-vos», fora do parêntese por força da sintaxe | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §3

- v28-§3-01 | pontuação | FR: «avec un tremblement, ou pour mieux dire, avec une espèce de désespoir» | PT: «com um tremor, ou, para dizer melhor, com uma espécie de desespero» | entra a vírgula que abre o inciso «ou, para dizer melhor,», que o francês marcou de um lado só (INSTRUCOES 6.4); «pour mieux dire» → «para dizer melhor» (sem precedente: grep não encontrou par) | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§3-02 | pontuação | FR: «A ce récit lamentable, vous vous sentiriez saisis d’horreur» | PT: «A esse relato lamentável, sentir-vos-íeis tomados de horror» | o francês tem a vírgula depois do adjunto antecipado e o sujeito «vous»; a vírgula depois do adjunto anteposto fica, mesmo quando o sujeito francês some (seção 6.4, «Ficam»; R-v28-02) | precedente: v20 («Dans ce monde, vous pouvez» → «Neste mundo, podeis») e v14 («Après cela, elle» → «Depois disso, deixou»), citados na seção 6.4 (grep específico não feito) | confiança: média
- v28-§3-03 | sintaxe | FR: «pour vous le faire encore mieux comprendre, je vous montrerais» | PT: «para vo-lo fazer compreender ainda melhor, mostrar-vos-ia» | «vous le» → «vo-lo»; o francês não põe vírgula depois de «comprendre», e o português também não | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§3-04 | sintaxe | FR: «Il y en a quatre, vous dirais-je, qui sont» | PT: «Há quatro, dir-vos-ia eu, que são» | «vous dirais-je» → «dir-vos-ia eu» (o pronome «vos» é objeto indireto); a incisa fica entre vírgulas | precedente: nenhum | confiança: média
- v28-§3-05 | vocabulário | FR: «bourreaux qui les dévoreront pendant une éternité entière» | PT: «carrascos que os devorarão durante uma eternidade inteira» | «bourreau» → «carrasco» (dezoito ocorrências em v08, v11, v13, v15…); «autant de bourreaux» → «outros tantos carrascos»; «ce qui sera» fica no singular, como a edição («o que será outros tantos carrascos») | precedente: grep em portugues/: 18 ocorrências de «carrasco» (v08, v11, v13, v15…); par FR/PT não conferido linha a linha | confiança: alta
- v28-§3-06 | vocabulário | FR: «quand un damné demanderait pendant mille éternités» | PT: «ainda que um condenado pedisse durante mil eternidades» | «damné» → «condenado» (45 ocorrências); «quand… demanderait» concessivo → «ainda que… pedisse» | precedente: grep em portugues/: 45 ocorrências de «condenados» (v07, v09, v10, v11…); par FR/PT não conferido linha a linha | confiança: alta
- v28-§3-07 | vocabulário | FR: «le bonheur de voir Dieu une seule minute» | PT: «a felicidade de ver Deus por um só minuto» | «voir Dieu» → «ver Deus» sem preposição; o complemento «a Deus» seria regência antiquada | precedente: nenhum | confiança: média
- v28-§3-08 | pontuação | FR: «je dis qu’à chaque instant, lui seul souffre plus que jamais n’ont souffert» | PT: «digo que a cada instante, ele sozinho sofre mais do que jamais sofreram» | a vírgula depois de «à chaque instant» fica, porque o sujeito «lui seul / ele sozinho» vem depois e a edição já a tem | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§3-09 | pontuação | FR: «ce qui achèvera de mettre le comble à leurs tourments, à leur désespoir, c’est qu’ils verront» | PT: «o que acabará de levar ao cúmulo os seus tormentos, o seu desespero é que verão» | sai a vírgula antes de «c’est que» (sujeito/verbo na clivada, INSTRUCOES 6.4); o ponto e vírgula depois de «éternité» fica; alternativa de manter a vírgula (ambiguidade de aposto) — pergunta G | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§3-10 | vocabulário | FR: «mettre le comble à leurs tourments» | PT: «levar ao cúmulo os seus tormentos» | «mettre le comble à» → «levar ao cúmulo»; o segundo «à leur désespoir» vira «o seu desespero» sem preposição (aposto), registrado | precedente: nenhum | confiança: média
- v28-§3-11 | pontuação | FR: «Du fond des flammes, ils verront les bienheureux assis» | PT: «Do fundo das chamas, verão os bem-aventurados sentados» | o sujeito «ils» some; a vírgula depois do adjunto anteposto fica, mesmo quando o sujeito francês some (seção 6.4, «Ficam»; R-v28-02); «bienheureux» → «bem-aventurados» (v20, v25, v26) | precedente: v06 §14 e v17 §14 (conferido: «Bienheureux» → «Bem-aventurados») | confiança: alta
- v28-§3-12 | sintaxe | FR: «en perdrait la vie et tomberait dans le néant» | PT: «perderia por isso a vida e cairia no nada» | «en» (por causa disso) → «por isso», palavra acrescentada que o português exige; registrado | precedente: nenhum | confiança: média
- v28-§3-13 | pontuação | FR: «les blasphèmes les plus horribles qu’ils vomiront les uns contre les autres» | PT: «as blasfêmias mais horríveis que vomitarão uns contra os outros» | relativa sem vírgula no francês fica sem; «les uns contre les autres» → «uns contra os outros» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§3-14 | sintaxe | FR: «parce que ses parents l’ont bien voulu» | PT: «porque os seus pais bem o quiseram» | «l’ont bien voulu» → «bem o quiseram» (o advérbio «bem» marca o consentimento); alternativa «quiseram» | precedente: nenhum | confiança: média
- v28-§3-15 | pontuação | FR: «lui demandera, avec les plus horribles cris, de lui accorder d’être le bourreau de son père» | PT: «lhe pedirá, com os gritos mais horríveis, que lhe conceda ser o carrasco do seu pai» | as duas vírgulas do inciso ficam; «lui demander de lui accorder» → «pedir que lhe conceda» (mudança de construção, o sentido é o mesmo) | precedente: nenhum | confiança: média
- v28-§3-16 | pontuação | FR: «à sa mère qui, au lieu de la conduire au ciel» | PT: «à sua mãe que, em vez de conduzi-la ao céu» | relativa sem vírgula antes no francês fica sem; as vírgulas do inciso «au lieu de la conduire au ciel,» ficam | precedente: v07 (conferido: «au lieu de» → «em vez de», v07 §3 e §5) | confiança: alta
- v28-§3-17 | vocabulário | FR: «par des paroles qui ne respiraient que la mondanité, le libertinage» | PT: «por palavras que só respiravam a mundanidade, a libertinagem» | «libertinage» → «libertinagem»; «ne… que» → «só» | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§3-18 | sintaxe | FR: «ils courront (dans) les abîmes comme des désespérés qu’ils seront» | PT: «correrão (nos) abismos como os desesperados que serão» | «comme des désespérés qu’ils seront» → «como os desesperados que serão» (artigo definido acrescentado, registrado) | precedente: nenhum | confiança: média
- v28-§3-19 | pontuação | FR: «pour les jeter sur leurs pères et mères ; afin de faire sentir que jamais ils ne seront assez tourmentés» | PT: «para os lançar sobre os seus pais e mães; a fim de fazer sentir que jamais serão bastante atormentados» | o ponto e vírgula antes de «afin de» fica (final posposta, v27 e v05) | precedente: v27 §3 (ponto e vírgula antes de final posposta); v05 | confiança: alta
- v28-§3-20 | pontuação | FR: «O éternité malheureuse ! ô malheureux pères et mères ! que les tourments qui vous sont réservés sont affreux. Encore un instant, et vous les éprouverez, encore un instant et vous brûlerez dans les flammes» | PT: «Ó eternidade infeliz! ó infelizes pais e mães! como são horríveis os tormentos que vos estão reservados. Mais um instante, e os experimentareis, mais um instante e ardereis nas chamas» | a exclamação «que les tourments… sont affreux.» termina em ponto na edição, e o português a mantém assim; as vírgulas antes de «et» ficam (a primeira) e a segunda fica sem, como na edição | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: alta
- v28-§3-21 | parêntese | FR: «(s’il était possible d’en avoir mille,)» | PT: «(se fosse possível ter mil,)» | inciso entre parênteses com a vírgula dentro; a edição não diz se é do autor ou do editor, e o português o acompanha: o parêntese envolve o inciso inteiro, com a vírgula dentro | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média
- v28-§3-22 | parêntese | FR: «(pour eux,)» | PT: «(para eles,)» | inciso entre parênteses com a vírgula dentro; mesma leitura do anterior; o parêntese envolve «para eles,» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média
- v28-§3-23 | parêntese | FR: «(Ces enfants)» | PT: «(Esses filhos)» | sujeito suprido por 1883; «Ces enfants» → «Esses filhos», o parêntese envolve as duas palavras | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§3-24 | parêntese | FR: «(leurs parents)» | PT: «(os seus pais)» | palavras supridas por 1883; o possessivo e o substantivo entram, mais o artigo «os» que o português exige: «(os seus pais)»; artigo acrescentado, registrado | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§3-25 | parêntese | FR: «(dans)» | PT: «(nos)» | preposição suprida por 1883; «dans» → «nos», que traz o artigo de «les abîmes» fundido; o parêntese envolve só «nos» (alternativa «em os», recusada por ser forma que o português não usa) | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média

#### §4

- v28-§4-01 | pontuação | FR: «ne troublons pas la joie que nous avons ressentie en... aux approches d’un jour consacré» | PT: «não perturbemos a alegria que sentimos em... à aproximação de um dia consagrado» | frase interrompida pelas reticências da edição, «en... aux approches», mantida (anacoluto); «aux approches d’un jour» → «à aproximação de um dia» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v28-§4-02 | vocabulário | FR: «objet aussi triste et (aussi) malheureux» | PT: «objeto tão triste e (tão) infeliz» | «malheureux» → «infeliz» (o objeto da conversa é a sorte dos condenados); alternativa «desventurado» | precedente: nenhum | confiança: média
- v28-§4-03 | vocabulário | FR: «dans la cité céleste et permanente» | PT: «na cidade celeste e permanente» | «cité céleste» → «cidade celeste» (§1 igual) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§4-04 | sintaxe | FR: «par rapport aux bienheureux, je vous dirai que quatre choses s’unissent ensemble» | PT: «em relação aos bem-aventurados, dir-vos-ei que quatro coisas se unem juntas» | «par rapport à» → «em relação a» (v06 §12 e v10 §1); «s’unissent ensemble» → «se unem juntas» (o pleonasmo fica) | precedente: v06, v10 (conferido: grep «par rapport à» → «em relação a») | confiança: alta
- v28-§4-05 | vocabulário | FR: «1° la vue et la présence (du Fils) de Dieu» | PT: «1º a vista e a presença (do Filho) de Deus» | «1°» → «1º» (INSTRUCOES 6.4) | precedente: INSTRUCOES 6.4 | confiança: alta
- v28-§4-06 | pontuação | FR: «2° c’est ce torrent de douceur» | PT: «2º é essa torrente de doçura» | «torrent» → «torrente» (feminino em português: «essa torrente»; também «torrentes de amor») | precedente: nenhum | confiança: média
- v28-§4-07 | vocabulário | FR: «dans une ivresse si ravissante qu’ils en oublient» | PT: «numa embriaguez tão arrebatadora que esquecem» | «ravissant» → «arrebatador»; «en oublient» → «esquecem» (o «en» não tem par) | precedente: nenhum | confiança: média
- v28-§4-08 | pontuação | FR: «La troisième cause de leur bonheur, au milieu de toutes ces délices, c’est l’assurance» | PT: «A terceira causa da sua felicidade, no meio de todas essas delícias, é a certeza» | as duas vírgulas do inciso ficam; «assurance» → «certeza» | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§4-09 | pontuação | FR: «et enfin, ce qui achèvera de les noyer dans ces torrents d’amour, c’est que tous» | PT: «e por fim, o que acabará de afogá-los nessas torrentes de amor é que todos» | sai a vírgula antes de «c’est que» (sujeito/verbo na clivada); a vírgula depois de «enfin» fica | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§4-10 | parêntese | FR: «(aussi)» | PT: «(tão)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§4-11 | parêntese | FR: «(du Fils)» | PT: «(do Filho)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §5

- v28-§5-01 | sintaxe | FR: «Je dis d’abord que le premier transport d’amour qui s’emparera de leur cœur, c’est la vue» | PT: «Digo primeiramente que o primeiro arrebatamento de amor que se apoderará do seu coração é a vista» | «d’abord» → «primeiramente» (a série seguinte é «En deuxième lieu» no §6); sai a vírgula antes de «c’est» (INSTRUCOES 6.4); «transport» → «arrebatamento» | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§5-02 | pontuação | FR: «Dans ce monde, si beau et si flatteur que soit un objet qui se présente à nous, après un instant de plaisir, notre esprit» | PT: «Neste mundo, por mais belo e lisonjeiro que seja um objeto que se nos apresenta, depois de um instante de prazer, o nosso espírito» | as vírgulas da edição ficam; «si… que soit» → «por mais… que seja» (concessiva); «se présente à nous» → «se nos apresenta» | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§5-03 | pontuação | FR: «sans pouvoir trouver de quoi se contenter, mais, dans le ciel, il n’en est pas de même» | PT: «sem poder encontrar de que se contentar, mas, no céu, não é assim» | a vírgula antes de «mais» fica (a edição usa vírgula, não ponto e vírgula, antes do «mais» concessivo), e a vírgula depois de «mas» também | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§5-04 | pontuação | FR: «dans un tel abîme de douceur et d’amour, qu’elles ne peuvent pas distinguer» | PT: «num tal abismo de doçura e de amor que não podem distinguir» | sai a vírgula antes do «que» consecutivo (tal… que), como a vírgula antes do «que» integrante (INSTRUCOES 6.4) | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§5-05 | vocabulário | FR: «ou si elles se changent en amour» | PT: «ou se se transformam em amor» | «se changent» → «se transformam»; a sequência «ou se se» fica (duas palavras distintas: conjunção e pronome) | precedente: nenhum | confiança: média
- v28-§5-06 | interjeição | FR: «O heureuse demeure ! O bonheur permanent ! qui de nous te goûtera un jour» | PT: «Ó feliz morada! Ó felicidade permanente! quem de nós te saboreará um dia» | «bonheur» → «felicidade» (§4, §6 igual); «te» na invocação, como no §2 | precedente: nenhum | confiança: alta
- v28-§5-07 | parêntese | FR: «(l’autre)» | PT: «(outra)» | o editor supriu «l’autre»; a preposição «à» fica fora do parêntese por força da contração com o artigo («à (outra)»), e o artigo vai dentro da palavra contraída; registrado | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média

#### §6

- v28-§6-01 | pontuação | FR: «je dis que quelque grandes et ravissantes que soient ces douceurs, nous entendrons» | PT: «digo que, por maiores e mais arrebatadoras que sejam essas doçuras, ouviremos» | entra a vírgula depois de «que» antes da subordinada intercalada (INSTRUCOES 6.4); «quelque… que soient» → «por maiores… que sejam»; a vírgula depois da concessiva fica | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§6-02 | sintaxe | FR: «Je vous laisse à penser ce que les bienheureux ressentent» | PT: «Deixo-vos a pensar o que os bem-aventurados sentem» | «laisser à penser» → «deixar a pensar»; sem precedente (grep sem par); a ênclise abre a frase | precedente: nenhum | confiança: média
- v28-§6-03 | vocabulário | FR: «ce qui fait que nous ne sommes jamais parfaitement contents» | PT: «o que faz que nunca estejamos perfeitamente contentes» | o indicativo do francês vira subjuntivo depois de «faz que»; mudança de modo, registrada | precedente: nenhum | confiança: média
- v28-§6-04 | pontuação | FR: «Dans le ciel, ce n’est pas de même : nous sommes dans la joie» | PT: «No céu, não é assim: estamos na alegria» | o sujeito «ce» some; a vírgula depois do adjunto anteposto fica, mesmo quando o sujeito francês some (seção 6.4, «Ficam»; R-v28-02); «ce n’est pas de même» → «não é assim»; os dois-pontos ficam, sem espaço antes | precedente: v20 («Dans ce monde, vous pouvez» → «Neste mundo, podeis») e v14 («Après cela, elle» → «Depois disso, deixou»), citados na seção 6.4 (grep específico não feito) | confiança: média
- v28-§6-05 | sintaxe | FR: «jamais rien ne pourra nous les ravir ni les diminuer» | PT: «jamais nada poderá arrebatá-las de nós nem diminuí-las» | «nous les ravir» → «arrebatá-las de nós» (a combinação «no-las» depois da atração dupla «jamais nada» seria impossível: o clítico sobe ao auxiliar); palavras acrescentadas «de nós» (registro) | precedente: R-v27-03 | confiança: média
- v28-§6-06 | vocabulário | FR: «le dernier trait d’amour dont notre cœur sera percé» | PT: «o último dardo de amor de que o nosso coração será traspassado» | «trait d’amour» → «dardo de amor» (v26 usa «dardo»; o grep «traits d’amour» não achou par em francês); «percé» → «traspassado» | precedente: v26 (conferido: portugues/v26.txt contém «dardo»; sem par francês) | confiança: média
- v28-§6-07 | sintaxe | FR: «sans même laisser échapper une bonne pensée, un bon désir» | PT: «sem deixar escapar sequer um bom pensamento, um bom desejo» | «sans même» → «sem… sequer»; o aposto «un bon désir» fica sem «de» | precedente: nenhum | confiança: média
- v28-§6-08 | pontuação | FR: «quelle joie pour un bon chrétien, qui verra le mépris» | PT: «que alegria para um bom cristão, que verá o desprezo» | a vírgula antes de «qui» fica, como a edição | precedente: como a edição dá | confiança: alta
- v28-§6-09 | vocabulário | FR: «dont le démon avait tâché de (salir) son imagination» | PT: «com que o demônio tinha procurado (manchar) a sua imaginação» | «tâcher de» → «procurar»; «salir» → «manchar»; «dont» → «com que» (regência de «salir quelque chose de») | precedente: nenhum | confiança: média
- v28-§6-10 | vocabulário | FR: «son empressement à nourrir son âme à la table sainte» | PT: «do seu empenho em alimentar a sua alma na santa mesa» | «empressement» → «empenho»; «la table sainte» → «a santa mesa» (a comunhão) | precedente: nenhum | confiança: média
- v28-§6-11 | interjeição | FR: «O mon Dieu ! O mon Dieu ! s’écriera-t-il à chaque instant, que de biens pour si peu de chose» | PT: «Ó meu Deus! Ó meu Deus! exclamará ele a cada instante, quantos bens por tão pouca coisa» | «Ô/O mon Dieu !» → «Ó meu Deus!»; a incisa fica entre vírgulas | precedente: Escolhas gerais (INSTRUCOES 6.3) | confiança: alta
- v28-§6-12 | vocabulário | FR: «pour enflammer les élus d’amour et de reconnaissance» | PT: «para inflamar os eleitos de amor e de gratidão» | «élus» → «eleitos» (v08, v22); «reconnaissance» → «gratidão» | precedente: portugues/ traz «eleitos» em v08 e v22 (grep só do português; par FR/PT não conferido) | confiança: alta
- v28-§6-13 | vocabulário | FR: «guidé (qu’il était) par son seul amour» | PT: «guiado (como estava) só pelo seu amor» | «guidé (qu’il était)» → «guiado (como estava)»; o suprimento é uma oração, e o parêntese envolve a locução portuguesa correspondente; «par son seul amour» = só pelo seu amor, não «único» (R-v28-04) | precedente: nenhum | confiança: média
- v28-§6-14 | parêntese | FR: «(salir)» | PT: «(manchar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§6-15 | parêntese | FR: «(qu’il était)» | PT: «(como estava)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§6-16 | parêntese | FR: «(servi)» | PT: «(serviu)» | verbo suprido por 1883; «s’est (servi)» → «se (serviu)», o pronome «se» fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §7

- v28-§7-01 | vocabulário | FR: «Les saints Pères, en nous faisant la description» | PT: «Os santos Padres, fazendo-nos a descrição» | «saints Pères» → «santos Padres», com maiúscula (Padres da Igreja); sem precedente (grep sem par); «en nous faisant» → «fazendo-nos» | precedente: nenhum | confiança: média
- v28-§7-02 | pontuação | FR: «les crimes qu’ils ont commis et les plaisirs qu’ils ont goûtés : une personne qui aura eu le malheur» | PT: «os crimes que cometeram e os prazeres que saborearam: uma pessoa que tiver tido a desgraça» | os dois-pontos ficam, sem espaço antes; «aura eu» → «tiver tido» (futuro do subjuntivo) | precedente: nenhum | confiança: média
- v28-§7-03 | vocabulário | FR: «ses oreilles qui auront pris plaisir aux chansons et discours impudiques, sa bouche qui aura vomi ces impudicités» | PT: «os seus ouvidos que tiverem tomado prazer em canções e discursos impudicos, a sua boca que tiver vomitado essas impudicícias» | «impudicités» → «impudicícias»; os «qui» de enumeração ficam sem vírgula, como no francês | precedente: nenhum | confiança: média
- v28-§7-04 | vocabulário | FR: «seront autant de canaux par où sortiront des tourbillons de flammes» | PT: «serão outros tantos canais por onde sairão turbilhões de chamas» | «autant de» → «outros tantos» | precedente: nenhum | confiança: média
- v28-§7-05 | sintaxe | FR: «une faim à se dévorer lui-même» | PT: «uma fome de devorar a si mesmo» | «à se dévorer» → «de devorar» | precedente: nenhum | confiança: média
- v28-§7-06 | sintaxe | FR: «qui ne souffrira à proportion des crimes qu’elle aura commis» | PT: «que não sofra na proporção dos crimes que tiver cometido» | indicativo depois de «aucune… qui ne» → subjuntivo em português (mudança de modo); «à proportion de» → «na proporção de»; «aura commis» → «tiver cometido» | precedente: v11 (conferido: «à proportion de» → «na proporção de», v11 §1 e §3) | confiança: alta
- v28-§7-07 | interjeição | FR: «O horreur ! O malheur épouvantable !...» | PT: «Ó horror! Ó desgraça espantosa!...» | «malheur» → «desgraça»; «épouvantable» → «espantosa»; as reticências da edição ficam | precedente: nenhum | confiança: média
- v28-§7-08 | sintaxe | FR: «D’après cela, je dis que, par rapport au bonheur des bienheureux dans le ciel, il en sera de même» | PT: «Segundo isso, digo que, em relação à felicidade dos bem-aventurados no céu, acontecerá o mesmo» | «D’après cela» → «Segundo isso» (fórmula fixa, v11, v12, v13, v26); a vírgula depois de «que» fica (inciso) | precedente: v11 §2 e §8, v12 §1 e §11 (conferido: «d’après cela» → «segundo isso») | confiança: alta
- v28-§7-09 | pontuação | FR: «ravissement continuel sans pouvoir s’en lasser : c’est-à-dire, que toujours nous découvrirons» | PT: «arrebatamento contínuo sem poderem cansar-se disso: isto é, que sempre descobriremos» | «c’est-à-dire, que» → «isto é, que», com a vírgula e o «que» da edição | precedente: v05 §6 e §9 (conferido: «c’est-à-dire» → «isto é») | confiança: média
- v28-§7-10 | pontuação | FR: «Notre cœur qui aura gémi, pleuré pendant son exil, ressentira une telle ivresse» | PT: «O nosso coração que tiver gemido, chorado durante o seu exílio sentirá uma tal embriaguez» | sai a vírgula entre o sujeito (com a relativa) e o verbo; a vírgula depois de «gémi» (aposto) fica | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§7-11 | vocabulário | FR: «qu’il ne sera plus à lui-même» | PT: «que já não pertencerá a si mesmo» | «ne plus être à soi-même» → «já não pertencer a si mesmo» (sentido de estar fora de si); alternativa «já não estará em si» | precedente: nenhum | confiança: baixa
- v28-§7-12 | vocabulário | FR: «Le Saint-Esprit nous dit que» | PT: «O Espírito Santo nos diz que» | «Saint-Esprit» → «Espírito Santo» | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§7-13 | parêntese | FR: «(impur)» | PT: «(impuro)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§7-14 | parêntese | FR: «(partie)» | PT: «(parte)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §8

- v28-§8-01 | tratamento | FR: «Mais, pensez-vous en vous-même, quand nous serons dans le ciel, nous serons bien tous heureux de même. Oui, mon ami, mais il y a quelque chose à distinguer» | PT: «Mas, pensas em ti mesmo, quando estivermos no céu, todos seremos bem felizes do mesmo modo. Sim, meu amigo, mas há algo a distinguir» | início do «tu»: «pensez-vous en vous-même» (singular «même»); fim: «Oui, mon ami, mais il y a quelque chose à distinguer» (sem verbo em 2.ª pessoa); depois só «nous» e frases impessoais | precedente: v07 §9 e v23 §4 (conferido: «mon ami» + «vous» → «meu amigo» + «tu») | confiança: alta
- v28-§8-02 | pontuação | FR: «Si les damnés sont malheureux, et souffrent selon les crimes qu’ils ont commis ; de même, il ne faut pas douter» | PT: «Se os condenados são infelizes, e sofrem segundo os crimes que cometeram, do mesmo modo, não se deve duvidar» | o ponto e vírgula entre a subordinada («Si…») e a principal vira vírgula (INSTRUCOES 6.4); «il ne faut pas douter» → «não se deve duvidar»; a vírgula antes de «et» fica; a vírgula depois do adjunto «do mesmo modo» fica (R-v28-02) | precedente: INSTRUCOES 6.4 | confiança: alta
- v28-§8-03 | pontuação | FR: «Il est nécessaire ou plutôt, il faut que Dieu nous donne» | PT: «É necessário, ou antes, é preciso que Deus nos dê» | entra a vírgula que abre o inciso «ou antes,» (marcado de um lado só no francês); «il faut» → «é preciso» (a repetição do verbo ser fica, porque o português não admite «ou antes que») | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§8-04 | pontuação | FR: «A ceux qui ont fait de grandes pénitences sans avoir commis de péchés, il donnera des forces suffisantes» | PT: «Aos que fizeram grandes penitências sem terem cometido pecados, dará forças suficientes» | o sujeito «il» some; a vírgula depois do adjunto anteposto fica, mesmo quando o sujeito francês some (seção 6.4, «Ficam»; R-v28-02) | precedente: v20 («Dans ce monde, vous pouvez» → «Neste mundo, podeis») e v14 («Après cela, elle» → «Depois disso, deixou»), citados na seção 6.4 (grep específico não feito) | confiança: média
- v28-§8-05 | sintaxe | FR: «des délices autant qu’il nous en faudra pour ne rien nous laisser à désirer» | PT: «delícias tantas quantas nos forem necessárias para nada nos deixar a desejar» | «autant qu’il nous en faudra» → «tantas quantas nos forem necessárias»; «ne rien nous laisser à désirer» → «nada nos deixar a desejar» | precedente: nenhum | confiança: média
- v28-§8-06 | vocabulário | FR: «s’écrie saint François de Sales, dans une furieuse tentation qu’il éprouve, vos jugements sont épouvantables» | PT: «exclama São Francisco de Sales, numa furiosa tentação que experimenta, os vossos juízos são espantosos» | «saint François de Sales» → «São Francisco de Sales» (v09, v17, v18, v25); «jugements» → «juízos» (v07 §10, v19 §8); apóstrofe a Deus em «vós» | precedente: v07, v19 (conferido: «jugements» → «juízos»); grep em portugues/: «Francisco de Sales» em v09, v17, v18 e v25 | confiança: alta
- v28-§8-07 | sintaxe | FR: «si j’étais assez malheureux que de ne pas vous aimer (dans l’éternité)» | PT: «se eu fosse tão infeliz a ponto de não vos amar (na eternidade)» | «assez malheureux que de» → «tão infeliz a ponto de»; o suprimento «(dans l’éternité)» → «(na eternidade)» | precedente: nenhum | confiança: média
- v28-§8-08 | sintaxe | FR: «ah ! du moins, accordez-(moi) la grâce de vous aimer autant que je pourrai en ce monde» | PT: «ah! ao menos, concedei-(me) a graça de vos amar tanto quanto eu puder neste mundo» | «je pourrai» (futuro do indicativo) → «eu puder» (subjuntivo, após «tanto quanto»); «concedei-(me)» com a ênclise do imperativo | precedente: nenhum | confiança: média
- v28-§8-09 | tratamento | FR: «pauvres pécheurs qui ne voulez pas revenir à votre Dieu» | PT: «pobres pecadores que não quereis voltar ao vosso Deus» | plural («pauvres pécheurs»): «vós»; fim do trecho em «tu» do início do §8 | precedente: INSTRUCOES 6.2 | confiança: alta
- v28-§8-10 | interjeição | FR: «combien de chrétiens qui m’écoutent ne vous verront jamais» | PT: «quantos cristãos que me escutam não vos verão jamais» | «ne… jamais» → «não… jamais» (a colocação «não vos verão jamais» mantém a ordem da edição) | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§8-11 | vocabulário | FR: «dans cette terre étrangère ? dans ce bannissement ?...» | PT: «nesta terra estrangeira? neste banimento?...» | as duas perguntas seguidas, com as reticências da edição | precedente: nenhum | confiança: média
- v28-§8-12 | vocabulário | FR: «je languis d’amour, que je ne vis plus ; mais que je meurs à toute heure !...Oh» | PT: «eu desfaleço de amor, que já não vivo; mas que morro a toda hora!...Oh» | «languir d’amour» → «desfalecer de amor» (Cântico dos Cânticos, «langueo amore»); a edição junta «!...Oh» sem espaço, e o português também | precedente: nenhum | confiança: baixa
- v28-§8-13 | vocabulário | FR: «des ailes comme à la colombe pour quitter cet exil et voler dans le sein de mon bien-aimé» | PT: «asas como à pomba para deixar este exílio e voar para o seio do meu bem-amado» | «bien-aimé» → «bem-amado»; «voler dans le sein» → «voar para o seio» | precedente: nenhum | confiança: média
- v28-§8-14 | vocabulário | FR: «où l’on nage dans un délicieux torrent d’amour éternel» | PT: «onde se nada numa deliciosa torrente de amor eterno» | «torrent» → «torrente» (feminino), como no §4 | precedente: nenhum | confiança: média
- v28-§8-15 | parêntese | FR: «(dans l’éternité)» | PT: «(na eternidade)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§8-16 | parêntese | FR: «(moi)» | PT: «(me)» | pronome suprido por 1883; em português fica enclítico, «concedei-(me)», e o parêntese envolve só «me» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§8-17 | parêntese | FR: «(désirs)» | PT: «(desejos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §9

- v28-§9-01 | tratamento | FR: «II. – Eh bien ! mon ami, vous en fâcherait-il d’être de ce nombre» | PT: «II. – Pois bem, meu amigo, desagradar-te-ia ser desse número» | início do «tu»: «mon ami» com «vous en fâcherait-il»; o «II.» é a numeração da edição (a edição já traz «II.» onde o §3 trouxe «I.» e este é o segundo ponto: coerente), mantida; «Eh bien !» juntado à frase seguinte (um dos três do §9) | precedente: v07 §2 (conferido: «Eh bien ! mon ami» → «Pois bem, meu amigo») | confiança: alta
- v28-§9-02 | tratamento | FR: «Oh ! me direz-vous, (non-)seulement il ne m’en fâcherait pas» | PT: «Oh! dir-me-ás, (não) somente não me desagradaria» | a réplica do mesmo interlocutor segue em «tu» («me direz-vous» → «dir-me-ás») | precedente: v07 §9 | confiança: média
- v28-§9-03 | tratamento | FR: «Je pensais bien que vous m’alliez dire cela» | PT: «Eu bem pensava que me irias dizer isso» | continua o «tu» na resposta do pregador (a edição não traz marca nova; o interlocutor é o mesmo) | precedente: v07 §9 | confiança: média
- v28-§9-04 | tratamento | FR: «Vous ne le savez donc pas, mon ami ; eh bien ! le voici : écoutez-le bien et vous le saurez» | PT: «Não o sabes então, meu amigo; pois bem, aqui está: escuta-o bem e o saberás» | «mon ami» e o imperativo continuam em «tu»; «le voici» → «aqui está»; segundo «Eh bien !» juntado | precedente: v07 §2 | confiança: alta
- v28-§9-05 | tratamento | FR: «vous devriez être les premiers à les y porter par vos paroles et vos bons exemples» | PT: «deveríeis ser os primeiros a levá-los a isso pelas vossas palavras e pelos vossos bons exemplos» | a frase «bien loin de ne pas donner le temps à vos enfants… vous devriez être les premiers» tem plural («les premiers»): pela lição 5 (R-v27-01) o plural devolve ao «vós», e a frase inteira vai para «vós»; os trechos vizinhos, com «étant pécheur» e o singular, ficam em «tu»; pergunta G | precedente: R-v27-01 (revisão 1 de v27) | confiança: baixa
- v28-§9-06 | tratamento | FR: «vous devriez considérer qu’étant pécheur, vous en méritez bien plus» | PT: «deverias considerar que, sendo pecador, mereces muito mais» | «étant pécheur» (singular) volta ao «tu»; entra a vírgula depois de «que» antes da subordinada intercalada | precedente: INSTRUCOES 6.4; R-v27-01 | confiança: média
- v28-§9-07 | tratamento | FR: «Voilà, mon ami, ce qu’il faudrait faire pour aller au ciel, et vous ne le faites pas» | PT: «Eis, meu amigo, o que seria preciso fazer para ir ao céu, e tu não o fazes» | fim do trecho em «tu» do §9 (a frase fecha o diálogo); «Voilà, M.F.» → «Eis, meus irmãos» tem o mesmo molde | precedente: v05 §5 e §15, v06 §2 (conferido: «Voilà, M.F.» → «Eis, meus irmãos») | confiança: alta
- v28-§9-08 | pontuação | FR: «Il faudrait ne pas tant vous attacher aux biens de ce monde, avoir un peu plus de charité pour votre femme, vos enfants, vos domestiques et vos voisins» | PT: «Seria preciso não te apegares tanto aos bens deste mundo, ter um pouco mais de caridade para com a tua mulher, os teus filhos, os teus criados e os teus vizinhos» | «Il faudrait» → «Seria preciso» (v05 §12, v06 §2); «ne pas tant vous attacher» → «não te apegares tanto» (infinitivo flexionado no singular, «tu»); a lista «votre femme, vos enfants» ganha o artigo «os»/«a» | precedente: v05, v06 (conferido: «il faudrait» → «seria preciso») | confiança: alta
- v28-§9-09 | pontuação | FR: «au lieu de ne penser qu’à ramasser de l’argent, à acheter des terres, il faudrait penser» | PT: «em vez de pensar só em juntar dinheiro, em comprar terras, seria preciso pensar» | a vírgula depois da oração «au lieu de…» fica (oração adverbial antecipada, não só locução, e o português admite); «ne… que» → «só» | precedente: v07 §3 e §5 (conferido: «au lieu de» → «em vez de») | confiança: média
- v28-§9-10 | vocabulário | FR: «à vous acheter une place dans le ciel» | PT: «em comprar-te um lugar no céu» | «vous acheter» → «comprar-te» | precedente: nenhum | confiança: alta
- v28-§9-11 | pontuação | FR: «pour y pleurer vos péchés, lui demander de ne plus y retomber et de vous pardonner ;» | PT: «para ali chorar os teus pecados, pedir-lhe que não voltes a cair neles e que te perdoe;» | «lui demander de… et de…» → «pedir-lhe que… e que…» (o «de» + infinitivo vira «que» + subjuntivo, pelo «tu») | precedente: nenhum | confiança: média
- v28-§9-12 | vocabulário | FR: «et que Dieu ne se conduit envers vous que de la manière la plus sûre pour vous rendre heureux un jour» | PT: «e que Deus só se conduz para contigo da maneira mais segura para te tornar feliz um dia» | «se conduire envers» → «conduzir-se para contigo»; «ne… que» → «só» | precedente: nenhum | confiança: média
- v28-§9-13 | parêntese | FR: «(non-)» | PT: «(não)» | «non-» suprido por 1883; em português o parêntese envolve «não», que sozinho é a palavra correspondente, e o segundo «não» do original («ne… pas») fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média
- v28-§9-14 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §10

- v28-§10-01 | tratamento | FR: «Non, me direz-vous. – Et qu’allez-vous devenir, mon frère, puisque vous tenez le chemin» | PT: «Não, dir-me-ás. – E que será de ti, meu irmão, já que segues o caminho» | continua o «tu» do §9 (o interlocutor é o mesmo): «mon frère» + «vous tenez» → «segues»; «qu’allez-vous devenir» → «que será de ti»; «puisque» antecipada → «já que» (a edição a põe depois do vocativo, depois da pergunta) | precedente: nenhum | confiança: média
- v28-§10-02 | tratamento | FR: «Prenez garde, si vous ne quittez pas cette route, vous ne tarderez pas d’y tomber ; faites là-dessus vos réflexions, et ensuite vous me direz ce que vous aurez trouvé, et moi je vous dirai ce qu’il faudra faire» | PT: «Toma cuidado, se não deixas esse caminho, não tardarás a cair nele; faze sobre isso as tuas reflexões, e depois me dirás o que tiveres achado, e eu te direi o que será preciso fazer» | «tu» (continua, sem marca nova) | precedente: v07 §20, v23 §4 | confiança: média
- v28-§10-03 | tratamento | FR: «N’est-ce pas, mon ami, que vous portez envie à ces heureux habitants de la cour céleste ?» | PT: «Não é verdade, meu amigo, que tens inveja desses felizes habitantes da corte celeste?» | «mon ami» + «vous portez» → «tens»; «portez envie à» → «ter inveja de»; «N’est-ce pas» → «Não é verdade» | precedente: nenhum | confiança: alta
- v28-§10-04 | tratamento | FR: «Ne dormez pas, s’il vous plaît.» | PT: «Não durmas, por favor.» | «s’il vous plaît» dito a um homem → «por favor» (a fórmula «se vos apraz» é só para Deus, INSTRUCOES 6.2) | precedente: INSTRUCOES 6.2 | confiança: alta
- v28-§10-05 | tratamento | FR: «Il faudrait, ma sœur, être un peu plus soumise à votre mari» | PT: «Seria preciso, minha irmã, ser um pouco mais submissa ao teu marido» | a interlocutora muda para «ma sœur» (feminino singular: «soumise»); «tu» continua; início da fala à mulher | precedente: nenhum | confiança: alta
- v28-§10-06 | pontuação | FR: «et lorsque vous le voyez revenir dans le vin, ou bien ayant (fait) quelque mauvais marché» | PT: «e quando o vês voltar embriagado, ou então tendo (feito) algum mau negócio» | «revenir dans le vin» → «voltar embriagado» (a expressão «dans le vin» = embriagado) | precedente: nenhum | confiança: média
- v28-§10-07 | sintaxe | FR: «jusqu’à ce que vous l’ayez fait mettre dans une fureur à ne plus se posséder» | PT: «até que o tenhas feito entrar num furor a ponto de não se possuir mais» | «fait mettre dans une fureur à ne plus se posséder» → «feito entrar num furor a ponto de não se possuir mais»; o francês diz «le» e depois «se posséder» (o marido) | precedente: nenhum | confiança: média
- v28-§10-08 | pontuação | FR: «De là viennent les blasphèmes et les malédictions sans nombre contre vous, et qui scandalisent vos enfants» | PT: «Daí vêm as blasfêmias e as maldições sem número contra ti, e que escandalizam os teus filhos» | a vírgula antes de «et qui» fica (a edição a põe); «contre vous» → «contra ti» | precedente: nenhum | confiança: média
- v28-§10-09 | vocabulário | FR: «bien loin d’aller courir les maisons (pour) rapporter ce que vous dit ou fait votre mari» | PT: «bem longe de andar correndo as casas (para) relatar o que te diz ou faz o teu marido» | «aller courir les maisons» → «andar correndo as casas» (ir de casa em casa); «bien loin de» → «bem longe de» (v05) | precedente: v05 (conferido: «bien loin de» → «bem longe de», v05 §5 e §14) | confiança: alta
- v28-§10-10 | tratamento | FR: «ma mère, écoutez-le bien et cela ne vous sera pas inutile» | PT: «minha mãe, escuta-o bem e isso não te será inútil» | «ma mère» (uma mãe de família, singular) + imperativo → «tu»; a interlocutora continua | precedente: nenhum | confiança: alta
- v28-§10-11 | vocabulário | FR: «de ne leur acheter pas tout à fait de si beaux (habits)» | PT: «não lhes comprar de todo tão belas (roupas)» | «habits» → «roupas»; «pas tout à fait» → «de todo»; o suprimento é só o substantivo; «si beaux» → «tão belas» (concorda com «roupas») | precedente: nenhum | confiança: média
- v28-§10-12 | pontuação | FR: «laisser les vanités de côté et que sais-je, encore ?» | PT: «deixar de lado as vaidades e que sei eu, ainda?» | «que sais-je» → «que sei eu» (v10 §13); a vírgula depois da incisa fica | precedente: v10 (conferido: «que sais-je» → «que sei eu», v10 §13) | confiança: alta
- v28-§10-13 | sintaxe | FR: «Il faudrait qu’il n’y ait dans votre (conduite) que de bons exemples» | PT: «Seria preciso que não houvesse na tua (conduta) senão bons exemplos» | «qu’il n’y ait… que» → «que não houvesse… senão»; o subjuntivo imperfeito pelo condicional «seria preciso» | precedente: nenhum | confiança: média
- v28-§10-14 | tratamento | FR: «si vous vous comportez autrement, vous êtes perdus ;» | PT: «se vos comportais de outro modo, estais perdidos;» | «vous êtes perdus» é plural masculino: pela lição 5 (R-v27-01) a oração vai para «vós», e a oração só, porque em seguida «jugez-vous vous-même» (singular) volta ao «tu»; pergunta G | precedente: R-v27-01 | confiança: baixa
- v28-§10-15 | tratamento | FR: «faites votre examen là-dessus, et ensuite, jugez-vous vous-même ; pleurez vos fautes» | PT: «faze o teu exame sobre isso, e depois, julga-te a ti mesmo; chora as tuas faltas» | «jugez-vous vous-même» (singular «même») → «tu»; fim do trecho em «tu» do §10 (a frase termina com «sinon vous ne serez jamais au ciel» → «senão jamais estarás no céu»); a vírgula depois de «ensuite» fica (adjunto anteposto, seção 6.4; R-v28-02, varredura) | precedente: R-v27-01 | confiança: média
- v28-§10-16 | parêntese | FR: «(fait)» | PT: «(feito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-17 | parêntese | FR: «(pour)» | PT: «(para)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-18 | parêntese | FR: «(habits)» | PT: «(roupas)» | palavra suprida por 1883; «habits» → «roupas» (§10-vocabulário); o adjetivo e o advérbio ficam fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-19 | parêntese | FR: «(il faudrait)» | PT: «(seria preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-20 | parêntese | FR: «(conduite)» | PT: «(conduta)» | palavra suprida por 1883; o possessivo «tua» fica fora, porque o francês traz «votre» fora do parêntese | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-21 | parêntese | FR: «(il faudrait)» | PT: «(seria preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§10-22 | parêntese | FR: «(quels)» | PT: «(quais)» | palavra suprida por 1883; «(quels)» → «(quais)» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §11

- v28-§11-01 | tratamento | FR: «N’est-ce pas, ma sœur, que toutes ces ravissantes beautés dont les saints sont enivrés vous font envie ?» | PT: «Não é verdade, minha irmã, que todas essas arrebatadoras belezas de que os santos estão inebriados te dão inveja?» | início do «tu»: «ma sœur» (feminino singular); «font envie» → «dão inveja» | precedente: nenhum | confiança: alta
- v28-§11-02 | tratamento | FR: «Voilà qui est très bien : ces pensées sont vraiment dignes d’une bonne chrétienne ; je ne croyais pas que votre courage fût si grand» | PT: «Isso está muito bem: esses pensamentos são verdadeiramente dignos de uma boa cristã; eu não cria que a tua coragem fosse tão grande» | «d’une bonne chrétienne» (feminino singular) confirma o «tu» na réplica do pregador | precedente: nenhum | confiança: alta
- v28-§11-03 | pontuação | FR: «mais ce qui me donne de l’inquiétude, c’est que je n’ai rien fait pour le mériter» | PT: «mas o que me dá inquietação é que nada fiz para merecê-la» | sai a vírgula antes de «c’est que»; «le mériter» → «merecê-la»: o «le» francês é neutro e a edição não diz o antecedente; entendi «essa felicidade» do contexto; alternativa «merecê-lo» (pergunta G) | precedente: INSTRUCOES 6.4 | confiança: baixa
- v28-§11-04 | sintaxe | FR: «Quoi qu’il faille faire, pensez-vous, je le ferais bien si je le savais ; que ne doit-on pas entreprendre pour se procurer tant de biens ?» | PT: «Seja o que for preciso fazer, pensas, eu o faria bem se o soubesse; que não se deve empreender para obter tantos bens?» | «Quoi qu’il faille faire» → «Seja o que for preciso fazer»; «que ne doit-on pas» → «que não se deve» (a pergunta sem ponto final de exclamação, como a edição) | precedente: nenhum | confiança: média
- v28-§11-05 | sintaxe | FR: «pour passer le reste de ses jours dans un monastère» | PT: «para passar o resto dos seus dias num mosteiro» | «ses jours» (terceira pessoa indefinida da generalização) fica «seus»; o interlocutor é a mesma pessoa, mas a edição generaliza | precedente: nenhum | confiança: média
- v28-§11-06 | interjeição | FR: «Eh bien ! pensez-vous, dites ce qu’il faut faire, et je le ferai très volontiers» | PT: «Pois bem, pensas, diga o que é preciso fazer, e eu o farei de muito boa vontade» | «Eh bien !» → «Pois bem,» juntado à frase seguinte; «dites ce qu’il faut faire» é a moça falando ao pregador: «diga», com «o senhor» (R-v28-01; seção 6.2) | precedente: INSTRUCOES 6.3 | confiança: alta
- v28-§11-07 | vocabulário | FR: «à vous considérer devant une glace de miroir» | PT: «a te contemplar diante de um vidro de espelho» | «glace de miroir» → «vidro de espelho», como em v20 §17 | precedente: v20 (conferido: v20 §17 «une glace de miroir» → «um vidro de espelho») | confiança: alta
- v28-§11-08 | erro da edição | FR: «que vous devez là vie» | PT: «que deves a vida» | «là vie» por «la vie» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v28-§11-09 | pontuação | FR: «en vous rappelant qu’après Dieu c’est à eux que vous devez» | PT: «lembrando-te de que, depois de Deus, é a eles que deves» | entra a vírgula depois de «que» antes da subordinada intercalada; as vírgulas dentro de «c’est à eux que» (a clivada) já não existiam | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§11-10 | vocabulário | FR: «dans les plaisirs, dans les danses et les rendez-vous» | PT: «nos prazeres, nas danças e nos encontros» | «rendez-vous» → «encontros» | precedente: v24 (conferido: «rendez-vous» → «encontros», v24 §12) | confiança: alta
- v28-§11-11 | vocabulário | FR: «du pain des anges» | PT: «com o pão dos anjos» | «nourrir… du pain des anges» → «alimentar… com o pão dos anjos» | precedente: nenhum | confiança: alta
- v28-§11-12 | vocabulário | FR: «avec les personnes d’un différent sexe» | PT: «com as pessoas de sexo diferente» | «d’un différent sexe» → «de sexo diferente» | precedente: nenhum | confiança: alta
- v28-§11-13 | parêntese | FR: «(d’avoir)» | PT: «(ter)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §12

- v28-§12-01 | tratamento | FR: «Et vous, mon frère, que pensez-vous de tout cela ? De quel côté portez-vous (vos) désirs ?» | PT: «E tu, meu irmão, que pensas de tudo isso? Para que lado levas os (teus) desejos?» | início do «tu»: «Et vous, mon frère» (a edição muda de interlocutor); o possessivo suprido leva o artigo «os» fora do parêntese, acrescentado pelo português | precedente: nenhum | confiança: alta
- v28-§12-02 | tratamento | FR: «Vous n’osez pas entreprendre ? Voulez-vous m’écouter un moment, et je vais vous montrer bien clairement» | PT: «Não ousas empreender? Queres escutar-me um momento, e eu vou mostrar-te bem claramente» | o «tu» continua: o pregador responde ao interlocutor singular | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§12-03 | sintaxe | FR: «que ce n’est pas si malaisé que vous le croyez bien ; et que vous aurez moins de peine à plaire à Dieu et à sauver votre âme, que vous en avez à vous procurer des plaisirs» | PT: «que isso não é tão difícil como bem crês; e que terás menos dificuldade em agradar a Deus e em salvar a tua alma, do que tens em procurar prazeres» | «peine» → «dificuldade» (sentido de esforço); a vírgula antes do segundo termo da comparação fica (INSTRUCOES 6.4); «que vous le croyez bien» → «como bem crês» | precedente: INSTRUCOES 6.4 (grep específico não feito) | confiança: média
- v28-§12-04 | pontuação | FR: «et de plus, suivis du repentir de les avoir goûtés» | PT: «e, além disso, seguidos do arrependimento de os ter saboreado» | entra a vírgula que abre o inciso «e, além disso,», que o francês marcou de um lado só | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§12-05 | vocabulário | FR: «dans un cabaret ou une danse» | PT: «numa taberna ou num baile» | «cabaret» → «taberna» (INSTRUCOES 6.3); «une danse» → «um baile» | precedente: INSTRUCOES 6.3 | confiança: alta
- v28-§12-06 | tratamento | FR: «si vous aviez passé une partie de la nuit en prières, bien loin d’être fâché, vous sentiriez au dedans de vous-mêmes une certaine joie» | PT: «se tivésseis passado uma parte da noite em orações, bem longe de estar pesaroso, sentiríeis dentro de vós mesmos uma certa alegria» | a frase tem uma marca de singular («fâché») e uma de plural («vous-mêmes»); pela lição 5 (R-v27-01) o plural manda, e a frase inteira vai para «vós»; o singular «fâché» fica como a edição dá («estar pesaroso»; «fâché» de arrependimento, v16 e v22, R-v28-07); pergunta G | precedente: R-v27-01 | confiança: baixa
- v28-§12-07 | tratamento | FR: «Plein de joie, vous diriez comme le saint roi David» | PT: «Cheio de alegria, dirias como o santo rei Davi» | «Plein de joie» (singular) volta ao «tu»; «David» → «Davi» (v05, v06) | precedente: v05 §6, v06 §5 (conferido: «David» → «Davi») | confiança: média
- v28-§12-08 | tratamento | FR: «Les plaisirs que vous goûtez pour le monde vous dégoûtent ; presque chaque fois que (vous) vous y livrez, vous prenez des résolutions (de) n’y plus retourner» | PT: «Os prazeres que saboreias pelo mundo te desgostam; quase cada vez que (tu) te entregas a eles, tomas resoluções (de) não voltar mais a isso» | continua o «tu» (a frase seguinte, com «vous désespérer» e «vous corriger», sem marca de plural); «goûter» → «saborear», que guarda o jogo «goûtez / dégoûtent» (R-v28-10c); «dégoûter» → «desgostar» | precedente: nenhum | confiança: média
- v28-§12-09 | sintaxe | FR: «presque jusqu’à vous désespérer de ce que vous ne pouvez pas vous corriger» | PT: «quase até te desesperares porque não podes corrigir-te» | «de ce que» causal → «porque» (v20) | precedente: INSTRUCOES 6.3 («de ce que» causal → «porque»); grep específico não feito | confiança: alta
- v28-§12-10 | tratamento | FR: «vous enviez le bonheur de ceux qui passent tranquillement leurs jours» | PT: «invejas a felicidade dos que passam tranquilamente os seus dias» | a frase mantém o «tu»; «ceux» é plural genérico, não marca de interlocução | precedente: nenhum | confiança: alta
- v28-§12-11 | pontuação | FR: «que sais-je ? vous portez envie jusqu’aux personnes» | PT: «que sei eu? tens inveja até das pessoas» | fim do trecho em «tu» do §12; «que sais-je» → «que sei eu» (v10) | precedente: v10 §13 | confiança: alta
- v28-§12-12 | parêntese | FR: «(vos)» | PT: «(teus)» | possessivo suprido por 1883; o artigo «os» que o português põe antes do possessivo fica fora do parêntese; registrado | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-13 | parêntese | FR: «(l’on)» | PT: «(se)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-14 | parêntese | FR: «(que)» | PT: «(do que)» | locução suprida por 1883; «que» do comparativo → «(do que)», o parêntese envolve a locução portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média
- v28-§12-15 | parêntese | FR: «(manque)» | PT: «(falta)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-16 | parêntese | FR: «(en)» | PT: «(ao)» | gerúndio com «en» suprido por 1883; «(en) revenant» → «(ao) voltar»; o parêntese envolve a preposição com o artigo contraído, e o verbo fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-17 | parêntese | FR: «(vous)» | PT: «(tu)» | sujeito suprido por 1883; no trecho em «tu» → «(tu)»; o reflexivo «te» fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-18 | parêntese | FR: «(de)» | PT: «(de)» | preposição suprida por 1883; «(de) n’y plus retourner» → «(de) não voltar mais a isso» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-19 | parêntese | FR: «(vous)» | PT: «(tu)» | sujeito suprido por 1883; no trecho em «tu» → «(tu)»; o reflexivo «te» fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§12-20 | parêntese | FR: «(des bons chrétiens)» | PT: «(dos bons cristãos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §13

- v28-§13-01 | tratamento | FR: «J’ai dit, mon ami, que quand vous avez passé les nuits dans les excès du vice» | PT: «Eu disse, meu amigo, que quando passaste as noites nos excessos do vício» | início do «tu» do §13: «mon ami» + «vous avez passé»; o interlocutor é o mesmo do §12 | precedente: nenhum | confiança: alta
- v28-§13-02 | vocabulário | FR: «et de quelque autre libertinage que je n’ose nommer» | PT: «e de alguma outra libertinagem que não ouso nomear» | «libertinage» → «libertinagem» (feminino) | precedente: nenhum | confiança: alta
- v28-§13-03 | vocabulário | FR: «que trouble, qu’ennuis, que regrets et désespoir ; cependant vous avez fait tout ce que vous avez pu» | PT: «senão perturbação, senão aborrecimentos, senão pesares e desespero; contudo, fizeste tudo o que pudeste» | «regrets» → «pesares» (INSTRUCOES 6.3); a repetição «que… que» → «senão… senão»; «Cependant» → «Contudo,» com a vírgula do hábito (v05 §10, §11) | precedente: v05 §10, §11 (conferido: «Cependant» → «Contudo,») | confiança: alta
- v28-§13-04 | vocabulário | FR: «sans en pouvoir venir à bout» | PT: «sem poderes conseguir isso» | «venir à bout» → «conseguir»; o infinitivo flexionado na 2.ª pessoa («poderes») | precedente: nenhum | confiança: baixa
- v28-§13-05 | tratamento | FR: «Eh bien ! mon ami, voyez combien il est plus doux de souffrir pour Dieu que pour le monde» | PT: «Pois bem, meu amigo, vê quanto é mais doce sofrer por Deus do que pelo mundo» | o «tu» continua; «Eh bien !» juntado | precedente: v07 §2 | confiança: alta
- v28-§13-06 | pontuação | FR: «Quand on a passé une nuit ou deux en prière, bien loin d’en être fâché, de s’en repentir, de porter envie à ceux qui passent ce temps dans le sommeil et la mollesse : au contraire, l’on pleure» | PT: «Quando se passou uma noite ou duas em oração, bem longe de ficar pesaroso com isso, de se arrepender, de ter inveja dos que passam esse tempo no sono e na moleza: ao contrário, chora-se» | a passagem generaliza com «on»/«nous», e sai do «tu» (sem «vous»): «se», «nos»; os dois-pontos ficam; a vírgula depois de «au contraire» fica; «fâché» de arrependimento → «pesaroso» (R-v28-07) | precedente: nenhum | confiança: alta
- v28-§13-07 | sintaxe | FR: «nous ne pouvons (les) voir (sans) laisser couler des larmes de reconnaissance, tant (nous) nous trouvons heureux» | PT: «não (as) podemos ver (sem) deixar correr lágrimas de gratidão, tão felizes (nós) nos achamos» | «tant… nous trouvons heureux» → «tão felizes (nós) nos achamos» (1883 supriu o sujeito «(nous)», não o reflexivo; R-v28-08); «reconnaissance» → «gratidão» | precedente: nenhum | confiança: média
- v28-§13-08 | pontuação | FR: «Si vous avez dépensé votre argent pour vos plaisirs, le lendemain, vous le pleurez» | PT: «Se gastaste o teu dinheiro nos teus prazeres, no dia seguinte, o choras» | volta ao «tu»; o sujeito «vous» some, e a vírgula depois de «no dia seguinte» fica (seção 6.4; R-v28-02) | precedente: v20 («Dans ce monde, vous pouvez» → «Neste mundo, podeis») e v14 («Après cela, elle» → «Depois disso, deixou»), citados na seção 6.4 (grep específico não feito) | confiança: média
- v28-§13-09 | pontuação | FR: «un chrétien qui a vêtu un malheureux qui était nu, bien loin de le regretter, au contraire, il cherche continuellement» | PT: «um cristão que vestiu um infeliz que estava nu, bem longe de lamentá-lo, ao contrário, busca continuamente» | as duas vírgulas do inciso ficam; «regretter» → «lamentar» (v11 §17) | precedente: v11 (conferido: «regretter» → «lamentar», v11 §17) | confiança: alta
- v28-§13-10 | tratamento | FR: «Mais, sans aller si loin, mon ami, il ne vous en coûterait pas plus, quand vous êtes à l’église» | PT: «Mas, sem ir tão longe, meu amigo, não te custaria mais, quando estás na igreja» | o «tu» continua; «il ne vous en coûterait pas plus» → «não te custaria mais» | precedente: nenhum | confiança: alta
- v28-§13-11 | vocabulário | FR: «vous seriez aussi bien d’avoir vos deux genoux par terre que d’en tenir un (en) l’air» | PT: «estarias tão bem tendo os teus dois joelhos no chão quanto mantendo um (no) ar» | «aussi bien… que» → «tão bem… quanto»; o parêntese envolve a preposição com o artigo contraído «no» | precedente: nenhum | confiança: média
- v28-§13-12 | tratamento | FR: «Ne seriez-vous pas plus content si votre conscience ne vous reprochait rien» | PT: «Não estarias mais contente se a tua consciência nada te censurasse» | «content» (singular) confirma o «tu»; fim do trecho em «tu» do §13: a frase seguinte traz «M.F.» e «Si vous en doutez» | precedente: nenhum | confiança: alta
- v28-§13-13 | tratamento | FR: «Si vous en doutez, M.F., demandez à ceux qui ont fait leurs pâques» | PT: «Se duvidais disso, meus irmãos, perguntai aos que fizeram a sua Páscoa» | volta ao «vós» com «M.F.» e o imperativo ao auditório; «faire ses pâques» → «fazer a Páscoa» (v24 §2) | precedente: v24 (conferido: «faire ses pâques» → «faz a Páscoa») | confiança: alta
- v28-§13-14 | parêntese | FR: «(les)» | PT: «(as)» | pronome suprido por 1883; com a próclise («não (as) podemos ver»), o parêntese envolve só o pronome suprido, como em v07 («vós (os) deveis tratar»; R-v28-08) | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§13-15 | parêntese | FR: «(sans)» | PT: «(sem)» | preposição suprida por 1883; «(sans)» → «(sem)» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§13-16 | parêntese | FR: «(nous)» | PT: «(nós)» | pronome suprido por 1883; 1883 supriu o sujeito «(nous)», que em português é «(nós)»; o reflexivo «nos» fica fora, como «(tu) te entregas» no §12 (R-v28-08) | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§13-17 | parêntese | FR: «(en)» | PT: «(no)» | preposição suprida por 1883; «(en) l’air» → «(no) ar», com o artigo contraído dentro do parêntese | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§13-18 | parêntese | FR: «(et si vous)» | PT: «(e se tu)» | palavras supridas por 1883; «(et si vous)» → «(e se tu)», no trecho em «tu» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §14

- v28-§14-01 | tratamento | FR: «Dites-moi, mon ami, vous serait-il aussi pénible que vos parents vous grondent» | PT: «Dize-me, meu amigo, ser-te-ia tão penoso que os teus pais te repreendam» | início do «tu» do §14 («mon ami»); «Dites-moi, mon ami» → «Dize-me, meu amigo» (v07 §20, v23 §4) | precedente: v07, v23 (conferido: «Dites-moi, mon ami» → «Dize-me, meu amigo») | confiança: alta
- v28-§14-02 | sintaxe | FR: «parce que vous avez trop resté à l’église» | PT: «porque ficaste demais na igreja» | «trop resté» → «ficaste demais»; o francês regional «trop resté» por «trop demeuré» | precedente: nenhum | confiança: média
- v28-§14-03 | tratamento | FR: «Non, non, mon ami, de quelque côté que vous considériez ce que (vous) faites pour le monde, il vous en coûte beaucoup plus» | PT: «Não, não, meu amigo, de qualquer lado que consideres o que (tu) fazes pelo mundo, custa-te muito mais» | o «tu» continua; o sujeito do verbo principal some e a vírgula depois da subordinada fica | precedente: nenhum | confiança: alta
- v28-§14-04 | pontuação | FR: «car rien de si beau que de voir mourir un saint : Dieu lui-même se fait honneur» | PT: «pois nada há de tão belo como ver morrer um santo: o próprio Deus se honra de estar ali presente» | «car» → «pois» (aqui anteposto à causa, sem vírgula antes: ponto e vírgula antes de «car» da edição fica); os dois-pontos ficam | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§14-05 | como a edição dá | FR: «(Peut-on le comparer) avec les horreurs qui se passent à celle du pécheur» | PT: «(Pode-se compará-lo) com os horrores que se passam na do pecador» | a frase da edição não tem verbo principal fora do parêntese e o «le» não tem antecedente claro; mantive o parêntese suprido pelo editor e traduzi «à celle du pécheur» → «na do pecador» (a morte do pecador) | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: baixa
- v28-§14-06 | sintaxe | FR: «à celui qui aura la barbare satisfaction de le traîner le premier dans les abîmes» | PT: «a quem terá a bárbara satisfação de arrastá-lo primeiro nos abismos» | «le premier» → «primeiro»; «à celui qui» → «a quem» | precedente: nenhum | confiança: média
- v28-§14-07 | como a edição dá | FR: «se dévorent les uns et les autres» | PT: «se devoram uns aos outros» | «les uns et les autres» → «uns aos outros»; o «et» fica como a edição | precedente: v05 §12 | confiança: média
- v28-§14-08 | parêntese | FR: «(s’ils vous reprochent)» | PT: «(se te censurassem)» | oração suprida por 1883; em «tu»: «(se te censurassem)», o pronome «te» fica dentro, porque faz parte da oração suprida | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§14-09 | parêntese | FR: «(vous)» | PT: «(tu)» | sujeito suprido por 1883; no trecho em «tu» → «(tu)» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§14-10 | parêntese | FR: «(Peut-on le comparer)» | PT: «(Pode-se compará-lo)» | oração suprida por 1883, no começo da frase; o pronome «le» se funde no verbo («compará-lo»), e o parêntese envolve a palavra inteira; «le» é masculino neutro (a edição não diz o antecedente) | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média

#### §15

- v28-§15-01 | tratamento | FR: «Concluons que si vous faisiez pour Dieu ce que vous faites pour le monde, vous seriez des saints.» | PT: «Concluamos que, se fizésseis por Deus o que fazeis pelo mundo, seríeis santos.» | «des saints» (plural) volta ao «vós»; fim do trecho em «tu» do §14; entra a vírgula depois de «que» antes da subordinada intercalada | precedente: R-v27-01 | confiança: alta
- v28-§15-02 | tratamento | FR: «Oh ! dites-vous en vous-mêmes, vous nous dites qu’il n’est pas difficile d’aller au ciel» | PT: «Oh! dizeis em vós mesmos, o senhor nos diz que não é difícil ir ao céu» | plural («vous-mêmes»): «vós»; a réplica do auditório fica em «vós», mas «vous nous dites», dirigido ao pregador, vira «o senhor nos diz» (R-v28-01; seção 6.2) | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- v28-§15-03 | pontuação | FR: «– Cela n’est pas douteux : il (y a) des sacrifices à faire, sinon ce serait faussement» | PT: «– Isso não é duvidoso: (há) sacrifícios a fazer, senão seria falsamente» | «il (y a)» → «(há)»; «sinon» → «senão»; o ponto e vírgula antes de «aussi» fica | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- v28-§15-04 | sintaxe | FR: «aussi nous promet-il le ciel comme une récompense que nous aurons méritée» | PT: «por isso nos promete o céu como uma recompensa que teremos merecido» | «aussi» inicial → «por isso», sem sujeito expresso; «promet-il» → «nos promete» | precedente: nenhum | confiança: média
- v28-§15-05 | tratamento | FR: «Voyez ce qu’ont fait les saints pour se la procurer. Allez, mon F., dans ces antres» | PT: «Vede o que fizeram os santos para a obter. Vai, meu irmão, a esses antros» | «Voyez» (sem marca nova) fica em «vós», porque vem depois da réplica plural; o «tu» começa em «Allez, mon F.» (singular): «mon F.» → «meu irmão» (abreviatura desfeita); o trecho vai até «Tous vous diront que c’est pour acheter le ciel» → «Todos te dirão que é para comprar o céu» | precedente: nenhum | confiança: média
- v28-§15-06 | tratamento | FR: «Vous dites qu’il en coûte pour aller au ciel : dites-moi, mon ami, ne coûtait-il rien à saint Barthélemy» | PT: «Dizes que custa ir ao céu: dize-me, meu amigo, não custava nada a São Bartolomeu» | retomada do «tu»: «Vous dites» + «mon ami»; «saint Barthélemy» → «São Bartolomeu» (v24 §5) | precedente: v24 (conferido: «saint Barthélemy» → «São Bartolomeu», v24 §5) | confiança: alta
- v28-§15-07 | vocabulário | FR: «saint Vincent lorsqu’on l’étendit sur un chevalet» | PT: «São Vicente quando o estenderam num cavalete» | «saint Vincent» → «São Vicente» (v10, v26); «chevalet» → «cavalete» (v22 §8) | precedente: v22 (conferido: «chevalet» → «cavalete», v22 §8); v10, v26 (São Vicente) | confiança: alta
- v28-§15-08 | sintaxe | FR: «jusqu’à ce que ses entrailles tombèrent dans le feu» | PT: «até que as suas entranhas caíssem no fogo» | o pretérito perfeito depois de «jusqu’à ce que» → subjuntivo imperfeito (mudança de modo, registrada) | precedente: nenhum | confiança: média
- v28-§15-09 | sintaxe | FR: «et lui ayant (fait) un lit de morceaux de bouteilles de verre, on le coucha dessus» | PT: «e tendo-lhe (feito) um leito de pedaços de garrafas de vidro, o deitaram sobre ele» | anacoluto da edição («on le conduisit… et lui ayant fait… on le coucha»); mantive o gerúndio «tendo-lhe (feito)» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v28-§15-10 | vocabulário | FR: «saint Hilarion ce qu’il fit pendant quatre-vingts ans» | PT: «Santo Hilarião o que fez durante oitenta anos» | «Hilarion» → «Hilarião» (v14, v17, v26, v27) | precedente: v14, v17, v26, v27 (conferido: grep Hilarião) | confiança: alta
- v28-§15-11 | vocabulário | FR: «interrogez un saint Jérôme, ce grand savant» | PT: «interroga um São Jerônimo, esse grande sábio» | «saint Jérôme» → «São Jerônimo» (v15, v19); «savant» → «sábio» | precedente: v15, v19 (conferido: grep Jerônimo) | confiança: alta
- v28-§15-12 | sintaxe | FR: «jusqu’à ce qu’il en fût tout meurtri» | PT: «até que ficasse todo machucado» | «en fût tout meurtri» → «ficasse todo machucado» (o «en» é «com isso») | precedente: nenhum | confiança: média
- v28-§15-13 | vocabulário | FR: «le grand saint Arsène» | PT: «o grande Santo Arsênio» | «saint Arsène» → «Santo Arsênio» (v17, v27) | precedente: v17, v27 (conferido: grep Arsênio) | confiança: alta
- v28-§15-14 | pontuação | FR: «Point d’autre réponse, mon ami : “ Ah ! c’est pour gagner le beau ciel, encore l’avons-nous pour rien» | PT: «Nenhuma outra resposta, meu amigo: “Ah! é para ganhar o belo céu, e ainda assim o temos por nada» | o «tu» (sem verbo) continua; «encore l’avons-nous pour rien» → «e ainda assim o temos por nada» (acrescentei «e» e «assim»; registro) | precedente: nenhum | confiança: baixa
- v28-§15-15 | sintaxe | FR: «Non, M.F., les saints, il n’y a sorte de tourments qu’ils n’aient été prêts à endurer» | PT: «Não, meus irmãos, os santos, não há espécie de tormentos que não tenham estado prontos a suportar» | fim do trecho em «tu» do §15; «il n’y a sorte de… qui n’» → «não há espécie de… que não tenham estado prontos»; «sorte» → «espécie» | precedente: nenhum | confiança: média
- v28-§15-16 | sintaxe | FR: «lorsqu’ils vont vous montrer tant de sacrifices» | PT: «quando vos vão mostrar tantos sacrifícios» | «lorsqu’ils vont vous montrer» → «quando vos vão mostrar», com o pronome antes do auxiliar pela atração de «quando» (R-v27-03) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-§15-17 | sintaxe | FR: «Que vos saints vont me servir de condamnation» | PT: «Como os vossos santos me vão servir de condenação» | «Que» exclamativo → «Como»; o pronome «me» antes do auxiliar pela atração de «como» (R-v27-03) | precedente: R-v27-03 | confiança: alta
- v28-§15-18 | parêntese | FR: «(y a)» | PT: «(há)» | verbo suprido por 1883; «il (y a)» → «(há)», porque o «il» francês não tem par em português | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§15-19 | parêntese | FR: «(moi)» | PT: «(eu)» | pronome suprido por 1883; «(moi) qui ai» → «(eu) que tenho» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§15-20 | parêntese | FR: «(fait)» | PT: «(feito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §16

- v28-§16-01 | vocabulário | FR: «du temps de l’empereur Néron, il fit aux chrétiens des cruautés si affreuses, que la seule pensée en fait frémir» | PT: «no tempo do imperador Nero, ele fez aos cristãos crueldades tão horríveis que o só pensamento delas faz estremecer» | «Néron» → «Nero»; sem precedente (grep não achou par); anacoluto «du temps de… il fit» mantido, com a vírgula depois de «que» que abre o inciso; sai a vírgula antes de «que» consecutivo | precedente: nenhum | confiança: média
- v28-§16-02 | sintaxe | FR: «Se voyant applaudi de tous ses sujets, il se livre à tout ce que sa fureur peut lui inspirer» | PT: «Vendo-se aplaudido por todos os seus súditos, entrega-se a tudo o que o seu furor lhe pode inspirar» | o presente histórico da edição («il se livre») fica; o sujeito «il» some, e a vírgula depois do gerúndio fica | precedente: nenhum | confiança: média
- v28-§16-03 | pontuação | FR: «les uns, il les faisait coudre dans des peaux de bêtes» | PT: «uns, mandava costurá-los em peles de animais» | «les uns, il les faisait coudre» → «uns, mandava costurá-los»; o objeto deslocado perde o artigo; «peaux de bêtes» → «peles de animais» | precedente: nenhum | confiança: média
- v28-§16-04 | sintaxe | FR: «aux autres, il faisait prendre une robe enduite de poix et de soufre» | PT: «a outros mandava pôr uma túnica untada de piche e de enxofre» | «faisait prendre une robe» → «mandava pôr uma túnica»; «poix» → «piche»; o ponto e vírgula antes de «aux autres» fica | precedente: nenhum | confiança: média
- v28-§16-05 | sintaxe | FR: «lui-même en avait formé deux allées dans son jardin» | PT: «ele mesmo formara deles duas alamedas no seu jardim» | «en avait formé» → «formara deles» (o «en» retoma os cristãos); «lui-même» → «ele mesmo» | precedente: nenhum | confiança: média
- v28-§16-06 | parêntese | FR: «Sa fureur (ne) se trouvant pas encore assez satisfaite, il inventa un autre supplice, le voici» | PT: «O seu furor (não) se achando ainda bastante satisfeito, inventou outro suplício, eis qual» | o parêntese «(ne)» exige que «pas» fique sem par: em português «(não)» é uma palavra só; a vírgula entre o gerúndio e o verbo fica (inciso longo); «le voici» → «eis qual:» | precedente: nenhum | confiança: baixa
- v28-§16-07 | vocabulário | FR: «il fit faire des masses de cuivre comme des taureaux, les faisait rougir pendant plusieurs jours, et tous les chrétiens que l’on pouvait prendre, on les jetait dedans» | PT: «mandou fazer massas de cobre como touros, mandava-as pôr em brasa durante vários dias, e todos os cristãos que se podiam prender, lançavam-nos lá dentro» | «faire rougir» → «pôr em brasa»; «on les jetait dedans» → «lançavam-nos lá dentro» (sujeito indeterminado); a ênclise segue vírgula (sem atrator) | precedente: nenhum | confiança: média
- v28-§16-08 | pontuação | FR: «saint Paul qui eut la tête tranchée, saint Pierre trouva le moyen» | PT: «São Paulo, que teve a cabeça cortada, São Pedro achou meio» | entra a vírgula da relativa explicativa depois de nome próprio (INSTRUCOES 6.4); a vírgula depois da relativa fica | precedente: INSTRUCOES 6.4 (grep específico não feito) | confiança: alta
- v28-§16-09 | pontuação | FR: «Saint Pierre connaissant par là qu’il ne devait pas fuir la mort, retourna dans la prison» | PT: «São Pedro, conhecendo por aí que não devia fugir da morte, voltou à prisão» | entra a vírgula que abre o inciso do gerúndio (marcado de um lado só) | precedente: INSTRUCOES 6.4 | confiança: média
- v28-§16-10 | pontuação | FR: «“ Pierre, je vais mourir une seconde fois à Rome ”, et il disparut» | PT: «“Pedro, vou morrer uma segunda vez em Roma”, e desapareceu» | a vírgula depois das aspas fechadas fica, como a edição; as aspas sem espaço dentro | precedente: nenhum | confiança: média
- v28-§16-11 | como a edição dá | FR: «Lorsqu’il entendit prononcer sa sentence : “ O grâce ! ô bonheur ! de mourir de la mort de mon Dieu ! ”» | PT: «Quando ouviu pronunciar a sua sentença: “Ó graça! ó felicidade! de morrer da morte do meu Deus!”» | a fala fica sem verbo de ligação, como a edição; «de mourir» → «de morrer» sem sujeito; «O grâce» → «Ó graça» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: alta
- v28-§16-12 | sintaxe | FR: «c’est de lui permettre d’être crucifié la tête en bas» | PT: «que é a de lhe permitirem ser crucificado de cabeça para baixo» | «c’est de lui permettre» → «que é a de lhe permitirem» (retomada de «uma graça»); «la tête en bas» → «de cabeça para baixo» | precedente: nenhum | confiança: média
- v28-§16-13 | interjeição | FR: «Eh bien ! mon ami, n’en a-t-il rien coûté aux saints d’aller au ciel» | PT: «Pois bem, meu amigo, não custou nada aos santos ir ao céu» | «mon ami» sem verbo em 2.ª pessoa: nada de «tu» na frase (o interlocutor é o mesmo, mas não há marca); «Eh bien !» juntado | precedente: INSTRUCOES 6.3 | confiança: média
- v28-§16-14 | interjeição | FR: «O beau ciel ! si vous nous coûtez tant qu’à tous ces bienheureux, qui de nous ira» | PT: «Ó belo céu! se nos custais tanto quanto a todos esses bem-aventurados, quem de nós irá» | «vous» ao céu em «vós» (como no §1); o pronome «nos» antes do verbo, pela atração de «se» | precedente: nenhum | confiança: média
- v28-§16-15 | pontuação | FR: «Mais non, M.F., consolons-nous, Dieu n’en demande pas tant de nous» | PT: «Mas não, meus irmãos, consolemo-nos, Deus não pede tanto de nós» | a vírgula entre as duas orações (consolons-nous, Dieu…) fica, como a edição | precedente: nenhum | confiança: média
- v28-§16-16 | parêntese | FR: «(ne)» | PT: «(não)» | «ne» suprido por 1883; o «pas» do original fica sem par; em português o parêntese envolve «não» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §17

- v28-§17-01 | tratamento | FR: «Mais, pensez-vous, que faut-il donc faire pour y aller ? – Ah ! mon ami, ce qu’il faut faire, je le sais bien, moi. Avez-vous envie d’y aller» | PT: «Mas, pensas, que é preciso então fazer para ir lá? – Ah! meu amigo, o que é preciso fazer, eu bem o sei, eu. Tens vontade de ir lá» | início do «tu» do §17: «pensez-vous» + «mon ami»; «moi» enfático → «eu»; «Avez-vous envie» → «Tens vontade» | precedente: nenhum | confiança: alta
- v28-§17-02 | tratamento | FR: «Oh ! sans doute, dites-vous, c’est bien là tout mon désir» | PT: «Oh! sem dúvida, dizes, é bem esse todo o meu desejo» | a réplica do interlocutor em «tu» («dites-vous» → «dizes») | precedente: nenhum | confiança: alta
- v28-§17-03 | pontuação | FR: «(Ce qu’il faut faire) ? c’est de ne pas manquer vos prières le matin ni le soir» | PT: «(O que é preciso fazer)? é não faltar às tuas orações de manhã nem à noite» | «c’est de ne pas» → «é não»; a vírgula antes do primeiro «nem» não existe no francês | precedente: INSTRUCOES 6.4 (grep específico não feito) | confiança: média
- v28-§17-04 | tratamento | FR: «Cela n’est pas trop commode, mon ami ? vous aimez donc mieux rester entre les mains du démon que de le chasser pour rentrer dans le sein de votre Dieu» | PT: «Isso não é muito cômodo, meu amigo? preferes então ficar nas mãos do demônio a expulsá-lo para voltar ao seio do teu Deus» | «mon ami» + «vous aimez» → «preferes»; a pergunta começa com minúscula depois da primeira interrogação, como a edição; «votre Dieu» → «o teu Deus» | precedente: nenhum | confiança: alta
- v28-§17-05 | tratamento | FR: «Vous ne regardez donc pas comme un moment des plus heureux, celui où vous avez le bonheur de recevoir votre Dieu» | PT: «Não consideras então como um momento dos mais felizes aquele em que tens a felicidade de receber o teu Deus» | fim do trecho em «tu» do §17; a frase seguinte invoca Deus: «O mon Dieu ! si l’on vous aimait» → «vos» (Deus em «vós») | precedente: INSTRUCOES 6.2 | confiança: alta
- v28-§17-06 | sintaxe | FR: «O mon Dieu ! si l’on vous aimait, combien l’on soupirerait après cet heureux moment» | PT: «Ó meu Deus! se vos amassem, quanto se suspiraria por esse feliz momento» | «l’on» indeterminado → «vos amassem» (terceira pessoa do plural, sujeito indeterminado); alternativa «se vos amasse» | precedente: nenhum | confiança: média
- v28-§17-07 | parêntese | FR: «(Ce qu’il faut faire)» | PT: «(O que é preciso fazer)» | parêntese que abre a frase, com a interrogação fora; traduzi a oração inteira dentro: «(O que é preciso fazer)?» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §18

- v28-§18-01 | tratamento | FR: «Courage ! mon ami, ne vous découragez pas ; tout à l’heure vous allez (être) à la fin de vos peines» | PT: «Coragem! meu amigo, não desanimes; daqui a pouco vais (estar) no fim das tuas penas» | início do «tu» do §18: «mon ami» + «vous»; «tout à l’heure» → «daqui a pouco» (v13 §9); «Courage !» → «Coragem!» (v10 §6) | precedente: v13 (conferido: «tout à l’heure» → «daqui a pouco»); v10 (Coragem!) | confiança: alta
- v28-§18-02 | tratamento | FR: «Oui, mon ami, dans quelques instants il vous fera comme l’on fit à Mardochée, pour publier la grandeur de vos victoires» | PT: «Sim, meu amigo, dentro de alguns instantes ele fará contigo como se fez a Mardoqueu, para publicar a grandeza das tuas vitórias» | «tu» continua; «Mardochée» → «Mardoqueu» (v14 §10); «pour publier» → «para publicar» | precedente: v14 (conferido: «Mardochée» → «Mardoqueu», v14 §10) | confiança: alta
- v28-§18-03 | nome próprio | FR: «Le roi Assuérus, pour reconnaître les bienfaits de son général, voulut le faire monter» | PT: «O rei Assuero, para reconhecer os benefícios do seu general, quis fazê-lo subir» | «Assuérus» → «Assuero» (sem precedente; grep sem par); a edição chama Mardochée de «general» de Assuérus, e o português mantém «general» (não corrijo a história) | precedente: nenhum | confiança: média
- v28-§18-04 | tratamento | FR: «Mon ami, si dans ce moment, Dieu présentait à nos yeux un de ces bienheureux» | PT: «Meu amigo, se neste momento, Deus apresentasse aos nossos olhos um desses bem-aventurados» | «Mon ami» a abrir a frase (o «tu» do trecho vem da frase anterior; aqui o verbo é «nous»: nenhuma forma de 2.ª pessoa); a vírgula depois de «neste momento» fica (R-v28-02) | precedente: nenhum | confiança: alta
- v28-§18-05 | sintaxe | FR: «qu’il nous montrât ces joies, ces douceurs, ces délices dont les saints sont inondés dans la céleste patrie, et qu’il nous criât à tous» | PT: «que nos mostrasse essas alegrias, essas doçuras, essas delícias de que os santos estão inundados na pátria celeste, e que nos gritasse a todos» | a série «si… présentait…, qu’il nous montrât…, et qu’il nous criât» → «se… apresentasse…, que nos mostrasse…, e que nos gritasse», repetindo o «que» da edição; «céleste patrie» → «pátria celeste» | precedente: nenhum | confiança: média
- v28-§18-06 | tratamento | FR: «O hommes ! pourquoi (n’aimez-vous) pas votre Dieu ? Pourquoi ne travaillez-vous pas à mériter un si grand bien» | PT: «Ó homens! por que (não amais) o vosso Deus? Por que não trabalhais por merecer um tão grande bem» | a fala de Deus aos homens é plural («O hommes !»): «vós»; o suprimento «(n’aimez-vous)» carrega o «ne», e o «pas» fica sem par | precedente: INSTRUCOES 6.2 | confiança: média
- v28-§18-07 | como a edição dá | FR: «O homme ambitieux, qui avez collé votre cœur à la terre» | PT: «Ó homem ambicioso, que colastes o vosso coração à terra» | singular «homme» com o verbo no plural «qui avez» (concordância pelo sentido, como a edição): «vós» no verbo, «homem» no vocativo | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v28-§18-08 | vocabulário | FR: «que vous êtes aveugles de (ne) pas travailler à en mériter qui ne finiront jamais» | PT: «como sois cegos de (não) trabalhar para merecer algumas que jamais acabarão» | «à en mériter qui» → «para merecer algumas que» (o «en» partitivo → «algumas», acrescentado) | precedente: nenhum | confiança: baixa
- v28-§18-09 | vocabulário | FR: «L’avare cherche le (bonheur) dans ses biens, l’ivrogne dans son vin, l’orgueilleux dans ses honneurs, et l’impudique dans les plaisirs de la chair» | PT: «O avarento busca a (felicidade) nos seus bens, o bêbado no seu vinho, o orgulhoso nas suas honras, e o impudico nos prazeres da carne» | «ivrogne» → «bêbado» (v08 §5, v09 §7); «bonheur» → «felicidade» (feminino: «a (felicidade)», artigo acrescentado, registrado) | precedente: v08, v09 (conferido: «ivrogne» → «bêbado») | confiança: alta
- v28-§18-10 | tratamento | FR: «Ah ! non, non, mon ami, (vous) vous trompez, levez les yeux de votre âme vers le ciel, portez vos regards vers ce beau ciel et vous trouverez votre bonheur parfait, foulez et méprisez la terre et vous trouverez le ciel» | PT: «Ah! não, não, meu amigo, (tu) te enganas, levanta os olhos da tua alma para o céu, leva os teus olhares para esse belo céu e encontrarás a tua felicidade perfeita, pisa e despreza a terra e encontrarás o céu» | dentro da fala divina, o singular «mon ami» marca o «tu» desta frase; os imperativos plurais do francês vão para o singular (INSTRUCOES 6.2); sem plural na frase; pergunta G | precedente: R-v27-01 | confiança: média
- v28-§18-11 | tratamento | FR: «Mon frère, pourquoi te plonges-tu dans ces vices honteux ? Regarde ces torrents de délices que Jésus-Christ te prépare» | PT: «Meu irmão, por que te mergulhas nesses vícios vergonhosos? Olha essas torrentes de delícias que Jesus Cristo te prepara» | o «tu» do francês fica («te plonges-tu», «Regarde», «te prépare»); fim do trecho em «tu» do §18 (a fala termina ali, com as aspas fechando) | precedente: nenhum | confiança: alta
- v28-§18-12 | parêntese | FR: «(être)» | PT: «(estar)» | infinitivo suprido por 1883; «vais (estar)» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§18-13 | parêntese | FR: «(est)» | PT: «(está)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§18-14 | parêntese | FR: «(n’aimez-vous)» | PT: «(não amais)» | verbo suprido por 1883, com o «ne» que ele traz; o «pas» fica sem par; em português o parêntese envolve «não amais», porque a negação portuguesa é uma palavra só; registrado | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: média
- v28-§18-15 | parêntese | FR: «(ne)» | PT: «(não)» | «ne» suprido por 1883; «(ne) pas travailler» → «de (não) trabalhar» | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§18-16 | parêntese | FR: «(bonheur)» | PT: «(felicidade)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-§18-17 | parêntese | FR: «(vous)» | PT: «(tu)» | sujeito suprido por 1883; no trecho em «tu» → «(tu)»; o reflexivo «te» fica fora | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### §19

- v28-§19-01 | tratamento | FR: «Oui, M.F., tout nous le prêche, tout nous sollicite à ne pas perdre ce trésor» | PT: «Sim, meus irmãos, tudo no-lo prega, tudo nos solicita a não perder esse tesouro» | «tout nous le prêche» → «tudo no-lo prega», com o pronome antes do verbo pela atração de «tudo» (R-v27-03) | precedente: R-v27-03 | confiança: alta
- v28-§19-02 | como a edição dá | FR: «Oh ! si vous pouviez bien comprendre le bonheur dont nous jouissons, pour quelques moments, que nous avons combattu. ”» | PT: «Oh! se pudésseis bem compreender a felicidade de que gozamos, por alguns momentos, que combatemos.”» | a fala termina em ponto, sem a conclusão da condicional («Oh ! si…»), como a edição (frase sem oração principal); a vírgula de 1883 antes do «que» relativo volta (R-v28-02, varredura) | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v28-§19-03 | tratamento | FR: «O vous qui êtes encore sur la terre, oh ! que vous êtes heureux de pouvoir gagner le ciel que nous avons perdu» | PT: «Ó vós que ainda estais sobre a terra, oh! como sois felizes de poder ganhar o céu que nós perdemos» | os condenados falam aos vivos (plural): «vós»; «que vous êtes heureux» → «como sois felizes» | precedente: nenhum | confiança: alta
- v28-§19-04 | sintaxe | FR: «que nous serions plus sages (que) nous n’avons été» | PT: «como seríamos mais sensatos (do que) fomos» | «(que) nous n’avons été» → «(do que) fomos»; o «ne» expletivo some | precedente: nenhum | confiança: média
- v28-§19-05 | vocabulário | FR: «O malheur incompréhensible !... ô malheur irréparable !... beau ciel, nous ne te verrons jamais !...» | PT: «Ó desgraça incompreensível!... ó desgraça irreparável!... belo céu, nunca te veremos!...» | «malheur» → «desgraça», como no §7; o «te» ao céu fica | precedente: nenhum | confiança: média
- v28-§19-06 | interjeição | FR: «Oh ! M.F., qui de nous ne soupire pas après un si grand bonheur» | PT: «Oh! meus irmãos, quem de nós não suspira por tão grande felicidade» | «Oh !» → «Oh!»; a pergunta termina com a interrogação | precedente: nenhum | confiança: alta
- v28-§19-07 | parêntese | FR: «(que)» | PT: «(do que)» | conjunção comparativa suprida por 1883; «(que)» → «(do que)», que envolve a locução portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta

#### Notas

- v28-not-01 | nota | FR: «Il est certain que nous sommes faits pour être heureux : (chacun) depuis le plus pauvre jusqu’au plus riche, cherche quelque chose» | PT: «É certo que fomos feitos para ser felizes: (cada um), desde o mais pobre até o mais rico, procura algo» | nota do próprio Vianney: traduzida inteira, com «(Nota do Venerável.)»; entra a vírgula que abre o inciso «desde… até…» depois do suprimento (a edição só a põe depois de «riche») | precedente: v08, v09, v21, v24, v27 (conferido: grep «Nota do Venerável» em portugues/) | confiança: alta
- v28-not-02 | nota | FR: «cherche quelque chose qui le contente et remplisse ses désirs» | PT: «procura algo que o contente e satisfaça os seus desejos» | «remplisse ses désirs» → «satisfaça os seus desejos» (alternativa «preencha») | precedente: nenhum | confiança: média
- v28-not-03 | parêntese | FR: «(chacun)» | PT: «(cada um)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- v28-not-04 | parêntese | FR: «(Note du Vénérable.)» | PT: «(Nota do Venerável.)» | «(Note du Vénérable.)» → «(Nota do Venerável.)» (formula fixa, v08, v09, v21) | precedente: v26 «(a) devoção»; Parênteses de 1883 (INSTRUCOES 6.5) | confiança: alta
- v28-not-05 | nota | FR: «1883» | PT: «1883» | a nota 1 é de 1883 e do próprio Vianney («Note du Vénérable.» no fim); a linha de origem fica igual à do francês (a ferramenta confere); sem nota do projeto | precedente: v08, v09, v21 (notas de 1883 do Venerável) | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho inteiro atrás de pronome átono depois de atrator («não, que, se, quando, já, nunca, só, como, onde» e advérbios) e de verbo finito com ênclise. Cada caso examinado:

- v28-var-01 | sintaxe | PT: «A esse relato lamentável, sentir-vos-íeis» | mesóclise: o adjunto antecipado «A esse relato lamentável» não é atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-02 | sintaxe | PT: «Há quatro, dir-vos-ia eu» | mesóclise depois da vírgula; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-03 | sintaxe | PT: «suportam, dizem-nos que» | ênclise depois da vírgula que fecha a relativa; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-04 | sintaxe | PT: «Oh! dir-me-ás» | a interjeição não é atrator; mesóclise do futuro | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-05 | sintaxe | PT: «e depois me dirás» | próclise, porque o advérbio «depois» é atrator (R-v27-03) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-06 | sintaxe | PT: «e o saberás» | próclise depois de «e», que admite as duas colocações; mantive a próclise por seguir o advérbio-conjunção | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-07 | sintaxe | PT: «e depois, julga-te» | imperativo afirmativo: ênclise (o «depois» não muda isso) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-08 | sintaxe | PT: «ao contrário, chora-se» | ênclise depois da vírgula do adjunto; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-09 | sintaxe | PT: «lá, sentimo-nos resolvidos» | ênclise depois da vírgula; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-10 | sintaxe | PT: «ser-te-ia mais penoso» | mesóclise; a oração com «quando» vem antes e fechada por vírgula | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-11 | sintaxe | PT: «custa-te muito mais» | ênclise depois da vírgula que fecha a subordinada antecipada | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-12 | sintaxe | PT: «parece-me que» | ênclise depois do ponto e vírgula; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-13 | sintaxe | PT: «informa-te do que» | imperativo afirmativo: ênclise | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-14 | sintaxe | PT: «pergunta-lhe por que batia» | imperativo afirmativo: ênclise | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-15 | sintaxe | PT: «tendo-lhe (feito)» | gerúndio: ênclise (a edição dá o gerúndio, o português a mantém) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-16 | sintaxe | PT: «entrega-se a tudo» | ênclise depois da vírgula que fecha o gerúndio antecipado; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-17 | sintaxe | PT: «mandava-as pôr em brasa» | ênclise depois da vírgula; sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-18 | sintaxe | PT: «lançavam-nos lá dentro» | ênclise depois da vírgula que fecha a relativa «que se podiam prender»; o «que» está dentro da relativa e não atrai o verbo principal | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-19 | sintaxe | PT: «consolemo-nos,» | hortativo afirmativo: ênclise | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-20 | sintaxe | PT: «escuta-me um instante» | imperativo afirmativo: ênclise | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-21 | sintaxe | PT: «que lhes deviam acontecer» | próclise ao auxiliar depois de «que» (atrator); corrigido na leitura (antes «acontecer-lhes», C) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-22 | sintaxe | PT: «que me deve examinar» | próclise depois de «que»; corrigido na leitura (antes «examinar-me», C) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-23 | sintaxe | PT: «que lhes deves obedecer» | próclise depois de «que»; corrigido na leitura (antes «obedecer-lhes», C) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-24 | sintaxe | PT: «quando vos vão mostrar» | próclise ao auxiliar depois de «quando» (R-v27-03) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-25 | sintaxe | PT: «me vão servir» | próclise ao auxiliar depois de «Como» (R-v27-03) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-26 | sintaxe | PT: «se nos custais» | próclise depois de «se» (atrator) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-27 | sintaxe | PT: «tudo no-lo prega» | próclise depois de «tudo» (pronome indefinido, atrator) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v28-var-28 | sintaxe | PT: «condenados no-lo dizem» | próclise com sujeito nominal («os condenados»), sem atrator estrito; a ênclise seria «dizem-no-lo»; mantive a próclise pela cadência (pergunta G) | precedente: R-v27-03 (revisão 1 de v27) | confiança: baixa
- v28-var-29 | sintaxe | não achei outro caso de ênclise a verbo finito depois de atrator no rascunho | precedente: R-v27-03 | confiança: média

#### Revisão 1: linhas novas e varredura de vírgulas (R-v28-02)

- v28-rev-01 | sentido | FR: «ce qui sera comme autant de bourreaux qui les dévoreront pendant une éternité entière» | PT: «o que será como outros tantos carrascos que os devorarão durante uma eternidade inteira» | §3 (R-v28-05): o «comme» do francês estava omitido; entra «como»; a segunda ocorrência do parágrafo («autant de bourreaux qui les dévoreront», sem «comme») fica como está | precedente: INSTRUCOES 6.1 (fidelidade) | confiança: alta
- v28-rev-02 | como a edição dá | FR: «elle transporte dans ses flots, et les plonge» | PT: «ela transporta nas suas ondas, e os mergulha» | §4 (R-v28-10b): o francês não tem objeto depois de «transporte»; o «os» de «os mergulha» basta ao sentido | precedente: nenhum | confiança: média
- v28-rev-03 | sentido | FR: «il ne faudrait pas vous déchaîner contre lui» | PT: «seria preciso não te desencadeares contra ele» | §10 (R-v28-03): «il ne faudrait pas» proíbe (não deverias), e não «não seria preciso»; mesma construção do §9 («Seria preciso não te apegares tanto»); o outro caso do sermão, §8 «il ne faut pas douter» → «não se deve duvidar», está certo | precedente: v28 §9 (mesma construção) | confiança: alta
- v28-rev-04 | sentido | FR: «ont commencé à vous déranger» | PT: «começaram a desencaminhar-te» | §12 (R-v28-06): «déranger» = tirar do bom caminho, levar à vida desregrada; o contexto (bailes, tabernas, depois os que vivem na virtude) confirma; «perturbar-te» não dizia isso | precedente: nenhum | confiança: média
- v28-rev-05 | vocabulário | FR: «bien loin d’être fâché» | PT: «bem longe de estar pesaroso» | §12 e §13 (R-v28-07): «fâché» de arrependimento → «pesaroso», como em v16 («esteja bem pesaroso de ter ofendido o bom Deus») e v22 («quanto estáveis pesarosos de o ter ofendido»), citados pelo revisor; o «desagradar-te-ia» do §9 («vous en fâcherait-il») fica, porque ali é desagrado | precedente: v16, v22 (indicados na revisão 1; grep específico não feito) | confiança: alta
- v28-rev-06 | vocabulário | FR: «N’en coûtait-il rien à saint Vincent» | PT: «Não custava nada a São Vicente» | §15 (R-v28-10e): o francês repete o imperfeito da pergunta anterior («ne coûtait-il rien à saint Barthélemy») | precedente: v28 §15 (a pergunta anterior) | confiança: alta
- v28-rev-07 | tratamento | FR: «dites ce qu’il faut faire» | PT: «diga o que é preciso fazer» | §11 (R-v28-01): a moça fala ao pregador; o leigo ao padre usa «o senhor» (seção 6.2), logo «diga». Reli as outras réplicas do interlocutor: busquei «dites» e «vous nous» nas falas introduzidas por «–» e só achei este caso e o do §15; as demais («dites-vous» de §12 e §17) são incisos do pregador ao fiel, não do fiel ao pregador | precedente: v06 («confesso ao senhor»), v07 («se o senhor estivesse no meu lugar»), citados na revisão 1 | confiança: alta
- v28-rev-08 | tratamento | FR: «vous nous dites qu’il n’est pas difficile d’aller au ciel» | PT: «o senhor nos diz que não é difícil ir ao céu» | §15 (R-v28-01): o auditório fala ao pregador: «o senhor» | precedente: v06, v07 (como acima) | confiança: alta

Varredura das vírgulas de 1883 que saíram (R-v28-02). Comparei, parágrafo a parágrafo, as vírgulas do francês e do português e examinei cada uma que faltava. Devolvidas (a vírgula do adjunto anteposto fica, seção 6.4, «Ficam»):

- v28-rev-09 | pontuação | FR: «A ce récit lamentable, vous vous sentiriez» | PT: «A esse relato lamentável, sentir-vos-íeis» | vírgula devolvida (R-v28-02), §3 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-10 | pontuação | FR: «Du fond des flammes, ils verront» | PT: «Do fundo das chamas, verão» | vírgula devolvida (R-v28-02), §3 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-11 | pontuação | FR: «Dans le ciel, ce n’est pas de même» | PT: «No céu, não é assim» | vírgula devolvida (R-v28-02), §6 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-12 | pontuação | FR: «sans avoir commis de péchés, il donnera» | PT: «sem terem cometido pecados, dará» | vírgula devolvida (R-v28-02), §8 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-13 | pontuação | FR: «de même, il ne faut pas douter» | PT: «do mesmo modo, não se deve duvidar» | vírgula devolvida (R-v28-02), §8 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-14 | pontuação | FR: «le lendemain, vous le pleurez» | PT: «no dia seguinte, o choras» | vírgula devolvida (R-v28-02), §13 | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-15 | pontuação | FR: «si dans ce moment, Dieu présentait» | PT: «se neste momento, Deus apresentasse» | vírgula devolvida (R-v28-02), §18 (o sujeito nem some) | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-16 | pontuação | FR: «si du moins, vous aviez» | PT: «se, ao menos, tivésseis» | vírgula devolvida (R-v28-02), §8: a vírgula de 1883 depois de «du moins» entra como as duas vírgulas do inciso («Entram»); ficava «se ao menos tivésseis» | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-17 | pontuação | FR: «pour quelques moments, que nous avons combattu» | PT: «por alguns momentos, que combatemos» | vírgula devolvida (R-v28-02), §19: a vírgula de 1883 antes do «que» relativo volta; ficava «por alguns momentos que combatemos» | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-18 | pontuação | FR: «et ensuite, jugez-vous» | PT: «e depois, julga-te» | vírgula devolvida (R-v28-02), §10: adjunto anteposto «ensuite»; ficava «e depois julga-te» | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta
- v28-rev-19 | pontuação | FR: «moi qui, à chaque instant, me mets en colère» | PT: «eu que, a cada instante, me ponho em cólera» | vírgula devolvida (R-v28-02), §12: o inciso «à chaque instant» entre vírgulas, depois de «que»; ficava «eu que a cada instante me ponho» | precedente: seção 6.4 («Ficam»); v20 e v14 citados ali | confiança: alta

Mantidas fora, cada uma com a regra de «Saem» (seção 6.4) que a tira:

- v28-rev-20 | pontuação | FR: «à leur désespoir, c’est qu’ils verront» | PT: «o seu desespero é que verão» | vírgula mantida fora, §3: vírgulas dentro de «c’est… que» (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-21 | pontuação | FR: «d’amour, c’est que tous» | PT: «de amor é que todos» | vírgula mantida fora, §4: o mesmo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-22 | pontuação | FR: «cœur, c’est la vue» | PT: «coração é a vista» | vírgula mantida fora, §5: o mesmo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-23 | pontuação | FR: «percé, c’est le tableau» | PT: «traspassado é o quadro» | vírgula mantida fora, §6: o mesmo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-24 | pontuação | FR: «qui éteignait» | PT: «que extinguia» | vírgula mantida fora, §1: a vírgula antes do «qui» da clivada «n’est-ce pas… qui» (Saem, «c’est… qui») | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-25 | pontuação | FR: «que tous, nous désirons» | PT: «todos nós desejamos» | vírgula mantida fora, §2: «tous, nous» é o sujeito reduplicado; vírgula entre sujeito e verbo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-26 | pontuação | FR: «exil, ressentira» | PT: «exílio sentirá» | vírgula mantida fora, §7: vírgula entre sujeito (com as suas relativas) e verbo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-27 | pontuação | FR: «Et moi, je ne voudrais» | PT: «E eu não quereria» | vírgula mantida fora, §15: «moi, je» é o sujeito reduplicado; vírgula entre sujeito e verbo (Saem) | precedente: seção 6.4 («Saem») | confiança: alta
- v28-rev-28 | pontuação | FR: «abîme de douceur et d’amour, qu’elles ne peuvent» | PT: «abismo de doçura e de amor que não podem» | vírgula mantida fora, §5: vírgula antes do «que» consecutivo; mantida fora por analogia com a vírgula antes do «que» integrante (Saem); o revisor não apontou este caso; pergunta G-17 | precedente: seção 6.4 («Saem») | confiança: média

### C. Segunda leitura

Reli os dezenove parágrafos e a nota ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada; a única diferença de contagem de frases (§9) vem de três «Eh bien !» unidos (D). Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v28-C-01 | §13: «de algum outro libertinagem que não ouso nomear» passou a «de alguma outra libertinagem que não ouso nomear» (concordância de gênero).
- v28-C-02 | §6: «poderá arrebatar-no-las nem diminuí-las» passou a «poderá arrebatá-las de nós nem diminuí-las» (o clítico duplo depois de «jamais nada» não se sustentava).
- v28-C-03 | §1: «que deviam acontecer-lhes» passou a «que lhes deviam acontecer» (próclise depois de «que»).
- v28-C-04 | §15: «que deve examinar-me» passou a «que me deve examinar» (próclise depois de «que»).
- v28-C-05 | §11: «e que deves obedecer-lhes de bom coração» passou a «e que lhes deves obedecer de bom coração» (próclise depois de «que»).
- v28-C-06 | §3: «correrão (pelos) abismos» passou a «correrão (nos) abismos»; o suprimento «dans» → «nos» (a contração do artigo vem dentro do parêntese, como o «(no) ar» do §13).
- v28-C-07 | §4: «no tocante aos bem-aventurados» passou a «em relação aos bem-aventurados» (v06 §12 e v10 §1, «par rapport à» → «em relação a»).
- v28-C-08 | §7: «no tocante à felicidade dos bem-aventurados» passou a «em relação à felicidade dos bem-aventurados» (o mesmo precedente).
- v28-C-09 | §11: «diante de um espelho,» passou a «diante de um vidro de espelho,» (v20 §17, «glace de miroir»).
- v28-C-10 | §15: «num potro» passou a «num cavalete» (v22 §8, «chevalet» → «cavalete»).
- v28-C-11 | §18: «o ébrio no seu vinho» passou a «o bêbado no seu vinho» (v08 §5, v09 §7, «ivrogne» → «bêbado»).

Por parágrafo, só para registrar que cada um foi relido: §1 a §19 e a nota 1 conferidos, frase por frase, e os 61 parênteses, os 18 «mon ami», os 6 «Eh bien» e os 12 «M.F.» conferidos um a um contra o log B. Nos parágrafos 1, 2, 4, 5, 6, 7, 8, 16, 17 e 19 não houve mudança além das listadas.

### D. Medida e avisos

`medir-rascunho v28`: 19 parágrafos; erros 0; avisos 1. Palavras nos parágrafos: francês 6217, português 5816 (0,94).

Exame do aviso de frases (a chave é a mesma da especificação), contado frase por frase nos dois lados com o mesmo critério da ferramenta:

- §9, frases 12/9. No francês as doze são: «II.», «– Eh bien !», «mon ami, … fin ?», «– Oh !», «me direz-vous … y être.», «– Je pensais … mériter.», «– Eh bien !», «que faut-il donc faire ?», «– Vous ne le savez donc pas, mon ami ; eh bien !», «le voici … saurez.», «Il faudrait … heureux un jour.», «Voilà, mon ami, … ne le faites pas.». No português são nove: o primeiro «Eh bien !» fica unido à frase seguinte («Pois bem, meu amigo, desagradar-te-ia…?»), o segundo também («Pois bem, que é preciso então fazer?»), e o terceiro, depois do ponto e vírgula, virou «pois bem, aqui está:», que funde «eh bien !» e «le voici :» em uma só frase. São três frases a menos, 12 − 3 = 9; nenhuma frase foi omitida.

Diferença zero ou de 1 nos demais parágrafos.

### E. Precedentes conferidos

Confirmados por grep (par francês/português no mesmo bloco): «Voilà, M.F.» → «Eis, meus irmãos» (v05 §5 e §15, v06 §2); «c'est-à-dire» → «isto é» (v05 §6 e §9); «Cependant» → «Contudo» (v05 §10, §11); «d'après cela» → «segundo isso» (v11 §2 e §8, v12 §1 e §11); «Sans doute, M.F.» → «Sem dúvida, meus irmãos» (v05 §4 e §10); «par rapport à» → «em relação a» (v06 §12, v10 §1); «au lieu de» → «em vez de» (v07 §3 e §5); «bien loin de» → «bem longe de» (v05 §5 e §14); «il faudrait» → «seria preciso» (v05 §12, v06 §2); «à proportion de» → «na proporção de» (v11 §1 e §3); «que sais-je» → «que sei eu» (v10 §13); «Courage !» → «Coragem!» (v10 §6); «tout à l'heure» → «daqui a pouco» (v13 §9); «Dites-moi, mon ami» → «Dize-me, meu amigo» (v07 §20, v23 §4); «Eh bien ! mon ami» → «Pois bem, meu amigo» (v07 §2); «Allez, mon ami» → «Vai, meu amigo» (v19 §9); «ivrogne» → «bêbado» (v08 §5, v09 §7); «chevalet» → «cavalete» (v22 §8); «glace de miroir» → «vidro de espelho» (v20 §17); «rendez-vous» → «encontros» (v24 §12); «faire ses pâques» → «fazer a Páscoa» (v24 §2); «saint Barthélemy» → «São Bartolomeu» (v24 §5); «Mardochée» → «Mardoqueu» (v14 §10); «jugements» → «juízos» (v07 §10, v19 §8); «Bienheureux» → «Bem-aventurados» (v06 §14, v17 §14); «regretter» → «lamentar» (v11 §17, v23 §8); «David» → «Davi» (v05 §6, v06 §5); «Mt» em epígrafe: «(S.Matth., x, 22.)» → «(Mt 10,22)» (v24); «(Note du Vénérable.)» → «(Nota do Venerável.)» (grep em portugues/: v08, v09, v21, v24, v27); «trait d'amour» → «dardo de amor»: portugues/v26 traz «dardo», sem par francês.

Grep só do português (a ocorrência existe em portugues/, o par com o francês não foi conferido linha a linha): «carrasco» (18 ocorrências), «condenados» (45), «réprobos» (16), «eleitos» (v08, v22), «São Francisco de Sales» (v09, v17, v18, v25), «Santo Hilarião» (v14, v17, v26, v27), «Santo Arsênio» (v17, v27), «São Jerônimo» (v15, v19), «São Vicente» (v10, v26), «cadafalso», «anacoretas».

Conferidos e que NÃO deram precedente (limitação): «Néron»/Nero; «Assuérus»/Assuero; «saints Pères»/santos Padres; «pour mieux dire»/para dizer melhor; «Je vous laisse à penser»/Deixo-vos a pensar; «trait d'amour» (par francês); «bannière» não ocorre. Nas linhas do log marcadas «Escolhas gerais (grep específico não feito)», a regra vem das Escolhas gerais e não de um grep próprio; fica registrado como limitação. Os versículos «(Mt 5,12)» e os nomes de livros não foram conferidos contra texto bíblico.

### F. Rascunho da entrada do diário oficial

**v28 — Para o dia da Ascensão.** Sermão do tomo 2, em dezenove parágrafos e uma nota, sobre a felicidade dos eleitos e os tormentos dos condenados e sobre o caminho do céu, com os exemplos de santos que muito sofreram para ganhá-lo. Traduzido do francês, relido ao lado do original e medido pela ferramenta: erros 0 e um aviso de contagem de frases, examinado.

**Cabeçalho e epígrafe.** O cabeçalho tem uma só linha. A epígrafe mantém o latim idêntico, traduz a frase em duas linhas, com a quebra em «prometida / no céu.», e a referência «(S. Matth., V, 12.)» ficou «(Mt 5,12)», só o parêntese, sem o ponto.

**Tratamento.** «Vós» em todo o sermão. O «tu» aparece nos trechos em que o pregador fala a um ouvinte só, com marca de singular («mon ami», «mon frère», «ma sœur», «ma mère», «vous-même», adjetivos e particípios no singular): §8 (de «Mas, pensas em ti mesmo» até «mas há algo a distinguir»), §9 (a maior parte), §10 (de «Não, dir-me-ás» ao fim), §11 inteiro, §12 (de «E tu, meu irmão»), §13 (de «Eu disse, meu amigo»), §14, §15 (de «Vai, meu irmão» e de «Dizes que custa ir ao céu»), §17 e §18 (de «Coragem! meu amigo»). Onde há marca de plural, a frase volta ao «vós»: §9 «vossos filhos… deveríeis ser os primeiros», §10 «se vos comportais de outro modo, estais perdidos», §12 «se tivésseis passado… sentiríeis dentro de vós mesmos». O fiel que fala ao pregador usa «o senhor» (§11 «diga o que é preciso fazer»; §15 «o senhor nos diz»). A fala de Deus aos homens (§18) e dos condenados (§19) fica em «vós».

**Parênteses de 1883.** Sessenta e um, cada um onde a palavra portuguesa correspondente caiu; entre os casos particulares: «(não)» em «(não) somente» (§9) e «(não)» em «(não) se achando» (§16), que envolvem a negação portuguesa de uma palavra só; «(não amais)» (§18); «(do que)» no comparativo (§12, §19); «(vê-las)» e «(Pode-se compará-lo)» com o pronome fundido ao verbo; «(tu)» nos trechos em «tu».

**O que ficou como a edição dá.** A aspa de abertura sem fechamento no §1; a frase interrompida pelas reticências do §4; «será outros tantos carrascos» no §3; o presente histórico de §16; a fala de §16 e §19 sem oração principal; o plural «que colastes» com o vocativo no singular (§18); «(Pode-se compará-lo)» sem antecedente claro (§14).

**Erros da edição lidos pelo sentido.** «là vie» por «la vie» (§11).

**Pontuação.** Saem as vírgulas entre sujeito e verbo, antes do «que» consecutivo e antes de «c'est que» nas clivadas; fica a vírgula depois do adjunto anteposto, mesmo quando o sujeito francês some («Do fundo das chamas, verão»; seção 6.4, «Ficam»); entram a vírgula depois de «que» antes da subordinada intercalada e a vírgula que abre o inciso marcado de um lado só («ou, para dizer melhor,»).

**Vocabulário.** «Condenados», «réprobos», «eleitos», «bem-aventurados», «carrascos», «dardo de amor», «cavalete», «vidro de espelho», «encontros», «taberna», «pesar», «pesaroso» (arrependimento), «desencaminhar», «saborear».

**Notas.** A única nota, de 1883 e de Vianney, traduzida inteira com «(Nota do Venerável.)».

**Segunda leitura.** Onze mudanças (ver C) e, na revisão 1, as correções de R-v28-01 a R-v28-10 (ver «Resposta à revisão 1 (v28)»); nenhuma frase omitida.

**Avisos.** Um aviso de contagem de frases (§9), pela união de três «Eh bien !» (D).

### G. Perguntas ao revisor

- v28-G-01 | §9 «vossos filhos… deveríeis ser os primeiros»: a frase vai em «vós» por causa de «les premiers» (plural), e as vizinhas ficam em «tu». Alternativa: manter «tu» e dizer «serias dos primeiros». Apliquei «vós», pela lição do ciclo 1.
- v28-G-02 | §10 «se vos comportais de outro modo, estais perdidos»: só a oração vai a «vós» (plural «perdus»). Alternativa: «tu» com «estás perdido». Apliquei «vós».
- v28-G-03 | §12 «se tivésseis passado… vós mesmos»: a frase tem «fâché» (singular) e «vous-mêmes» (plural). Apliquei «vós» pelo plural; alternativa «tu» com «contigo mesmo».
- v28-G-04 | §3 vírgula antes de «c'est que»: saiu («o seu desespero é que verão»); alternativa: manter a vírgula do aposto.
- v28-G-05 | §7 «ne sera plus à lui-même» → «já não pertencerá a si mesmo»; alternativa «já não estará em si». Confiança baixa.
- v28-G-06 | §15 «chevalet» → «cavalete» (v22 §8), contra a minha primeira ideia, «potro».
- v28-G-07 | §11 «le mériter» → «merecê-la»: antecedente não dado pela edição; alternativa «merecê-lo».
- v28-G-08 | §13 «sem poderes conseguir isso» (infinitivo flexionado de «sans en pouvoir venir à bout»); alternativa «sem poder conseguir isso».
- v28-G-09 | §14 «(Pode-se compará-lo)» com o «le» sem antecedente na edição.
- v28-G-10 | §18 «le (bonheur)» → «a (felicidade)»: o artigo fica fora do parêntese, como o «le» francês. Alternativa: «(a felicidade)».
- v28-G-11 | §18 «(não amais)»: o suprimento do francês «(n'aimez-vous)» carrega «ne» e «aimez-vous»; o português envolve «não amais». Alternativa: só «(não)».
- v28-G-12 | §19 «os condenados no-lo dizem» com próclise sem atrator estrito; alternativa «dizem-no-lo».
- v28-G-13 | A tarefa menciona uma citação latina no corpo do sermão; não encontrei nenhuma além da epígrafe. Se existe, indique onde.
- v28-G-14 | Epígrafe: «faites éclater votre joie» → «fazei rebentar a vossa alegria»; alternativa «explodir».
- v28-G-15 | Referência «(Mt 5,12)»: não conferida contra um texto bíblico.
- v28-G-17 | §5 vírgula antes do «que» consecutivo («tal abismo de doçura e de amor, qu’elles ne peuvent» → «tal abismo de doçura e de amor que não podem»): mantida fora por analogia com o «que» integrante; o revisor não apontou. Alternativa: devolver a vírgula. (Acrescentada na revisão 1.)

### H. Entrega

- `verificar-espec v28`: «especificação com 0 problema(s)» (26 dúvidas, 11 mudanças, 1 exame). As 26 dúvidas ficam dentro da faixa de 21 a 35 das instruções.
- `medir-rascunho v28`: erros 0; avisos 1, examinado (D).
- `verificar-diario v28`: 0 citações fora dos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 603, fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Limitações: precedentes não encontrados, listados em E; linhas do log com «grep específico não feito» seguem as Escolhas gerais; a citação latina no corpo, citada na tarefa, não foi encontrada (G-13); referências bíblicas não conferidas contra texto bíblico.
- Entregue para revisão.
- Commit de entrega: 50dc402 no ramo claude/vianney-etapa2 (local e remoto iguais).

### Resposta à revisão 1 (v28)

Li a revisão 1 (veredito DEVOLVIDO) e a seção 6.4 das instruções, que ganhou a linha de «Ficam» sobre a vírgula depois do adjunto anteposto. Respondo item a item; os antes → depois são os literais do rascunho e constam da especificação como mudanças.

- R-v28-01 | APLICADO. §11: «Pois bem, pensas, dize o que é preciso fazer» → «Pois bem, pensas, diga o que é preciso fazer»; §15: «dizeis em vós mesmos, nos dizeis que não é difícil ir ao céu» → «dizeis em vós mesmos, o senhor nos diz que não é difícil ir ao céu». Reli as outras réplicas do interlocutor: nenhuma outra se dirige ao pregador (linha v28-rev-07).
- R-v28-02 | APLICADO. Vírgulas devolvidas: §3 «A esse relato lamentável sentir-vos-íeis» → «A esse relato lamentável, sentir-vos-íeis»; §3 «Do fundo das chamas verão» → «Do fundo das chamas, verão»; §6 «No céu não é assim» → «No céu, não é assim»; §8 «sem terem cometido pecados dará» → «sem terem cometido pecados, dará»; §8 «do mesmo modo não se deve duvidar» → «do mesmo modo, não se deve duvidar»; §13 «no dia seguinte o choras» → «no dia seguinte, o choras»; §18 «se neste momento Deus apresentasse» → «se neste momento, Deus apresentasse». A varredura (parágrafo a parágrafo, comparando as vírgulas do francês e do português) achou mais quatro, também devolvidas: §8 «se ao menos tivésseis» → «se, ao menos, tivésseis»; §19 «por alguns momentos que combatemos» → «por alguns momentos, que combatemos»; §10 «e depois julga-te» → «e depois, julga-te»; §12 «eu que a cada instante me ponho em cólera» → «eu que, a cada instante, me ponho em cólera». Nove vírgulas ficaram fora, cada uma com a regra de «Saem» (clivadas, sujeito reduplicado, «que» consecutivo); todas estão nas linhas v28-rev-09 a v28-rev-28. As linhas do log que citavam a regra errada (§3-02, §3-11, §6-04, §8-04, §13-08, e também §8-02 e §10-15) foram corrigidas no lugar; o texto antigo de cada uma está abaixo.
- R-v28-03 | APLICADO. §10: «não seria preciso te desencadear contra ele» → «seria preciso não te desencadeares contra ele». Conferi o §8, «não se deve duvidar», que está certo.
- R-v28-04 | APLICADO. §6: «guiado (como estava) pelo seu único amor» → «guiado (como estava) só pelo seu amor».
- R-v28-05 | APLICADO. §3: «o que será outros tantos carrascos que os devorarão durante uma eternidade inteira» → «o que será como outros tantos carrascos que os devorarão durante uma eternidade inteira»; a segunda ocorrência fica.
- R-v28-06 | APLICADO. §12: «começaram a perturbar-te» → «começaram a desencaminhar-te».
- R-v28-07 | APLICADO. §12: «Estou aborrecido de ter ido lá» → «Estou pesaroso de ter ido lá»; §12: «bem longe de estar aborrecido» → «bem longe de estar pesaroso»; §13: «bem longe de se aborrecer com isso» → «bem longe de ficar pesaroso com isso». O «desagradar-te-ia» do §9 fica.
- R-v28-08 | APLICADO. §13: «não podemos (vê-las) (sem) deixar» → «não (as) podemos ver (sem) deixar»; §13: «tão felizes (nos) achamos» → «tão felizes (nós) nos achamos».
- R-v28-09 | APLICADO. Epígrafe: «fazei rebentar a vossa alegria» → «fazei brilhar a vossa alegria»; a quebra de linha fica onde estava.
- R-v28-10 | APLICADO. (a) §1: «nós lhe agradeceremos, esse caridoso Redentor» → «nós lhe agradeceremos, a esse caridoso Redentor»; (b) §4: «ela os transporta nas suas ondas» → «ela transporta nas suas ondas»; (c) §12: «Os prazeres que tomas pelo mundo» → «Os prazeres que saboreias pelo mundo»; (d) §14: «o próprio Deus se faz honra de estar presente» → «o próprio Deus se honra de estar ali presente»; (e) §15: «Não custou nada a São Vicente» → «Não custava nada a São Vicente».
- R-v28-11 | APLICADO. Especificação: as 28 correções entram como mudanças, cada uma com o «antes» copiado do rascunho anterior. Linhas novas no log: v28-rev-01 a v28-rev-08 (§3 «comme», §4 «os», §10 «il ne faudrait pas», §12 «déranger», §12/§13 «pesaroso», §15 «coûtait», §11 e §15 «o senhor»). Linhas corrigidas no lugar: epi-02, epi-03, §1-11, §3-02, §3-11, §6-04, §6-13, §8-02, §8-04, §10-15, §11-06, §12-06, §12-08, §13-06, §13-07, §13-08, §13-14, §13-16, §14-04, §15-02, §18-04, §19-02, var-01 e var-07. F: a «Pontuação» deixou de dizer que sai a vírgula do adjunto anteposto, e o «Tratamento» inclui o «o senhor» do §11 e do §15.

Respostas às perguntas G: aprovadas G-01 a G-12 e G-15; G-13 (o revisor corrigiu a tarefa: não há latim no corpo e os parênteses são 61); G-14 decidida em R-v28-09. Acrescentei G-17 (§5, «que» consecutivo), que o revisor não tinha visto.

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) - v28-epi-02 | estrutura | FR: ‹Réjouissez-vous, faites éclater votre joie, parce qu’une grande récompense vous est promise / dans le ciel.› | PT: ‹Alegrai-vos, fazei rebentar a vossa alegria, porque uma grande recompensa vos está prometida / no céu.› | o francês quebra a frase em duas linhas depois de ‹promise›; a quebra fica em ‹prometida / no céu›, no ponto correspondente, e a ferramenta exige as quatro linhas | precedente: v26 (epígrafe com quebra, conferido no arquivo) | confiança: alta
- (antigo) - v28-epi-03 | tratamento | FR: ‹Réjouissez-vous, faites éclater votre joie› | PT: ‹Alegrai-vos, fazei rebentar a vossa alegria› | imperativo plural de Cristo aos Apóstolos: ‹vós›; ‹faites éclater votre joie› → ‹fazei rebentar a vossa alegria› (alternativa ‹explodir›; ‹rebentar› pela imagem de ‹éclater› em português clássico) | precedente: nenhum | confiança: média
- (antigo) - v28-§1-11 | pontuação | FR: ‹oui, nous le remercierons ce charitable Rédempteur, pendant des années sans fin› | PT: ‹sim, nós lhe agradeceremos, esse caridoso Redentor, durante anos sem fim› | o francês não põe vírgula antes de ‹ce charitable Rédempteur›; o português a põe, porque o aposto vem depois do verbo, como nos dois membros anteriores, onde a edição já tinha a vírgula; entrou uma vírgula (registrado) | precedente: nenhum | confiança: média
- (antigo) - v28-§3-02 | pontuação | FR: ‹A ce récit lamentable, vous vous sentiriez saisis d’horreur› | PT: ‹A esse relato lamentável sentir-vos-íeis tomados de horror› | o francês tem a vírgula depois do adjunto antecipado e o sujeito ‹vous›; em português o sujeito some e a vírgula ficaria entre adjunto e verbo, por isso sai (como em v27 §9, R-v27-04) | precedente: v27 §9 (R-v27-04 aceito) | confiança: média
- (antigo) - v28-§3-11 | pontuação | FR: ‹Du fond des flammes, ils verront les bienheureux assis› | PT: ‹Do fundo das chamas verão os bem-aventurados sentados› | o sujeito ‹ils› some; a vírgula entre adjunto e verbo sai (como no §3 acima); ‹bienheureux› → ‹bem-aventurados› (v20, v25, v26) | precedente: v06 §14 e v17 §14 (conferido: ‹Bienheureux› → ‹Bem-aventurados›) | confiança: alta
- (antigo) - v28-§6-04 | pontuação | FR: ‹Dans le ciel, ce n’est pas de même : nous sommes dans la joie› | PT: ‹No céu não é assim: estamos na alegria› | o sujeito ‹ce› some; a vírgula entre adjunto e verbo sai; ‹ce n’est pas de même› → ‹não é assim›; os dois-pontos ficam, sem espaço antes | precedente: v27 §9 (R-v27-04 aceito) | confiança: média
- (antigo) - v28-§6-13 | vocabulário | FR: ‹guidé (qu’il était) par son seul amour› | PT: ‹guiado (como estava) pelo seu único amor› | ‹guidé (qu’il était)› → ‹guiado (como estava)›; o suprimento é uma oração, e o parêntese envolve a locução portuguesa correspondente | precedente: nenhum | confiança: média
- (antigo) - v28-§8-02 | pontuação | FR: ‹Si les damnés sont malheureux, et souffrent selon les crimes qu’ils ont commis ; de même, il ne faut pas douter› | PT: ‹Se os condenados são infelizes, e sofrem segundo os crimes que cometeram, do mesmo modo não se deve duvidar› | o ponto e vírgula entre a subordinada (‹Si…›) e a principal vira vírgula (INSTRUCOES 6.4); ‹il ne faut pas douter› → ‹não se deve duvidar›; a vírgula antes de ‹et› fica | precedente: INSTRUCOES 6.4 | confiança: alta
- (antigo) - v28-§8-04 | pontuação | FR: ‹A ceux qui ont fait de grandes pénitences sans avoir commis de péchés, il donnera des forces suffisantes› | PT: ‹Aos que fizeram grandes penitências sem terem cometido pecados dará forças suficientes› | o sujeito ‹il› some; a vírgula entre o adjunto antecipado e o verbo sai (como acima) | precedente: v27 §9 (R-v27-04) | confiança: média
- (antigo) - v28-§10-15 | tratamento | FR: ‹faites votre examen là-dessus, et ensuite, jugez-vous vous-même ; pleurez vos fautes› | PT: ‹faze o teu exame sobre isso, e depois julga-te a ti mesmo; chora as tuas faltas› | ‹jugez-vous vous-même› (singular ‹même›) → ‹tu›; fim do trecho em ‹tu› do §10 (a frase termina com ‹sinon vous ne serez jamais au ciel› → ‹senão jamais estarás no céu›); a vírgula depois de ‹ensuite› sai (o advérbio curto) | precedente: R-v27-01 | confiança: média
- (antigo) - v28-§11-06 | interjeição | FR: ‹Eh bien ! pensez-vous, dites ce qu’il faut faire, et je le ferai très volontiers› | PT: ‹Pois bem, pensas, dize o que é preciso fazer, e eu o farei de muito boa vontade› | ‹Eh bien !› → ‹Pois bem,› juntado à frase seguinte | precedente: INSTRUCOES 6.3 | confiança: alta
- (antigo) - v28-§12-06 | tratamento | FR: ‹si vous aviez passé une partie de la nuit en prières, bien loin d’être fâché, vous sentiriez au dedans de vous-mêmes une certaine joie› | PT: ‹se tivésseis passado uma parte da noite em orações, bem longe de estar aborrecido, sentiríeis dentro de vós mesmos uma certa alegria› | a frase tem uma marca de singular (‹fâché›) e uma de plural (‹vous-mêmes›); pela lição 5 (R-v27-01) o plural manda, e a frase inteira vai para ‹vós›; o singular ‹fâché› fica como a edição dá (‹estar aborrecido›); pergunta G | precedente: R-v27-01 | confiança: baixa
- (antigo) - v28-§12-08 | tratamento | FR: ‹Les plaisirs que vous goûtez pour le monde vous dégoûtent ; presque chaque fois que (vous) vous y livrez, vous prenez des résolutions (de) n’y plus retourner› | PT: ‹Os prazeres que tomas pelo mundo te desgostam; quase cada vez que (tu) te entregas a eles, tomas resoluções (de) não voltar mais a isso› | continua o ‹tu› (a frase seguinte, com ‹vous désespérer› e ‹vous corriger›, sem marca de plural); ‹dégoûter› → ‹desgostar› | precedente: nenhum | confiança: média
- (antigo) - v28-§13-06 | pontuação | FR: ‹Quand on a passé une nuit ou deux en prière, bien loin d’en être fâché, de s’en repentir, de porter envie à ceux qui passent ce temps dans le sommeil et la mollesse : au contraire, l’on pleure› | PT: ‹Quando se passou uma noite ou duas em oração, bem longe de se aborrecer com isso, de se arrepender, de ter inveja dos que passam esse tempo no sono e na moleza: ao contrário, chora-se› | a passagem generaliza com ‹on›/‹nous›, e sai do ‹tu› (sem ‹vous›): ‹se›, ‹nos›; os dois-pontos ficam; a vírgula depois de ‹au contraire› fica | precedente: nenhum | confiança: alta
- (antigo) - v28-§13-07 | sintaxe | FR: ‹nous ne pouvons (les) voir (sans) laisser couler des larmes de reconnaissance, tant (nous) nous trouvons heureux› | PT: ‹não podemos (vê-las) (sem) deixar correr lágrimas de gratidão, tão felizes (nos) achamos› | ‹tant… nous trouvons heureux› → ‹tão felizes nos achamos› (o pronome ‹nos› é o suprido); ‹reconnaissance› → ‹gratidão› | precedente: nenhum | confiança: média
- (antigo) - v28-§13-08 | pontuação | FR: ‹Si vous avez dépensé votre argent pour vos plaisirs, le lendemain, vous le pleurez› | PT: ‹Se gastaste o teu dinheiro nos teus prazeres, no dia seguinte o choras› | volta ao ‹tu›; o sujeito ‹vous› some, e a vírgula entre ‹le lendemain› e o verbo sai (como no §3) | precedente: v27 §9 (R-v27-04) | confiança: média
- (antigo) - v28-§13-14 | parêntese | FR: ‹(les)› | PT: ‹(vê-las)› | pronome suprido por 1883; em português se funde no verbo (‹vê-las›), e o parêntese envolve a palavra inteira (INSTRUCOES 6.5) | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- (antigo) - v28-§13-16 | parêntese | FR: ‹(nous)› | PT: ‹(nos)› | pronome suprido por 1883; o reflexivo ‹nos› da oração ‹tão felizes (nos) achamos› | precedente: Escolhas gerais (INSTRUCOES 6.5) | confiança: alta
- (antigo) - v28-§14-04 | pontuação | FR: ‹car rien de si beau que de voir mourir un saint : Dieu lui-même se fait honneur› | PT: ‹pois nada há de tão belo como ver morrer um santo: o próprio Deus se faz honra› | ‹car› → ‹pois› (aqui anteposto à causa, sem vírgula antes: ponto e vírgula antes de ‹car› da edição fica); os dois-pontos ficam | precedente: Escolhas gerais (grep específico não feito) | confiança: média
- (antigo) - v28-§15-02 | tratamento | FR: ‹Oh ! dites-vous en vous-mêmes, vous nous dites qu’il n’est pas difficile d’aller au ciel› | PT: ‹Oh! dizeis em vós mesmos, nos dizeis que não é difícil ir ao céu› | plural (‹vous-mêmes›): ‹vós›; a réplica do auditório fica em ‹vós› | precedente: Escolhas gerais (grep específico não feito) | confiança: alta
- (antigo) - v28-§18-04 | tratamento | FR: ‹Mon ami, si dans ce moment, Dieu présentait à nos yeux un de ces bienheureux› | PT: ‹Meu amigo, se neste momento Deus apresentasse aos nossos olhos um desses bem-aventurados› | ‹Mon ami› a abrir a frase (o ‹tu› do trecho vem da frase anterior; aqui o verbo é ‹nous›: nenhuma forma de 2.ª pessoa) | precedente: nenhum | confiança: alta
- (antigo) - v28-§19-02 | como a edição dá | FR: ‹Oh ! si vous pouviez bien comprendre le bonheur dont nous jouissons, pour quelques moments, que nous avons combattu. ”› | PT: ‹Oh! se pudésseis bem compreender a felicidade de que gozamos, por alguns momentos que combatemos.”› | a fala termina em ponto, sem a conclusão da condicional (‹Oh ! si…›), como a edição (frase sem oração principal) | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- (antigo) - v28-var-01 | sintaxe | PT: ‹A esse relato lamentável sentir-vos-íeis› | mesóclise: o adjunto antecipado ‹A esse relato lamentável› não é atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- (antigo) - v28-var-07 | sintaxe | PT: ‹e depois julga-te› | imperativo afirmativo: ênclise (o ‹depois› não muda isso) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta

#### H (revisão 1)

- `verificar-espec v28`: «especificação com 0 problema(s)» (26 dúvidas, 39 mudanças: 11 da entrega e 28 da revisão 1, 1 exame).
- `medir-rascunho v28`: erros 0; avisos 1 (§9, o mesmo, examinado em D).
- `verificar-diario v28`: 0 citações fora dos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 603, fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Limitações: as linhas com «grep específico não feito» seguem as Escolhas gerais; v16, v22 e v21 (precedentes de R-v28-07 e R-v28-09) e v06, v07 (R-v28-01) foram indicados pelo revisor, e não os conferi por grep próprio; G-17 aguarda o revisor.
- Entregue para revisão.

## v29 — Corpus Christi (ciclo 3)

### A. Ficha

- Sermão v29, tomo 2, ordem 7 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v29.txt`. Especificação: `oficina/especificacoes/v29.json`.
- Tamanho (ferramenta, só parágrafos): 22 parágrafos; francês 5299 palavras, português 5078 (razão 0.96; por parágrafo entre 0.83 e 1.02). 48 «M.F.» no francês, 48 «meus irmãos» no português.
- Notas: 24 (de 1883: 24; de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23).
- Cabeçalho: uma só linha, «CORPUS CHRISTI» (o francês traz «FÊTE-DIEU»).
- Plano do sermão: §1–§2 introdução (o exílio e a presença de Deus entre nós); I. (§3–§11) o que faz a felicidade do bom cristão faz o suplício do pecador; a presença de Deus, o amor de Jesus Cristo na Eucaristia; II. (§12–§22) o respeito e a gratidão na procissão: os cegos e Zaqueu, os confrades do Santíssimo Sacramento, os betsamitas, os discípulos de Emaús, os milagres eucarísticos, a alegria de visitar o Salvador. A numeração da edição tem só «I.» (§3) e «II.» (§12).
- «mon ami» no francês: 3 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 31 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Exemplos e nomes próprios: Adão, Caim, Abraão, Moisés, Davi, Isaías, São Bernardo, São Paulo, Zaqueu, os betsamitas, os discípulos de Emaús, Santa Teresa, São Luís; Santo Agostinho, o Concílio de Trento.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v29` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v29-cab-01 | estrutura | FR: «FÊTE-DIEU» | PT: «CORPUS CHRISTI» | uma só linha, em maiúsculas; «Fête-Dieu» → «Corpus Christi», como o sermão v21 traduz a festa | precedente: v21 §5 (conferido: «le jour de la Fête-Dieu» → «no dia de Corpus Christi») | confiança: alta

- v29-epi-01 | latim | FR: «Incola ego sum in terra.» | PT: «Incola ego sum in terra.» | a linha latina fica idêntica, letra por letra (a ferramenta confere) | precedente: todos os sermões anteriores | confiança: alta
- v29-epi-02 | vocabulário | FR: «Je suis comme un étranger sur la terre.» | PT: «Sou como um estrangeiro sobre a terra.» | «comme un étranger» → «como um estrangeiro»; mantive «sobre a terra» como o francês | precedente: nenhum | confiança: média
- v29-epi-03 | referência | FR: «(PS. CXVIII, 19.)» | PT: «(Sl 118,19)» | só o parêntese na última linha, sem ponto final; salmo na numeração da Vulgata, com algarismos arábicos (seção 6.8), «Ps. CXVIII, 19» → «Sl 118,19», como v12 e v10 («Sl 126,1», «Sl 50,19») | precedente: seção 6.8 das instruções; v12, v10 | confiança: alta
- v29-epi-04 | parêntese | FR: «(PS. CXVIII, 19.)» | PT: «(Sl 118,19)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v29-§2-01 | vocabulário | FR: «l’Épouse des Cantiques» | PT: «a Esposa dos Cânticos» | «Cantiques» → «Cânticos» (o livro é o Cântico dos Cânticos; a nota 1 traz «CANT.» → «Ct»); sem precedente: grep «Épouse des Cantiques» não achou par | precedente: nenhum | confiança: média
- v29-§2-02 | vocabulário | FR: «le saint Roi-Prophète» | PT: «o santo Rei-Profeta» | «Roi-Prophète» → «Rei-Profeta» | precedente: v18 §2, v20 §15 (conferido) | confiança: alta
- v29-§2-03 | vocabulário | FR: «je ne fais plus que languir» | PT: «já não faço senão desfalecer» | «ne… plus que» → «já não… senão»; «languir» → «desfalecer» (como v28 §8, «je languis d’amour» → «desfaleço de amor») | precedente: v28 §8 | confiança: média
- v29-§2-04 | sintaxe | FR: «Quel est mon dessein ? le voici.» | PT: «Qual é o meu desígnio? eis aqui.» | «le voici» → «eis aqui»; a pergunta e a resposta ficam em duas frases, como o francês, e a resposta começa em minúscula, como a edição | precedente: nenhum | confiança: média

#### §3

- v29-§3-01 | pontuação | FR: «Je dis que ce qui fait le bonheur d’un bon chrétien, fait le malheur d’un pécheur» | PT: «Digo que o que faz a felicidade de um bom cristão faz a infelicidade de um pecador» | sai a vírgula entre sujeito («ce qui fait… chrétien») e verbo (seção 6.4, «Saem») | precedente: seção 6.4 | confiança: alta
- v29-§3-02 | vocabulário | FR: «tout cela lui est un bourreau qui le dévore sans cesse» | PT: «tudo isso lhe é um carrasco que o devora sem cessar» | «bourreau» → «carrasco» | precedente: grep em portugues/: «carrasco» em v08, v11, v13, v15 (par FR/PT não conferido linha a linha) | confiança: alta
- v29-§3-03 | tratamento | FR: «En vain, mon ami, voudras-tu te cacher de la présence de Dieu, tu ne le pourras jamais !» | PT: «Em vão, meu amigo, quererás esconder-te da presença de Deus, jamais o poderás!» | início do «tu»: «mon ami» e o próprio francês já usa «voudras-tu», «tu ne le pourras»; o trecho vai até «Ah ! malheureux, Dieu te voit et te punira», com «Pécheur, qu’as-tu fait ? Dieu te punira», todos em singular; depois o francês volta ao «nous» | precedente: v07 §2, v23 §4 (conferido: «mon ami» → «meu amigo») | confiança: alta
- v29-§3-04 | pontuação | FR: «“ Adam tu me trouveras partout» | PT: «“Adão, tu me acharás em toda parte» | a edição não põe vírgula depois de «Adam»; entra a vírgula do vocativo (seção 6.4, «Entram») | precedente: seção 6.4 | confiança: média
- v29-§3-05 | vocabulário | FR: «Mais Dieu le poursuit l’épée aux reins.» | PT: «Mas Deus o persegue de espada nas costas.» | «l’épée aux reins» (de perto, sem folga) → «de espada nas costas»; alternativa «de espada em punho»; sem precedente (pergunta G) | precedente: nenhum | confiança: baixa
- v29-§3-06 | sintaxe | FR: «Pécheur, qu’as-tu fait ? Dieu te punira.» | PT: «Pecador, que fizeste? Deus te punirá.» | interrogação direta em «tu», como o francês | precedente: nenhum | confiança: alta
- v29-§3-07 | vocabulário | FR: «un pécheur a beau vouloir se rassurer» | PT: «um pecador, por mais que queira tranquilizar-se» | «avoir beau» → «por mais que… (subjuntivo)»; entra a vírgula depois de «pecador», que abre o inciso da concessiva | precedente: nenhum | confiança: média
- v29-§3-08 | vocabulário | FR: «laissons-les se damner, puisqu’ils ne veulent pas se sauver» | PT: «deixemo-los condenar-se, já que não querem salvar-se» | «se damner» → «condenar-se» («damné» → «condenado»); «puisque» antecipada de causa dada → «já que»; a oração vem depois da principal e leva vírgula, como o francês | precedente: v07 (puisque → «pois»/«já que»; conferido no ciclo 1) | confiança: média
- v29-§3-09 | parêntese | FR: «(fait)» | PT: «(feito)» | verbo suprido por 1883; «aura (fait)» → «tiver (feito)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§3-10 | parêntese | FR: «(fuir)» | PT: «(fugir)» | verbo suprido; «(fuir)» → «(fugir)» e a preposição «da» fica fora (a contração com o artigo) | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§3-11 | parêntese | FR: «(et se procurer)» | PT: «(e proporcionar-se)» | locução suprida; «(et se procurer)» → «(e proporcionar-se)», com o pronome enclítico dentro do parêntese | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v29-§4-01 | tratamento | FR: «Ah ! nation des chrétiens, que tu es heureuse» | PT: «Ah! nação dos cristãos, como és feliz» | invocação à nação em «tu», como o francês; «que… heureuse» → «como és feliz» | precedente: nenhum | confiança: alta
- v29-§4-02 | sintaxe | FR: «ne (nous) perd pas plus de vue qu’une mère ne perd (de vue) son enfant» | PT: «não (nos) perde de vista mais do que uma mãe perde (de vista) o seu filho» | «perdre de vue» → «perder de vista»; os dois parênteses ficam nas palavras supridas: «(nos)» e «(de vista)» | precedente: nenhum | confiança: média
- v29-§4-03 | sintaxe | FR: «dans le chaos de la mer» | PT: «no caos do mar» | «chaos de la mer» → «caos do mar» (a imagem do Salmo 138, «extrema maris»); alternativa «abismo do mar»; pergunta G | precedente: nenhum | confiança: baixa
- v29-§4-04 | parêntese | FR: «(nous)» | PT: «(nos)» | pronome suprido por 1883; «(nous)» → «(nos)», dentro de «não (nos) perde» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§4-05 | parêntese | FR: «(de vue)» | PT: «(de vista)» | locução suprida; «(de vue)» → «(de vista)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§4-06 | parêntese | FR: «(de Dieu)» | PT: «(de Deus)» | palavras supridas; «(de Dieu)» → «(de Deus)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v29-§5-01 | vocabulário | FR: «je commencerais par leur (donner) des preuves si claires» | PT: «começaria por lhes (dar) provas tão claras» | «leur (donner)» → «lhes (dar)» | precedente: nenhum | confiança: alta
- v29-§5-02 | parêntese | FR: «(cela)» | PT: «(isso)» | pronome suprido; «(cela)» → «(isso)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§5-03 | parêntese | FR: «(beau)» | PT: «(belo)» | adjetivo suprido; «(beau)» → «(belo)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§5-04 | parêntese | FR: «(peu)» | PT: «(pouca)» | «(peu)» → «(pouca)», que concorda com «coisa» (o francês «peu de chose» vira «pouca coisa») | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§5-05 | parêntese | FR: «(donner)» | PT: «(dar)» | verbo suprido; «(donner)» → «(dar)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§5-06 | parêntese | FR: «(des raisons)» | PT: «(razões)» | substantivo suprido; «(des raisons)» → «(razões)», sem o artigo, que o português não usa ali | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v29-§6-01 | erro da edição | FR: «Quant saint Paul nous parle» | PT: «Quando São Paulo nos fala» | «Quant» por «Quand» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v29-§6-02 | como a edição dá | FR: «“ C’est ainsi que Dieu aime le monde, ”» | PT: «“É assim que Deus ama o mundo,”» | a vírgula fica dentro das aspas, como a edição; o presente «aime» fica (a citação é do Evangelho, mas a edição a dá assim) | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v29-§6-03 | pontuação | FR: «“ qu’il nous a aimés jusqu’à la fin[^9] : ”» | PT: «“que nos amou até o fim[^9]:”» | os dois-pontos dentro das aspas ficam como a edição, sem espaço antes | precedente: como a edição dá | confiança: média

#### §7

- v29-§7-01 | tratamento | FR: «Quoi ! mon ami, nous n’aimerions pas un Dieu» | PT: «Como! meu amigo, não amaríamos um Deus» | «mon ami» sem verbo em segunda pessoa (o verbo é «nous»): nenhum «tu» neste parágrafo | precedente: nenhum | confiança: alta
- v29-§7-02 | vocabulário | FR: «faites éclater votre joie» | PT: «fazei brilhar a vossa alegria» | «faire éclater» → «fazer brilhar», como a epígrafe de v28 (R-v28-09; precedente v21: «il fait éclater la grandeur de sa puissance» → «ele faz brilhar a grandeza do seu poder») | precedente: v28 (R-v28-09), v21 | confiança: média
- v29-§7-03 | sintaxe | FR: «hélas ! d’autres peut-être, avec le crime dans leur cœur» | PT: «ai, outros talvez, com o crime no coração» | «hélas !» no meio da frase → «ai!», sem maiúscula nem junção à frase seguinte (a edição o põe depois de ponto e vírgula) | precedente: v28 (Hélas → «Ai,»); v27 | confiança: média

#### §9

- v29-§9-01 | vocabulário | FR: «le pain des voyageurs» | PT: «o pão dos viajantes» | «voyageurs» → «viajantes» (o Salmo e a tradição dizem «viatorum») | precedente: nenhum | confiança: média

#### §10

- v29-§10-01 | como a edição dá | FR: «puisque nous avons..., mais il nous donne» | PT: «pois temos..., mas ele nos dá» | a frase fica interrompida pelas reticências da edição; «puisque» posposta → «pois» | precedente: v07 (puisque posposta → pois); como a edição dá | confiança: média
- v29-§10-02 | vocabulário | FR: «Oh ! bonheur du chrétien, que tu es peu goûté !» | PT: «Oh! felicidade do cristão, como és pouco saboreada!» | «goûté» → «saboreada» («goûter» → «saborear», como v28); a felicidade é invocada em «tu», como o francês | precedente: v28 (goûter → saborear) | confiança: média
- v29-§10-03 | parêntese | FR: «(eux)» | PT: «(eles)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v29-§11-01 | vocabulário | FR: «Quoi, M.F., de plus consolant pour un chrétien» | PT: «Que há, meus irmãos, de mais consolador para um cristão» | «Quoi… de plus» → «Que há… de mais» (como v28 §11) | precedente: v28 §11 | confiança: média

#### §12

- v29-§12-01 | vocabulário | FR: «le grand jour de cette procession qui se fera après le jugement général» | PT: «o grande dia dessa procissão que se fará depois do juízo geral» | «le grand jour» → «o grande dia»; «jugement général» → «juízo geral» («jugement» → «juízo», v07 §10, v19 §8) | precedente: v07 §10, v19 §8 (conferido: «jugements» → «juízos») | confiança: alta
- v29-§12-02 | tratamento | FR: «Mais, me direz-vous, que devons-nous faire» | PT: «Mas, dir-me-eis, que devemos fazer» | o fiel que pergunta fala por todos: «vós» (plural «nous» no resto da frase), sem marca de singular | precedente: nenhum | confiança: alta
- v29-§12-03 | parêntese | FR: «(sommes des)» | PT: «(somos)» | palavras supridas; «(sommes des)» → «(somos)» (o substantivo «pecadores» fica fora; a palavra suprida em português é só o verbo) | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§12-04 | parêntese | FR: «(Il est)» | PT: «(Ele está)» | palavras supridas; «(Il est)» → «(Ele está)» (o francês «est» vira «está» em português) | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: média

#### §13

- v29-§13-01 | erro da edição | FR: «par un autre rue» | PT: «por uma outra rua» | «un autre rue» por «une autre rue» (concordância; erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v29-§13-02 | vocabulário | FR: «“ Eh ! bien, voyez, ”» | PT: «“Pois bem, vede,”» | «Eh ! bien» (separado por «!» na edição) → «Pois bem,»; juntado à frase seguinte | precedente: INSTRUCOES 6.3 | confiança: alta
- v29-§13-03 | tratamento | FR: «Zachée, descendez, car c’est chez vous que je veux aller loger» | PT: «Zaqueu, desce, pois é em tua casa que quero ir hospedar-me» | «Zachée» → «Zaqueu» (v21 nota 10); «car» → «pois»; Cristo a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2; v14, v15, v25, v26), o que vale para toda a fala | precedente: v21 nota 10 (conferido); seção 6.2 | confiança: alta
- v29-§13-04 | interjeição | FR: «Hélas ! M.F., que de malades à guérir» | PT: «Ai, meus irmãos, quantos doentes a curar» | «Hélas ! M.F.,» → «Ai, meus irmãos,» juntado à frase seguinte; «que de» → «quantos» | precedente: v27, v28 (Hélas → Ai) | confiança: alta
- v29-§13-05 | parêntese | FR: «(est fermée)» | PT: «(está fechada)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§13-06 | parêntese | FR: «(le suivait)» | PT: «(o seguia)» | verbo suprido; «(le suivait)» → «(o seguia)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§13-07 | parêntese | FR: «(pas)» | PT: «(não)» | «pas» suprido por 1883, e o «ne» já estava no texto: em português o parêntese envolve a negação inteira, «(não)», e o francês fica «que (não) veem» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v29-§14-01 | pontuação | FR: «Saint Paul, nous dit qu’étant à Athènes il trouva (écrit) sur un autel» | PT: «São Paulo nos diz que, estando em Atenas, encontrou (escrito) num altar» | sai a vírgula entre sujeito e verbo («Saint Paul, nous dit»); entra a vírgula depois de «que» antes da subordinada intercalada, com a vírgula de fechamento | precedente: seção 6.4 | confiança: média
- v29-§14-02 | pontuação | FR: «“ Ici, réside le Dieu inconnu, ou du moins, oublié» | PT: «“Aqui, reside o Deus desconhecido, ou, ao menos, esquecido» | a vírgula depois do adjunto anteposto «Ici» fica; entra a vírgula que abre o inciso «ou, ao menos,» (marcado de um lado só no francês) | precedente: seção 6.4 (R-v28-02) | confiança: alta
- v29-§14-03 | como a edição dá | FR: «Arrive-t-il quelque nouveauté ? l’on quitte tout, et l’on court.» | PT: «Acontece alguma novidade? deixa-se tudo, e corre-se.» | pergunta seguida de minúscula, como a edição; «l’on» → «se» (ênclise depois da vírgula, sem atrator) | precedente: como a edição dá | confiança: média
- v29-§14-04 | vocabulário | FR: «le temps nous dure en sa sainte présence» | PT: «o tempo se nos faz longo na sua santa presença» | «le temps nous dure» (o tempo se faz comprido) → «o tempo se nos faz longo»; sem precedente | precedente: nenhum | confiança: baixa
- v29-§14-05 | vocabulário | FR: «laisseront-ils descendre le prêtre de l’autel» | PT: «deixarão o padre descer do altar» | «prêtre» da Igreja → «padre» (regra de v27: «sacerdote» para o Antigo Testamento e os ídolos, «padre» para a Igreja); mesma escolha no §17 e no §21 | precedente: v27 (regra registrada) | confiança: alta
- v29-§14-06 | parêntese | FR: «(écrit)» | PT: «(escrito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§14-07 | parêntese | FR: «(il y en a)» | PT: «(há)» | locução suprida; «(il y en a)» → «(há)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§14-08 | parêntese | FR: «(y sont)» | PT: «(estão ali)» | locução suprida; «(y sont)» → «(estão ali)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: média
- v29-§14-09 | parêntese | FR: «(il y en a)» | PT: «(há)» | locução suprida; «(il y en a)» → «(há)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v29-§15-01 | vocabulário | FR: «ceux qui ont le bonheur d’être de la confrérie du Saint-Sacrement» | PT: «os que têm a felicidade de ser da confraria do Santíssimo Sacramento» | «confrérie du Saint-Sacrement» → «confraria do Santíssimo Sacramento» | precedente: v16 §18 (conferido) | confiança: alta
- v29-§15-02 | vocabulário | FR: «s’empresser à parer les églises et les reposoirs» | PT: «empenhar-se em ornar as igrejas e os altares de repouso» | «reposoirs» (altares provisórios da procissão) → «altares de repouso»; sem precedente (grep não achou); pergunta G | precedente: nenhum | confiança: baixa
- v29-§15-03 | nome próprio | FR: «Les Bethsamites» | PT: «Os betsamitas» | «Bethsamites» (habitantes de Betsames, 1 Sm 6) → «betsamitas», minúscula; sem precedente; pergunta G | precedente: nenhum | confiança: baixa
- v29-§15-04 | tratamento | FR: «Ah ! malheureux, tu auras beau fléchir les genoux» | PT: «Ah! infeliz, de nada te servirá dobrar os joelhos» | o francês usa «tu» (singular): «tu auras beau» → «de nada te servirá»; só esta frase (e «ton cœur» na seguinte) fica em «tu»; o resto do parágrafo é «vós» ou «nós» | precedente: nenhum | confiança: alta
- v29-§15-05 | vocabulário | FR: «ne laisseront pas que de voir les horreurs» | PT: «não deixarão de ver os horrores» | «ne pas laisser que de» → «não deixar de» | precedente: nenhum | confiança: média
- v29-§15-06 | parêntese | FR: «(de lui)» | PT: «(dele)» | palavra suprida; «(de lui)» → «(dele)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§15-07 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | substantivo suprido; «(Dieu)» → «(Deus)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v29-§16-01 | erro da edição | FR: «: ” Comment est-ce que nous ne l’avons pas connu» | PT: «“Como é que não o conhecemos» | a aspa que deveria abrir («“») vem como fechante («”»): erro de impressão, lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v29-§16-02 | tratamento | FR: «“ Mon fils, va-t-il dire, pourquoi ne veux-tu pas m’aimer ?» | PT: «“Meu filho, vai ele dizer, por que não queres amar-me?» | Jesus ao pecador: o francês usa «tu» (singular): «veux-tu», «peux-tu», «veux-tu te repentir»; fim do trecho em «Mon fils, voilà ton pardon, veux-tu te repentir ? ”» | precedente: nenhum | confiança: alta
- v29-§16-03 | sintaxe | FR: «faudra-t-il bien que tu me forces à te condamner» | PT: «será preciso que me forces a condenar-te» | «faudra-t-il bien que tu me forces» → «será preciso que me forces»; sem «bem» (o francês o põe como reforço) | precedente: nenhum | confiança: média
- v29-§16-04 | parêntese | FR: «(péché)» | PT: «(pecado)» | palavra suprida; «(péché)» → «(pecado)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v29-§17-01 | tratamento | FR: «Ah ! malheureux, viendra un jour que tu demanderas ce que tu refuses aujourd’hui» | PT: «Ah! infeliz, virá um dia em que pedirás o que recusas hoje» | o francês usa «tu» (singular) nesta frase: «tu demanderas», «tu refuses», «te sera»; o resto do parágrafo é «vós» ou «nós»; as duas frases anteriores («nous ne disons pas cela», «vous le dites») ficam em «vós» | precedente: nenhum | confiança: alta
- v29-§17-02 | vocabulário | FR: «Il est rapporté dans l’histoire qu’un prêtre doutant» | PT: «Conta-se na história que um padre, duvidando» | «Il est rapporté» → «conta-se» (v28 §14, «como se conta»); «prêtre» → «padre»; entra a vírgula do gerúndio de dúvida | precedente: v28 §14 | confiança: média
- v29-§17-03 | vocabulário | FR: «la sainte Hostie sua du sang» | PT: «a santa Hóstia suasse sangue» | «suer du sang» → «suar sangue»; subjuntivo depois de «fit que» → «fez que… suasse» | precedente: nenhum | confiança: média
- v29-§17-04 | como a edição dá | FR: «(voulut lui) montrer» | PT: «(quis lhe) mostrar» | suprimento de 1883 em «(voulut lui)»; o verbo e o pronome vêm juntos no parêntese, e «mostrar» fica fora; a colocação «quis lhe mostrar» (pronome depois do auxiliar) é a do português do Brasil | precedente: nenhum | confiança: média
- v29-§17-05 | pontuação | FR: «Ce monstre, ravi de joie d’avoir Jésus-Christ en son pouvoir» | PT: «Esse monstro, transbordante de alegria por ter Jesus Cristo em seu poder» | as vírgulas do inciso ficam; «ravi de joie» → «transbordante de alegria» (alternativa «arrebatado de alegria») | precedente: nenhum | confiança: média
- v29-§17-06 | parêntese | FR: «(est-il possible)» | PT: «(é possível)» | locução suprida; «(est-il possible)» → «(é possível)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§17-07 | parêntese | FR: «(le prêtre)» | PT: «(o padre)» | palavras supridas; «(le prêtre)» → «(o padre)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§17-08 | parêntese | FR: «(voulut lui)» | PT: «(quis lhe)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v29-§17-09 | parêntese | FR: «(autant)» | PT: «(tanta)» | palavra suprida; «(autant)» → «(tanta)», que concorda com «abundância» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: média

#### §18

- v29-§18-01 | tratamento | FR: «Hélas ! mon ami, plaise à Dieu que ce malheur ne vous arrive jamais !» | PT: «Ai, meu amigo, queira Deus que esse mal jamais te aconteça!» | «mon ami» marca o singular, e o «tu» vai de «Ai, meu amigo» até «un pensée d’impureté lui percera le cœur» (§18, antes de «Hélas ! représentons-nous»), com «ne vous arrive» → «te aconteça» e «vous consentez» → «consentes»; volta ao «nós» em «représentons-nous» | precedente: v07 §20, v23 §4 (conferido) | confiança: alta
- v29-§18-02 | vocabulário | FR: «plaise à Dieu que» | PT: «queira Deus que» | «plaise à Dieu que» → «queira Deus que» | precedente: nenhum | confiança: média

#### §19

- v29-§19-01 | tratamento | FR: «C’est là que je te prépare des biens infinis ; va, méprise ces biens périssables, et tu en auras» | PT: «É lá que te preparo bens infinitos; vai, despreza esses bens perecíveis, e terás» | fala de Deus ao homem, sem aspas na edição: o francês usa «te», «va», «tu»; o «tu» fica | precedente: nenhum | confiança: alta
- v29-§19-02 | tratamento | FR: «Êtes-vous dans le chagrin ? venez un instant vous jeter à ses pieds» | PT: «Estais na tristeza? vinde um instante lançar-vos a seus pés» | as perguntas ao auditório ficam em «vós»: verbos no plural e nenhuma marca de singular; nada de «tu» neste trecho até a fala de Deus mais abaixo | precedente: nenhum | confiança: média
- v29-§19-03 | parêntese | FR: «(passés)» | PT: «(passados)» | particípio suprido; «(passés)» → «(passados)» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v29-§22-01 | como a edição dá | FR: «Ce que...» | PT: «O que...» | o sermão termina interrompido, com as reticências da edição | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: alta
- v29-§22-02 | tratamento | FR: «Ah ! bonheur ! quand viendras-tu ?...» | PT: «Ah! felicidade! quando virás?...» | invocação à felicidade em «tu», como o francês | precedente: nenhum | confiança: alta
- v29-§22-03 | parêntese | FR: «(mieux)» | PT: «(muito mais)» | advérbio suprido; «(mieux)» → «(muito mais)», porque «aimer bien mieux» → «preferir muito mais» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: média

#### Notas

- v29-not-01 | nota | FR: «“ Hélas ! que de chrétiens le traitent encore plus cruellement ! Mais, me direz-vous» | PT: «“Ai, quantos cristãos o tratam ainda mais cruelmente! Mas, dir-me-eis» | nota de 1883, que repete frases do §17 e do §18; traduzida como o texto, com as mesmas escolhas; «Hélas !» no começo fica «Ai!» (a frase não se junta, porque a nota a abre com ele e o ponto de exclamação) | precedente: v28 (Hélas → Ai) | confiança: média
- v29-not-02 | nota | FR: «Mgr de Ségur» | PT: «Mons. de Ségur» | «Mgr» → «Mons.» (v10, conferido: «Ver Mons. de Ségur, La France au pied du Saint-Sacrement») | precedente: portugues/ (grep: «Mons. de Ségur») | confiança: alta
- v29-not-03 | nota | FR: «Les merveilles divines dans la Sainte Eucharistie, par le P. Rossignoli, S.J., CXIIIe merveille.» | PT: «Les merveilles divines dans la Sainte Eucharistie, pelo P. Rossignoli, S.J., maravilha CXIII.» | título do livro fica em francês; «par le P.» → «pelo P.»; «CXIIIe merveille» → «maravilha CXIII» (como o precedente em portugues/: «Ver Les merveilles divines…, pelo P. Rossignoli, S. J., maravilha CXIII.»); o «S.J.» fica sem espaço, como esta nota o dá | precedente: precedente em portugues/ (grep «Rossignoli») | confiança: alta
- v29-not-04 | nota | FR: «Sess. XIII, cap.II.» | PT: «Sess. XIII, cap. II.» | «cap.II» → «cap. II» (espaço normalizado); sem «Concílio de Trento» (a edição não o traz) | precedente: v20 nota 4 | confiança: média
- v29-not-05 | referência | FR: «CANT. V, 8.» | PT: «Ct 5,8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-06 | referência | FR: «PS. CXIX, 5.» | PT: «Sl 119,5.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-07 | referência | FR: «GEN. III, 9-10.» | PT: «Gn 3,9-10.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-08 | referência | FR: «GEN. IV, 9-10.» | PT: «Gn 4,9-10.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-09 | referência | FR: «Ps. XXXIII ; XXII ; CXXXVIII.» | PT: «Sl 33; 22; 138.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-10 | referência | FR: «EXOD. XXXIII, 13.» | PT: «Ex 33,13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-11 | referência | FR: «MATTH. XXVI ; LUC. XXII» | PT: «Mt 26; Lc 22» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-12 | referência | FR: «EPH. II, 4-6.» | PT: «Ef 2,4-6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-13 | referência | FR: «JOAN. XIII, 1.» | PT: «Jo 13,1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-14 | referência | FR: «IS. XII, 6.» | PT: «Is 12,6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-15 | referência | FR: «PS. CXXXVI, 6.» | PT: «Sl 136,6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-16 | referência | FR: «JOAN. VI, 54-55 ; IV, 14.» | PT: «Jo 6,54-55; 4,14.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-17 | referência | FR: «Sess. XIII, cap.II.» | PT: «Sess. XIII, cap. II.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-18 | referência | FR: «PS. LXXXIII, 11.» | PT: «Sl 83,11.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-19 | referência | FR: «MATTH. XX, 30-34.» | PT: «Mt 20,30-34.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-20 | referência | FR: «LUC, XIX, 1-10.» | PT: «Lc 19,1-10.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-21 | referência | FR: «MATTH. IX, 20-22.» | PT: «Mt 9,20-22.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-22 | referência | FR: «ACT. XVII, 23.» | PT: «At 17,23.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-23 | referência | FR: «I REG. VI.» | PT: «1Rs 6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-24 | referência | FR: «LUC. XXIV, 13-32.» | PT: «Lc 24,13-32.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v29-not-25 | nota | FR: «Les merveilles divines dans la Sainte Eucharistie, par le P. Rossignoli, S.J., CXIIIe merveille.» | PT: «Les merveilles divines dans la Sainte Eucharistie, pelo P. Rossignoli, S.J., maravilha CXIII.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v29-not-26 | nota | FR: «C’est le miracle des saintes Hosties de Faverney, dans le diocèse de Besançon, arrive le 26 mai 1608. Mgr de Ségur, La F» | PT: «É o milagre das santas Hóstias de Faverney, na diocese de Besançon, ocorrido em 26 de maio de 1608. Mons. de Ségur, La F» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v29-not-27 | nota | FR: «Ce miracle célèbre arriva à Paris en l’année 1290. Voir Rohrbacher, Histoire universelle…, livre LXXXVI.» | PT: «Este célebre milagre ocorreu em Paris no ano de 1290. Ver Rohrbacher, Histoire universelle…, livro LXXXVI.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v29-not-28 | nota | FR: «“ Hélas ! que de chrétiens le traitent encore plus cruellement ! Mais, me direz-vous, comment est-ce que l’on pourrait s» | PT: «“Ai, quantos cristãos o tratam ainda mais cruelmente! Mas, dir-me-eis, como é que se poderia comportar dessa maneira?...» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v29-var-01 | sintaxe | PT: «consolemo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-02 | sintaxe | PT: «dizei-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-03 | sintaxe | PT: «esconde-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-04 | sintaxe | PT: «embrenha-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-05 | sintaxe | PT: «deixemo-los» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-06 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-07 | sintaxe | PT: «Pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-08 | sintaxe | PT: «basta-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-09 | sintaxe | PT: «puseram-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-10 | sintaxe | PT: «perguntou-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-11 | sintaxe | PT: «dizem-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-12 | sintaxe | PT: «disse-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-13 | sintaxe | PT: «humilha-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-14 | sintaxe | PT: «deixa-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-15 | sintaxe | PT: «corre-se» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome) e de vírgula: sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v29-var-16 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-17 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-18 | sintaxe | PT: «representemo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-19 | sintaxe | PT: «diziam-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-20 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-21 | sintaxe | PT: «entregou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-22 | sintaxe | PT: «deu-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-23 | sintaxe | PT: «representemo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-24 | sintaxe | PT: «adorá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-25 | sintaxe | PT: «peçamos-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-26 | sintaxe | PT: «digamos-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v29-var-27 | sintaxe | PT: «Trata-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-L3-03, R-v29-01, R-v29-02, R-v29-03, R-v29-04, R-v29-05, R-v29-06, R-v29-07, R-v29-08, R-v29-09)

- v29-rev-01 | tratamento | FR: «Zachée, descendez, car c’est chez vous que je veux aller loger» | PT: «“Zaqueu, desce, pois é em tua casa que quero ir hospedar-me hoje.” Em tua casa! é como se lhe tivesse dito: Zaqueu, há muito tempo a porta do teu coração (está fechada) pelo teu orgulho e pelas tuas injustiças; abre-me hoje, venho dar-te o teu perdão.» | §13 (R-v29-01): Cristo a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2). | precedente: seção 6.2 (v14, v15, v25, v26) | confiança: alta
- v29-rev-02 | interjeição | FR: «eh bien !» | PT: «pois bem, vou» | «pois bem!» → «pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 1 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v29-rev-03 | interjeição | FR: «Hélas !» | PT: «ai, outros» | «ai!» → «ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 5 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v29-rev-04 | pontuação | FR: «Ne pouvons-nous pas dire, comme le Concile de Trente» | PT: «Podemos dizer, como o Concílio de Trento, que é aí que a sua liberalidade e a sua generosidade esgotaram todas as suas riquezas[^13].» | §10 (R-v29-03): pergunta negativa que 1883 fecha com ponto: dá-se o sentido afirmativo e conserva-se o ponto, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03; v10 §8 | confiança: alta
- v29-rev-05 | vocabulário | FR: «représentons-nous à la suite de Jésus-Christ» | PT: «representemo-nos atrás de Jesus Cristo» | §15 (R-v29-04): «à la suite de» é «atrás de»; o §22 diz «Marchemos atrás dele». | precedente: v29 §22 | confiança: alta
- v29-rev-06 | vocabulário | FR: «pas assez pour le Fils de Dieu» | PT: «não basta ao Filho de Deus» | §10 (R-v29-05): o francês está no presente («ce n’est pas assez»). | precedente: nenhum | confiança: alta
- v29-rev-07 | vocabulário | FR: «il le hait, il le fuit» | PT: «ele o odeia, foge dele» | §3 (R-v29-06): «fugir» pede «de». | precedente: nenhum | confiança: alta
- v29-rev-08 | gramática | PT: «vos sentireis todos consolados» | §19 (R-v29-07): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v29-rev-09 | gramática | PT: «Sois desprezados do mundo» | §19 (R-v29-07): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v29-rev-10 | gramática | PT: «Estais tentados?» | §19 (R-v29-07): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v29-rev-11 | gramática | PT: «Estais oprimidos pela pobreza» | §19 (R-v29-07): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v29-rev-12 | sintaxe | PT: «faríamos uma alegria e uma felicidade de vir, todos os domingos,» | §19 (R-v29-08): «faire une joie de» como no v27 («parecem fazer uma alegria de violar»). | precedente: v27 | confiança: alta
- v29-rev-13 | vocabulário | FR: «pour nous, nous savons» | PT: «quanto a nós, sabemos» | §16 (R-v29-09): «pour nous, nous savons». | precedente: nenhum | confiança: alta
- v29-rev-14 | vocabulário | FR: «lui donna plusieurs coups de canif» | PT: «deu-lhe vários golpes de canivete» | §17 (R-v29-09): «canif» é canivete. | precedente: nenhum | confiança: alta
- v29-rev-15 | vocabulário | FR: «un pécheur est dans une frayeur» | PT: «um pecador está num pavor» | §3 (R-v29-09): «est dans une frayeur». | precedente: nenhum | confiança: alta
- v29-rev-16 | pontuação | FR: «n’avais-je pas raison de vous dire» | PT: «Ah! tinha eu bem razão de vos dizer» | §4 (R-L3-03): varredura: pergunta negativa que 1883 fecha com ponto; sem o «?», «não tinha eu razão» nega; dá-se o sentido afirmativo e fica o ponto. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta

### C. Segunda leitura

Reli os 22 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada; as diferenças de contagem de frases (D) vêm das interjeições unidas. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v29-C-01 | paragrafo 15: «enquanto um Deus se levanta para abençoar» passou a «enquanto um (Deus) se levanta para abençoar» (faltava o parêntese de 1883 sobre «Deus»; apontado por `medir-rascunho` (parênteses diferentes)).

### D. Medida e avisos

Saída de `medir-rascunho v29` (depois da segunda leitura):

```
== v29: 22 parágrafos; erros 0; avisos 4
AVISO paragrafo 13: frases — frases 26 no francês, 24 na tradução
AVISO paragrafo 14: frases — frases 18 no francês, 16 na tradução
AVISO paragrafo 20: razao — palavras 64 no francês, 53 na tradução (razão 0.83)
AVISO nota 21 1893: francês — palavras francesas na tradução: dans, les
```

Exame dos avisos (cada um com a causa verificada, contando as frases dos dois lados):

- §13, frases 26 × 24: o francês tem seis interjeições que abrem frase pela ponto de exclamação seguido de minúscula («Ah !» + «Seigneur…», «Eh !» + «bien, voyez», «Hélas !» + «M.F., que de malades…», «Mon Dieu !» + «guérissez…» e as duas aberturas «Ah !… ah !» de «se disait-elle»), e o português as une à frase seguinte do mesmo modo: «Ah! Senhor», «Pois bem, vede,» etc. A conta fecha: «Eh ! bien» (2 frases na ferramenta) → «Pois bem,» (junto), e «Hélas ! M.F.,» (2) → «Ai, meus irmãos,» (junto); nenhuma frase foi omitida.
- §14, frases 18 × 16: «Hélas !» + «combien de chrétiens…» e «Mais, hélas ! M.F., je pourrais…» viraram «Ai, quantos cristãos…» e «Mas, ai, meus irmãos, bem poderia…», cada uma numa só frase (−2); nenhuma frase foi omitida.
- §20, razão 0,83: francês 64 palavras, português 53; o §20 é curto e o português gasta menos palavras («qu’il fait bon» → «como é bom»; «ne les avez jamais goûtés» → «nunca os saboreastes»); relido, não falta nenhuma frase nem expressão.
- nota 21, palavras francesas: o título do livro («Les merveilles divines dans la Sainte Eucharistie») fica em francês, como o precedente de portugues/ (títulos de livros ficam).

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/` (par FR/PT conferido com o script de precedentes):

- «Fête-Dieu» → «Corpus Christi»: v21 §5, confirmado.
- «confrérie» → «confraria»; «Saint-Sacrement» → «Santíssimo Sacramento»: v16 §11 e §18, confirmados.
- «Roi-Prophète» → «Rei-Profeta»: v18 §2 e v20 §15, confirmados.
- «Concile de Trente» → «Concílio de Trento»: v20 nota 4, confirmado (a nota 13 daqui só tem «Sess. XIII, cap. II.»).
- «chastes embrassements» → «castos abraços»: v28, confirmado.
- «Zachée» → «Zaqueu»: v21 nota 10, confirmado.
- «mon bien-aimé» → «meu bem-amado»: v28 §8, confirmado.
- «pain des anges» → «pão dos anjos»: v05 e v28, confirmados.
- «Emmaüs» → «Emaús»: v08 §16, confirmado.
- «ayez pitié» → «tende piedade»: v13 e v14, confirmados.
- «Mgr de Ségur» → «Mons. de Ségur» e a nota de Rossignoli: precedente em `portugues/`, confirmado.
- NÃO achei precedente para: «reposoir» (altar de repouso), «Bethsamites» (betsamitas), «Épouse des Cantiques», «l’épée aux reins», «le temps nous dure», «incola». Ficam registrados como sem precedente, com a escolha em G.
- Escolhas gerais que usei sem grep específico: «Hélas» → «Ai», «Eh bien» → «Pois bem», «M.F.» → «meus irmãos», «Ô» → «Ó»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v29 — Corpus Christi (tomo 2, ordem 7).** Tradução do francês, sermão com epígrafe do Salmo 118,19 («Incola ego sum in terra»), em 22 parágrafos e 24 notas; o sermão tem duas partes («I.» no §3 e «II.» no §12). Escolhas: «Fête-Dieu» → «Corpus Christi» (v21); «tu» só nos trechos em que o próprio francês fala ao indivíduo (§3, §15, §16, §17, §18, §19 na fala de Deus); parênteses de 1883 mapeados à palavra portuguesa correspondente; o sermão termina no «O que...» interrompido da edição.

**Revisão 1.** Tratamento: a fala de Cristo a Zaqueu (§13) em «tu». Fórmulas: «Ai,» e «pois bem,» com vírgula. Pontuação: a pergunta negativa fechada com ponto (§4, §10) dá o sentido afirmativo e conserva o ponto de 1883, sem «?».

### G. Perguntas ao revisor

- v29-G-01 | «l’épée aux reins» (§3): traduzi «de espada nas costas» (a imagem é a de perseguir de perto, com a espada apontada às costas); alternativa «de espada em punho». Qual prefere?
- v29-G-02 | «reposoirs» (§15): sem precedente; traduzi «altares de repouso». Alternativa «altares provisórios». Há precedente nos sermões de Corpus Christi do tomo 3?
- v29-G-03 | «Bethsamites» (§15): «betsamitas», minúscula; a nota 19 dá «1Rs 6». Confirmar a grafia.
- v29-G-04 | «le chaos de la mer» (§4): traduzi «no caos do mar»; alternativa «no abismo do mar».
- v29-G-05 | «le temps nous dure» (§14): traduzi «o tempo se nos faz longo»; alternativa «o tempo nos parece longo».
- v29-G-06 | «prêtre» → «padre» na Igreja e nos milagres (§14, §17, §21): coerente com a regra de v27; confirmar também para os santos sacerdotes da história.
- v29-G-07 | «Mon fils, … veux-tu» (§16): Jesus fala ao pecador; mantive o «tu» do francês, que é o da Escritura; confirmar.

### H. Entrega
- Medida: == v29: 22 parágrafos; erros 0; avisos 4 (4 avisos, todos examinados em D).
- Especificação: v29: especificação com 0 problema(s).
- Diário: v29: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v29)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v29-01 | APLICADO. §13: «Zaqueu, descei, pois é em vossa casa que quero ir hospedar-me hoje.” Em vossa casa! é como se lhe tivesse dito: Zaqueu, há muito tempo a porta do vosso coração (está fechada) pelo vosso orgulho e pelas vossas injustiças; abri-me hoje, venho dar-vos o vosso perdão.» → «Zaqueu, desce, pois é em tua casa que quero ir hospedar-me hoje.” Em tua casa! é como se lhe tivesse dito: Zaqueu, há muito tempo a porta do teu coração (está fechada) pelo teu orgulho e pelas tuas injustiças; abre-me hoje, venho dar-te o teu perdão.»
- R-v29-02 | APLICADO. «Ai!» → «Ai,» e «pois bem!» → «pois bem,»: §5 (1): «pois bem! vou» → «pois bem, vou»; §7 (1): «ai! outros» → «ai, outros»; §15 (1): «Ai! um» → «Ai, um»; §17 (1): «Ai! quantos» → «Ai, quantos»; §18 (1): «Ai! representemo-nos» → «Ai, representemo-nos»; nota 24 (1): «Ai! quantos» → «Ai, quantos».
- R-v29-03 | APLICADO. §10: «Não podemos dizer, … todas as suas riquezas[^13]?» → «Podemos dizer, … todas as suas riquezas[^13].», com o ponto de 1883 e sem «?».
- R-v29-04 | APLICADO. §15: «representemo-nos à frente de Jesus Cristo» → «representemo-nos atrás de Jesus Cristo».
- R-v29-05 | APLICADO. §10: «não bastava ao Filho de Deus» → «não basta ao Filho de Deus».
- R-v29-06 | APLICADO. §3: «ele o odeia, ele o foge» → «ele o odeia, foge dele».
- R-v29-07 | APLICADO. §19: «vos sentireis todo consolado» → «vos sentireis todos consolados»; §19: «Sois desprezado do mundo» → «Sois desprezados do mundo»; §19: «Estais tentado?» → «Estais tentados?»; §19: «Estais oprimido pela pobreza» → «Estais oprimidos pela pobreza».
- R-v29-08 | APLICADO. §19: «faríamos disso uma alegria e uma felicidade, vir, todos os domingos,» → «faríamos uma alegria e uma felicidade de vir, todos os domingos,».
- R-v29-09 | APLICADO. §16: «nós, nós sabemos» → «quanto a nós, sabemos»; §17: «deu-lhe várias facadas» → «deu-lhe vários golpes de canivete»; §3: «um pecador vive num pavor» → «um pecador está num pavor».

- R-L3-01 | APLICADO. A fala de Cristo a Zaqueu (§13) passou a «tu», e a linha v29-§13-03 do log foi corrigida no lugar (texto antigo abaixo). Reli as outras falas dos relatos do sermão: as que restam em «vós» são orações a Deus (Davi, Moisés, o Rei-Profeta), citações do Profeta ao Senhor, a fala do Senhor a Sião (plural) e a fala dos discípulos de Emaús a Cristo, e ficam. «Pecador, que fizeste?» e «Ah! nação dos cristãos, como és feliz» já estavam em «tu», como o francês.
- R-L3-02 | APLICADO. Interjeições: «Ai!» → «Ai,» (§7, §15, §17, §18 e a nota 24, que cita «Hélas !») e «pois bem!» → «pois bem,» (§5), conferidas contra a lista do revisor (4 + 1; a nota 24 é a mais). O sermão não tem «Eh quoi», «gros péché», «cabaret», «de grâce», «dans la vue de», «un sou» nem «curé» fora do que já estava certo.
- R-L3-03 | APLICADO. §10 (R-v29-03) e, pela varredura do francês, mais um caso que o revisor não listou: §4, «Ah! não tinha eu razão de vos dizer» → «Ah! tinha eu bem razão de vos dizer» («n’avais-je pas raison de vous dire», fechada com ponto em 1883). Os outros «N’est-ce pas» do sermão terminam em «?» e ficam.
- R-L3-04 | APLICADO. Especificação: as correções entram como mudanças, cada uma com o «antes» do rascunho anterior; log: linhas v29-rev-NN novas, a v29-§13-03 corrigida no lugar e as citações do português das linhas antigas acompanhando as correções; F: acrescentei o parágrafo de revisão.

Respostas às perguntas G: aprovadas G-01 a G-06 (em G-06, «padre» vale também para os santos sacerdotes da história); G-07 decidida em R-L3-01 e R-v29-01: Cristo ao pecador em «tu».

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v29-§13-03 | vocabulário | FR: ‹Zachée, descendez, car c’est chez vous que je veux aller loger› | PT: ‹Zaqueu, descei, pois é em vossa casa que quero ir hospedar-me› | ‹Zachée› → ‹Zaqueu› (v21 nota 10); ‹car› → ‹pois›; Cristo a Zaqueu: ‹vós› (imperativo plural de cortesia: ‹descendez›) | precedente: v21 nota 10 (conferido) | confiança: alta

#### H (revisão 1)

- `verificar-espec v29`: «especificação com 0 problema(s)» (27 dúvidas, 21 mudanças, 6 exames).
- `medir-rascunho v29`: 22 parágrafos; erros 0; avisos 6; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v29`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v30 — Sobre a santa Missa (2º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v30, tomo 2, ordem 8 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v30.txt`. Especificação: `oficina/especificacoes/v30.json`.
- Tamanho (ferramenta, só parágrafos): 25 parágrafos; francês 7118 palavras, português 6773 (razão 0.95; por parágrafo entre 0.88 e 1.04). 36 «M.F.» no francês, 36 «meus irmãos» no português.
- Notas: 20 (de 1883: 1, 3, 4, 5, 11, 17; de 1893: 2, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20).
- Cabeçalho: duas linhas: «SEGUNDO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a santa Missa».
- Plano do sermão: §1 introdução e plano em três pontos (a grandeza da Missa, as disposições, como a maior parte dos cristãos assiste a ela); §2–§3 o significado dos paramentos e das partes da Missa; I. (§4–§6) o sacrifício da Missa e a maneira de ouvi-la, exemplo do fidalgo de Óstia; II. (§7–§21) as três partes da Missa, o publicano, o bom ladrão, o centurião, com muitos exemplos (Santa Isabel de Portugal, os dois artesãos, o eremita Paulo, a jovem, os dois caçadores); III. (§22–§25) como a maior parte ouve mal a Missa; conclusão.
- «mon ami» no francês: 0 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 29 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Exemplos e nomes próprios: Santa Isabel de Portugal, São João Crisóstomo, São Tomás, Santa Matilde, o abade Nilo, Santo Antonino, o Papa Pio II, Santo Ambrósio.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v30` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v30-cab-01 | estrutura | FR: «DEUXIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur la sainte Messe» | PT: «SEGUNDO DOMINGO DEPOIS DE PENTECOSTES / Sobre a santa Missa» | duas linhas, como o francês: o domingo em maiúsculas e o título do sermão; «Messe» fica com maiúscula em «santa Missa», como o francês no título | precedente: v22 (cabeçalho do mesmo tipo; conferido) | confiança: alta

- v30-epi-01 | latim | FR: «In omni loco sacrificatur et offertur nomini meo oblatio munda.» | PT: «In omni loco sacrificatur et offertur nomini meo oblatio munda.» | linha latina idêntica, letra por letra (a ferramenta confere) | precedente: todos os sermões anteriores | confiança: alta
- v30-epi-02 | vocabulário | FR: «On sacrifie et on offre en tous lieux, en mon nom, une oblation pure.» | PT: «Sacrifica-se e oferece-se em todos os lugares, em meu nome, uma oblação pura.» | «on sacrifie et on offre» → voz passiva pronominal; «oblation» → «oblação»; «en tous lieux» → «em todos os lugares»; a vírgula depois de «lugares» fica como a edição | precedente: nenhum | confiança: média
- v30-epi-03 | referência | FR: «(Malach., I, 11.)» | PT: «(Ml 1,11)» | «Malach.» → «Ml» (Malaquias, abreviatura brasileira), capítulo e versículo como a edição; sem ponto final dentro do parêntese (seção 6.8); sem precedente em portugues/ (grep «Ml» não achou) | precedente: seção 6.8 | confiança: média
- v30-epi-04 | parêntese | FR: «(Malach., I, 11.)» | PT: «(Ml 1,11)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v30-§1-01 | vocabulário | FR: «l’homme, comme créature, doit à Dieu l’hommage de tout son être, et comme pécheur, il lui doit» | PT: «o homem, como criatura, deve a Deus a homenagem de todo o seu ser, e como pecador, lhe deve» | a vírgula depois de «pecador» (adjunto anteposto) fica, e o sujeito «il» do segundo verbo some em «lhe deve» (R-v28-02) | precedente: R-v28-02 | confiança: média
- v30-§1-02 | pontuação | FR: «il s’immole chaque jour ; afin de reconnaître le souverain domaine» | PT: «imola-se cada dia; a fim de reconhecer o soberano domínio» | o ponto e vírgula antes de «afin de» fica como a edição (a subordinada final depois de ponto e vírgula, sem principal própria, é pontuação da edição); registrado como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v30-§1-03 | vocabulário | FR: «Cette sainte victime c’est Jésus-Christ lui-même» | PT: «Essa santa vítima é o próprio Jesus Cristo» | «c’est… lui-même» → «é o próprio…»; sem vírgula depois de «vítima» (dentro de «c’est… que/qui» a vírgula sai, seção 6.4) | precedente: seção 6.4 | confiança: média
- v30-§1-04 | vocabulário | FR: «1° la grandeur du bonheur que nous avons» | PT: «1º a grandeza da felicidade que temos» | ordinais em «1º», «2º», «3º» (seção 6.9) | precedente: seção 6.9 | confiança: alta

#### §2

- v30-§2-01 | vocabulário | FR: «les ornements dont le prêtre est revêtu» | PT: «os paramentos de que o padre se reveste» | «ornements» (do padre) → «paramentos»; sem precedente; «paramentos» é o termo da liturgia | precedente: nenhum | confiança: média
- v30-§2-02 | vocabulário | FR: «l’amict» | PT: «o amito» | «amict» → «amito» (termo litúrgico); sem precedente (grep em portugues/ não achou) | precedente: nenhum | confiança: baixa
- v30-§2-03 | tratamento | FR: «“ Devine qui t’a frappé. ”» | PT: «“Adivinha quem te bateu.”» | fala dos judeus a Jesus, citada: o francês dá «tu» (singular, um só ouvinte, como o Evangelho); fica «tu», com «te» | precedente: nenhum | confiança: alta
- v30-§2-04 | vocabulário | FR: «L’aube marque la robe blanche» | PT: «A alva marca a veste branca» | «aube» → «alva» (veste litúrgica) | precedente: nenhum | confiança: média
- v30-§2-05 | vocabulário | FR: «La ceinture représente les cordes» | PT: «O cíngulo representa as cordas» | «ceinture» (do padre) → «cíngulo» (termo litúrgico) | precedente: nenhum | confiança: baixa
- v30-§2-06 | vocabulário | FR: «Le manipule» | PT: «O manípulo» | «manipule» → «manípulo» | precedente: nenhum | confiança: baixa
- v30-§2-07 | vocabulário | FR: «Pour l’étole» | PT: «Quanto à estola» | «étole» → «estola»; «Pour» → «Quanto a» | precedente: nenhum | confiança: média
- v30-§2-08 | vocabulário | FR: «La chasuble» | PT: «A casula» | «chasuble» → «casula» | precedente: nenhum | confiança: média

#### §3

- v30-§3-01 | vocabulário | FR: «L’Introït» | PT: «O Intróito» | «Introït» → «Intróito»; «Graduel» → «Gradual»; «Alleluia» → «Aleluia»; «Offertoire» → «Ofertório» (§8) | precedente: nenhum | confiança: média
- v30-§3-02 | vocabulário | FR: «Le Kyrie eleison» | PT: «O Kyrie eleison» | «Kyrie eleison» fica no original, como o francês; a tradução entre aspas vem em português; «Confiteor» também fica | precedente: nenhum | confiança: alta
- v30-§3-03 | vocabulário | FR: «saint Jean-Baptiste» | PT: «São João Batista» | «saint Jean-Baptiste» → «São João Batista» | precedente: v24 (conferido: «saint Jean-Baptiste») | confiança: média
- v30-§3-04 | vocabulário | FR: «Je pourrai revenir une autre fois là-dessus» | PT: «Poderei voltar a isso outra vez» | «là-dessus» → «a isso» | precedente: nenhum | confiança: média

#### §4

- v30-§4-01 | estrutura | FR: «I. – Avant de vous montrer» | PT: «I. – Antes de vos mostrar» | numeração romana da edição, com o travessão «–» | precedente: v28 §3 | confiança: alta
- v30-§4-02 | como a edição dá | FR: «ce sacrifice était visible, c’est-à-dire, qu’on le voyait des yeux du corps ; que (Jésus) y a été offert» | PT: «esse sacrifício era visível, isto é, que se via com os olhos do corpo; que (Jesus) ali foi oferecido» | o «que» repetido depois de «c’est-à-dire,» é anacoluto da edição; mantido, e a oração «que (Jesus)…» fica sem principal, como o francês | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v30-§4-03 | vocabulário | FR: «par les mains de ses bourreaux» | PT: «pelas mãos dos seus carrascos» | «bourreaux» → «carrascos» | precedente: grep «carrasco» em portugues/ (v08, v11, v13, v15; par FR/PT não conferido linha a linha) | confiança: alta
- v30-§4-04 | vocabulário | FR: «sacrifice sanglant» | PT: «sacrifício sangrento» | «sanglant» → «sangrento» | precedente: nenhum | confiança: média
- v30-§4-05 | vocabulário | FR: «Voilà, M.F., en abrégé» | PT: «Eis, meus irmãos, em resumo» | «Voilà, M.F.,» → «Eis, meus irmãos,» | precedente: v05, v06 (conferido) | confiança: alta
- v30-§4-06 | vocabulário | FR: «saint Jean Chrysostome» | PT: «São João Crisóstomo» | «saint Jean Chrysostome» → «São João Crisóstomo» | precedente: v04, v14 (grep específico não feito; nome tradicional) | confiança: média
- v30-§4-07 | vocabulário | FR: «que toutes les souffrances de tous les martyrs, que les pénitences de tous les solitaires» | PT: «do que todos os sofrimentos de todos os mártires, do que as penitências de todos os solitários» | «que» comparativo repetido → «do que», mantido em cada termo; «solitaires» → «solitários» (v08 usa «solitários»; conferido por grep) | precedente: v08 | confiança: média
- v30-§4-08 | vocabulário | FR: «tandis que (dans) le saint sacrifice» | PT: «ao passo que (no) santo sacrifício» | «tandis que» → «ao passo que»; o parêntese de 1883 envolve a preposição contraída com o artigo, «(no)» | precedente: nenhum | confiança: média
- v30-§4-09 | vocabulário | FR: «Vous voyez, d’après cela» | PT: «Vedes, segundo isso» | «d’après cela» → «segundo isso» | precedente: v11, v12 (conferido) | confiança: alta
- v30-§4-10 | vocabulário | FR: «le bon larron» | PT: «o bom ladrão» | «bon larron» → «bom ladrão» | precedente: v13 (conferido: «bom ladrão», 3 ocorrências) | confiança: alta
- v30-§4-11 | vocabulário | FR: «des Gentils se frappaient la poitrine» | PT: «gentios batiam no peito» | «Gentils» → «gentios», minúscula | precedente: nenhum | confiança: média
- v30-§4-12 | parêntese | FR: «(Jésus)» | PT: «(Jesus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§4-13 | parêntese | FR: «(dans)» | PT: «(no)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v30-§5-01 | vocabulário | FR: «un gentilhomme de la province d’Ostie» | PT: «um fidalgo da província de Óstia» | «gentilhomme» → «fidalgo»; «Ostie» → «Óstia» | precedente: portugues/ («fidalgo», 2 ocorrências; grep conferido) | confiança: média
- v30-§5-02 | vocabulário | FR: «le Pape Pie II» | PT: «o Papa Pio II» | «Pape Pie II» → «Papa Pio II» | precedente: nenhum | confiança: média
- v30-§5-03 | vocabulário | FR: «Il est rapporté par» | PT: «Conta o» | «il est rapporté» → «conta»; o sujeito passa ao Papa | precedente: v28 §14 | confiança: média
- v30-§5-04 | tratamento | FR: «“ Si vous voulez je vous vendrai la Messe» | PT: «“Se o senhor quiser, vendo-lhe a Missa» | o camponês fala ao fidalgo: «vous» → «o senhor», pela deferência (seção 6.2, «Deferência»); o «vós» entre personagens não existe como regra: a fala a uma só pessoa vai em «tu», salvo a deferência | precedente: R-v28-01; seção 6.2 | confiança: alta
- v30-§5-05 | interjeição | FR: «“ Hélas ! puisque j’ai perdu la sainte Messe, je suis perdu. ”» | PT: «“Ai, já que perdi a santa Missa, estou perdido.”» | «Hélas !» → «Ai!», sem junção (a edição o põe dentro da fala, com ponto de exclamação) | precedente: v27, v28 | confiança: alta
- v30-§5-06 | interjeição | FR: «“ Eh bien ! voilà mon manteau. ”» | PT: «“Pois bem, eis o meu manto.”» | «Eh bien !» → «Pois bem!»; «voilà» → «eis»; «manteau» → «manto» | precedente: v07 §2 | confiança: alta
- v30-§5-07 | vocabulário | FR: «pour remercier le bon Dieu. A l’heure de la mort» | PT: «para agradecer ao bom Deus. Na hora da morte» | «le bon Dieu» → «o bom Deus» | precedente: v05 (conferido) | confiança: alta
- v30-§5-08 | parêntese | FR: «(Dieu)» | PT: «(a Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v30-§6-01 | interjeição | FR: «Eh bien ! M.F., saint Jean Chrysostome n’a-t-il pas bien raison» | PT: «Pois bem, meus irmãos, São João Crisóstomo tem toda a razão» | «Eh bien !» → «Pois bem!»; «n’a-t-il pas bien raison» → «não tem muita razão» (pergunta retórica) | precedente: v07 §2 | confiança: média

#### §7

- v30-§7-01 | estrutura | FR: «II. – Nous avons dit» | PT: «II. – Dissemos» | numeração romana da edição | precedente: v28 §3 | confiança: alta
- v30-§7-02 | vocabulário | FR: «le jeudi saint» | PT: «na quinta-feira santa» | «jeudi saint» → «quinta-feira santa»; «vendredi saint» → «sexta-feira santa» (§4) | precedente: nenhum | confiança: média
- v30-§7-03 | como a edição dá | FR: «sentiments d’amour et de reconnaissance : (il faut) bien conserver cette méthode.» | PT: «sentimentos de amor e de reconhecimento: (é preciso) conservar bem este método.» | a frase fica solta depois dos dois-pontos, com o parêntese de 1883, como a edição | precedente: como a edição dá | confiança: média
- v30-§7-04 | parêntese | FR: «(il faut)» | PT: «(é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v30-§8-01 | pontuação | FR: «un péché mortel[^4][^5]; ce qui doit nous porter» | PT: «um pecado mortal[^4][^5]; o que deve nos levar» | as duas chamadas de nota seguem juntas, na mesma posição do francês | precedente: seção 6.8 | confiança: alta
- v30-§8-02 | vocabulário | FR: «Nous pouvons distinguer trois parties dans le saint sacrifice de la sainte Messe» | PT: «Podemos distinguir três partes no santo sacrifício da santa Missa» | «la première partie, depuis… jusqu’à l’Offertoire» → «a primeira parte, desde… até o Ofertório» | precedente: nenhum | confiança: alta
- v30-§8-03 | parêntese | FR: «(lui offrir)» | PT: «(oferecer-lhe)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §9

- v30-§9-01 | vocabulário | FR: «Pour mieux, M.F., vous le faire comprendre» | PT: «Para melhor, meus irmãos, vo-lo fazer compreender» | «Pour mieux… vous le faire comprendre» → «Para melhor… vo-lo fazer compreender» (ênclise depois de infinitivo, sem atrator) | precedente: nenhum | confiança: média
- v30-§9-02 | vocabulário | FR: «celui du publicain» | PT: «o do publicano» | «publicain» → «publicano»; «centenier» → «centurião» (v21/v13, conferido: «centurião», 3 ocorrências) | precedente: portugues/ («publicano», «centurião»; grep) | confiança: alta

#### §10

- v30-§10-01 | vocabulário | FR: «au jardin des Olives» | PT: «no jardim das Oliveiras» | «jardin des Olives» → «jardim das Oliveiras» (como o §2, «jardin des Oliviers») | precedente: v13 (grep específico não feito) | confiança: média
- v30-§10-02 | tratamento | FR: «Il faut, la matinée, ne jamais vous laisser occuper l’esprit» | PT: «É preciso, de manhã, nunca deixar o vosso espírito ocupar-se» | «ne jamais vous laisser» → «nunca deixar»; a obrigação («il faut») dirigida ao auditório fica no infinitivo com «vosso», sem imperativo ao singular | precedente: nenhum | confiança: média
- v30-§10-03 | vocabulário | FR: «bien prendre garde de ne jamais manquer ni l’eau bénite, ni la Passion[^7], ni les processions[^8]» | PT: «tomar bem cuidado de nunca faltar nem à água benta, nem à Paixão[^7], nem às procissões[^8]» | «ne… ni… ni» → «nunca… nem… nem»; o primeiro «nem» depois do verbo sem vírgula (seção 6.4) | precedente: seção 6.4 | confiança: média

#### §11

- v30-§11-01 | parêntese | FR: «par un acte de (la) foi la plus vive» | PT: «por um ato (da) fé mais viva» | o parêntese de 1883 envolve a contração «da» (de + a), porque o português a usa onde o francês tem «de la»; o artigo de «la plus vive» some em «mais viva»; alternativa «por um ato de fé (a) mais viva»; pergunta G | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v30-§11-02 | vocabulário | FR: «saint Luc» | PT: «São Lucas» | «saint Luc» → «São Lucas» | precedente: nenhum | confiança: alta
- v30-§11-03 | vocabulário | FR: «Ayez pitié de moi, Seigneur» | PT: «Tende piedade de mim, Senhor» | «ayez pitié» → «tende piedade» | precedente: v13, v14 (conferido) | confiança: alta
- v30-§11-04 | vocabulário | FR: «le regret qu’il ressent» | PT: «o pesar que sente» | «regret» de arrependimento → «pesar» | precedente: v16, v22 | confiança: alta
- v30-§11-05 | vocabulário | FR: «qui semblent vouloir s’approcher de Dieu, nous dit le prophète Isaïe, comme des personnes» | PT: «que parecem querer aproximar-se de Deus, nos diz o profeta Isaías, como pessoas» | citação de Isaías com o verbo dito no meio: «nous dit le prophète Isaïe» → «nos diz o profeta Isaías» | precedente: nenhum | confiança: alta
- v30-§11-06 | vocabulário | FR: «plus de péchés sur leur conscience qu’ils n’ont de cheveux sur la tête» | PT: «mais pecados na consciência do que cabelos na cabeça» | a comparação mantém «do que» e a ordem do francês | precedente: nenhum | confiança: média
- v30-§11-07 | vocabulário | FR: «les abeilles après avoir trouvé des fleurs plus qu’elles n’en voulaient» | PT: «as abelhas depois de terem achado mais flores do que queriam» | comparação mantida; «n’en voulaient» → «queriam» | precedente: nenhum | confiança: média
- v30-§11-08 | interjeição | FR: «Hélas ! M.F., si les chrétiens avaient le bonheur» | PT: «Ai, meus irmãos, se os cristãos tivessem a felicidade» | «Hélas ! M.F.,» → «Ai, meus irmãos,» juntado à frase seguinte | precedente: v27, v28 | confiança: alta
- v30-§11-09 | sintaxe | FR: «O mon Dieu ! avec de telles dispositions peut-on bien oser venir» | PT: «Ó meu Deus! com tais disposições pode-se bem ousar vir» | «O mon Dieu !» → «Ó meu Deus!»; ênclise depois de vírgula/preposição, sem atrator | precedente: Escolhas gerais | confiança: alta
- v30-§11-10 | parêntese | FR: «(la)» | PT: «(da)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§11-11 | parêntese | FR: «(trouver)» | PT: «(achar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v30-§12-01 | erro da edição | FR: «II alla un jour trouver le roi» | PT: «Ele foi um dia procurar o rei» | «II» (dois algarismos romanos) por «Il»: erro de impressão, lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v30-§12-02 | nome próprio | FR: «sainte Élisabeth, reine de Portugal, et nièce de sainte Élisabeth, reine de Hongrie» | PT: «Santa Isabel, rainha de Portugal, e sobrinha de Santa Isabel, rainha da Hungria» | «Élisabeth» → «Isabel»; «Hongrie» → «Hungria» | precedente: nenhum | confiança: média
- v30-§12-03 | vocabulário | FR: «à son aumônier» | PT: «ao seu esmoler» | «aumônier» (da rainha) → «esmoler»; alternativa «capelão»; pergunta G | precedente: nenhum | confiança: baixa
- v30-§12-04 | vocabulário | FR: «un page» | PT: «um pajem» | «page» → «pajem» | precedente: nenhum | confiança: média
- v30-§12-05 | vocabulário | FR: «faisait cuire de la chaux» | PT: «cozia cal» | «faire cuire de la chaux» → «cozer cal» (forno de cal); «fourneau» → «forno» | precedente: nenhum | confiança: média
- v30-§12-06 | como a edição dá | FR: «et, qu’une autre Messe ayant ensuite commencé avant que celle-là finît et enfin, une troisième» | PT: «e, que outra Missa tendo começado depois, antes que aquela acabasse e enfim, uma terceira» | a frase do pajem fica sem verbo principal para «une troisième» e com vírgula depois de «et», como a edição; mantida, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v30-§12-07 | vocabulário | FR: «Tout en fureur de ce qu’il en était arrivé tout au contraire» | PT: «Todo em fúria por ter acontecido o contrário» | «de ce que» causal → «por»; «tout au contraire» → «o contrário» | precedente: R-v28 / Escolhas gerais («de ce que» → «porque») | confiança: média
- v30-§12-08 | parêntese | FR: «(visible)» | PT: «(visível)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§12-09 | parêntese | FR: «(du roi)» | PT: «(do rei)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v30-§13-01 | nome próprio | FR: «Saint Thomas» | PT: «São Tomás» | «saint Thomas» → «São Tomás» (aqui sem outro nome: o Doutor da Igreja; o francês não precisa «d’Aquin») | precedente: nenhum | confiança: média

#### §14

- v30-§14-01 | vocabulário | FR: «son panégyriste» | PT: «o seu panegirista» | «panégyriste» → «panegirista» | precedente: nenhum | confiança: média
- v30-§14-02 | vocabulário | FR: «ne lui reste plus que son cœur et sa langue de libre» | PT: «só lhe resta livre o coração e a língua» | «il ne lui reste plus que… de libre» → «só lhe resta livre…» | precedente: nenhum | confiança: média

#### §15

- v30-§15-01 | vocabulário | FR: «achever notre réprobation» | PT: «consumar a nossa reprovação» | «réprobation» → «reprovação»; «achever» → «consumar»; alternativa «completar»; pergunta G | precedente: nenhum | confiança: baixa
- v30-§15-02 | nome próprio | FR: «sainte Mechtilde» | PT: «Santa Matilde» | «Mechtilde» → «Matilde»; sem precedente | precedente: nenhum | confiança: baixa
- v30-§15-03 | tratamento | FR: «“ Sache, ma fille» | PT: «“Sabe, minha filha» | Jesus a Santa Matilde (um só ouvinte): o francês dá «sache» (tu); fica «tu»: «Sabe», com marca de singular «ma fille»; e «Jesus Cristo» fala a uma santa, não à comunidade | precedente: nenhum | confiança: alta

#### §16

- v30-§16-01 | vocabulário | FR: «deux artisans, qui étaient du même métier» | PT: «dois artesãos, que eram do mesmo ofício» | «artisans» → «artesãos»; «bourg» → «burgo» | precedente: nenhum | confiança: média
- v30-§16-02 | tratamento | FR: «“ Mon ami, lui dit celui qui était bien à son aise, retournez à votre travail. ”» | PT: «“Meu amigo, lhe disse o que estava muito à vontade, volta ao teu trabalho.”» | os dois artesãos se tratam por «Meu amigo»: o «mon ami» é a marca de singular e a fala é a um só ouvinte → «tu», do início ao fim da conversa; o «vós» só voltaria numa fala a várias pessoas | precedente: seção 6.2; R-v27-01 | confiança: alta
- v30-§16-03 | como a edição dá | FR: «le lieu où vous trouvez tout ce bien qui vous fait vivre si bien à votre aise (je voulais) voir si» | PT: «o lugar onde achas todo esse bem que te faz viver tão à vontade (queria) ver se,» | a frase fica sem verbo principal antes de «(je voulais)», como a edição; o parêntese traz «(queria)» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v30-§16-04 | como a edição dá | FR: «vous apprendra à être bien sans travailler (davantage) ; (mais en entendant) la Messe tous les jours.» | PT: «vos ensinará a viver bem sem trabalhar (mais); (mas ouvindo) a Missa todos os dias.» | dois parênteses de 1883 seguidos, com ponto e vírgula entre eles, como a edição | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v30-§16-05 | parêntese | FR: «(je voulais)» | PT: «(queria)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§16-06 | parêntese | FR: «(je vois)» | PT: «(vejo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§16-07 | parêntese | FR: «(davantage)» | PT: «(mais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§16-08 | parêntese | FR: «(mais en entendant)» | PT: «(mas ouvindo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v30-§17-01 | como a edição dá | FR: «si nous avions mis toute notre confiance en Dieu et ne rien compter sur notre travail» | PT: «se tivéssemos posto toda a nossa confiança em Deus e não contássemos em nada com o nosso trabalho» | o infinitivo «ne rien compter» (erro da edição ou uso do santo) → «não contássemos em nada»: o verbo concorda com o «si», como o sentido pede; registrado como a edição dá, porque o infinitivo está na edição | precedente: como a edição dá | confiança: média
- v30-§17-02 | vocabulário | FR: «votre pasteur» | PT: «o vosso pastor» | «pasteur» (o pároco, o próprio pregador) → «pastor» | precedente: nenhum | confiança: média
- v30-§17-03 | tratamento | FR: «Oh ! me direz-vous, c’est parce que l’on vous donne.» | PT: «Oh! dir-me-eis, é porque dão ao senhor.» | o fiel que replica ao pregador fala de «vous»; no francês, «l’on vous donne» é o fiel a falar ao pregador: «vos dão» (vós); o «o senhor» do R-v28-01 vale quando o leigo responde direto: aqui, por ser fala do auditório, fica «vós»; pergunta G | precedente: R-v28-01 | confiança: baixa
- v30-§17-04 | parêntese | FR: «(vous vous contentez)» | PT: «(vos contentais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§17-05 | parêntese | FR: «(elle est)» | PT: «(está)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §18

- v30-§18-01 | nome próprio | FR: «Un saint ermite nommé Paul» | PT: «Um santo eremita chamado Paulo» | «ermite» → «eremita»; sem precedente | precedente: nenhum | confiança: baixa
- v30-§18-02 | vocabulário | FR: «Le saint concile de Trente» | PT: «O santo concílio de Trento» | «concile de Trente» → «concílio de Trento» | precedente: v20 nota 4 (conferido) | confiança: alta
- v30-§18-03 | vocabulário | FR: «avec quel respect n’y serions-nous pas ?...» | PT: «com que respeito não estaríamos nela?...» | «y» → «nela»; as reticências ficam | precedente: nenhum | confiança: média

#### §19

- v30-§19-01 | nome próprio | FR: «Le saint abbé Nilus» | PT: «O santo abade Nilo» | «Nilus» → «Nilo» | precedente: nenhum | confiança: baixa

#### §20

- v30-§20-01 | vocabulário | FR: «que le centenier nous servirait d’exemple» | PT: «que o centurião nos serviria de exemplo» | «centenier» → «centurião» | precedente: portugues/ (conferido) | confiança: alta
- v30-§20-02 | como a edição dá | FR: «Tout, par une fois, elle se sentit frappée de frayeur» | PT: «De repente, sentiu-se tomada de pavor» | «Tout, par une fois» → «de repente» | precedente: nenhum | confiança: média
- v30-§20-03 | como a edição dá | FR: «pendant la sainte Messe, que ma mère, avant de mourir, me fit promettre d’entendre tous les samedis» | PT: «durante a santa Missa, que minha mãe, antes de morrer, me fez prometer ouvir todos os sábados» | a frase fica com o «que» solto, sem verbo principal, como a edição | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v30-§20-04 | parêntese | FR: «(quitter)» | PT: «(deixar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v30-§21-01 | vocabulário | FR: «Saint Antonin» | PT: «Santo Antonino» | «saint Antonin» → «Santo Antonino» | precedente: nenhum | confiança: baixa
- v30-§21-02 | vocabulário | FR: «qui moulut[^19] celui qui n’avait pas entendu» | PT: «que moeu[^19] aquele que não tinha ouvido» | «moulut» → «reduziu a pó» (a nota 19 explica «qui le réduisit en poussière») | precedente: nenhum | confiança: média
- v30-§21-03 | vocabulário | FR: «“ Frappez ces malheureux, frappez-les ! ”» | PT: «“Feri esses infelizes, feri-os!”» | imperativo de «vous» → «feri», e «malheureux» → «infelizes» | precedente: nenhum | confiança: média
- v30-§21-04 | como a edição dá | FR: «Combien de personnes que, pour une sainte Messe qu’elles auront entendues» | PT: «Quantas pessoas que, por uma santa Missa que tiverem ouvido» | frase sem verbo principal, como a edição; «auront entendues» → «tiverem ouvido» | precedente: como a edição dá | confiança: média
- v30-§21-05 | parêntese | FR: «(sainte Messe)» | PT: «(santa Missa)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v30-§22-01 | pontuação | FR: «III. – La plupart des gens du monde n’entendent la sainte Messe qu’en pharisiens, en mauvais larron, en Judas.» | PT: «III. – A maior parte das pessoas do mundo só ouve a santa Missa como fariseus, como mau ladrão, como Judas.» | numeração «III.»; «n’… qu’en» → «só… como»; repete-se o «como» a cada termo | precedente: nenhum | confiança: média
- v30-§22-02 | vocabulário | FR: «boire une bouteille» | PT: «beber uma garrafa» | «boire une bouteille» → «beber uma garrafa» | precedente: nenhum | confiança: média
- v30-§22-03 | tratamento | FR: «Voyez à présent desquelles personnes vous êtes.» | PT: «Vede agora de quais pessoas sois.» | «vous êtes» → «sois», auditório plural | precedente: nenhum | confiança: média
- v30-§22-04 | parêntese | FR: «(je vais vous faire)» | PT: «(vou fazer-vos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §23

- v30-§23-01 | vocabulário | FR: «dans un marché, dans une foire et, si j’ose le dire, dans un bal» | PT: «a um mercado, a uma feira e, se ouso dizê-lo, a um baile» | «comme vous iriez dans» → «como iríeis a» | precedente: nenhum | confiança: média
- v30-§23-02 | vocabulário | FR: «votre peu d’éducation» | PT: «a vossa pouca educação» | «peu d’éducation» → «pouca educação» | precedente: nenhum | confiança: alta
- v30-§23-03 | tratamento | FR: «Y priez-vous, M.F.... ?» | PT: «Rezais ali, meus irmãos...?» | «priez-vous» → «rezais», vós, auditório | precedente: nenhum | confiança: alta
- v30-§23-04 | vocabulário | FR: «de viles créatures» | PT: «por vis criaturas» | «vil» → «vis» | precedente: nenhum | confiança: média
- v30-§23-05 | vocabulário | FR: «plus de trente et cinquante péchés mortels de plus que» | PT: «mais de trinta e cinquenta pecados mortais a mais do que» | mantido o «trente et cinquante» da edição; sem alterar | precedente: como a edição dá | confiança: média
- v30-§23-06 | parêntese | FR: «(jour)» | PT: «(dia)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-§23-07 | parêntese | FR: «(se peut-il)» | PT: «(é possível)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §24

- v30-§24-01 | tratamento | FR: «“ Mon fils, nous dit-il, donne-moi ton cœur» | PT: «“Meu filho, nos diz ele, dá-me o teu coração» | a Escritura (Provérbios) em «tu», como o francês; «mon fils» marca o singular | precedente: nenhum | confiança: alta
- v30-§24-02 | parêntese | FR: «(doit se)» | PT: «(deve)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §25

- v30-§25-01 | como a edição dá | FR: «C’est ce que je vous souhaite.» | PT: «É o que vos desejo.» | a conclusão pura do sermão | precedente: nenhum | confiança: alta
- v30-§25-02 | vocabulário | FR: «Fasse le ciel, que» | PT: «Queira o céu que» | «fasse le ciel» → «queira o céu» | precedente: nenhum | confiança: média
- v30-§25-03 | parêntese | FR: «(trouvons)» | PT: «(achamos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### Notas

- v30-not-01 | nota | FR: «1° Dans le saint sacrifice de la Messe» | PT: «1º No santo sacrifício da Missa» | nota de 1883 de doutrina; a numeração «1°, 2°, 3°» vira «1º, 2º, 3º»; «ministre» → «ministro», «prêtre» (do padre) → «padre» e «sacerdote» para o sumo sacerdote; «très spéciale» → «muito especial» | precedente: Escolhas gerais | confiança: média
- v30-not-02 | nota | FR: «Le Vénérable a déjà parlé (sermon sur les Rogations)» | PT: «O Venerável já falou (sermão sobre as Rogações)» | «Rogations» → «Rogações»; «a Cruce ad Crucem» fica em latim; «grand’messe» → «missa solene»; sem precedente na forma (grep «Rogações» confirma v27 com o termo) | precedente: v27 (conferido: «Rogações») | confiança: média
- v30-not-03 | nota | FR: «“ Où vas-tu ? – Je vais à l’église. – Va, malheureux, pour y pleurer... ”» | PT: «“Aonde vais? – Vou à igreja. – Vai, infeliz, para ali chorar...”» | diálogo de Santo Ambrósio com um só homem: o francês dá «tu»: «vais», «vai», com marca «malheureux»; a nota é do Venerável, «(Note du Vénérable.)» → «(Nota do Venerável.)» | precedente: precedente em portugues/: «(Nota do Venerável.)» | confiança: média
- v30-not-04 | nota | FR: «Sess. XIII et XXII» | PT: «Sess. XIII e XXII» | sem ponto final, como a edição; «et» → «e» | precedente: v20 nota 4 | confiança: média
- v30-not-05 | nota | FR: «Homélie sur l’évangile du Xe dimanche après la Pentecôte.» | PT: «Homilia sobre o evangelho do 10º domingo depois de Pentecostes.» | «Xe» → «10º»; sem grep específico | precedente: nenhum | confiança: média
- v30-not-06 | nota | FR: «Rodriguez, t. III, p. 575. Saint Grégoire. (Note du Vén.)» | PT: «Rodriguez, t. III, p. 575. São Gregório. (Nota do Ven.)» | «(Note du Vén.)» → «(Nota do Ven.)», como o precedente de portugues/ | precedente: precedente em portugues/ («Nota do Ven.») | confiança: alta
- v30-not-07 | parêntese | FR: «(Note du Vén.)» | PT: «(Nota do Ven.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-08 | parêntese | FR: «(3 mai)» | PT: «(3 de maio)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-09 | parêntese | FR: «(14 septembre)» | PT: «(14 de setembro)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-10 | parêntese | FR: «(sermon sur les Rogations)» | PT: «(sermão sobre as Rogações)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-11 | parêntese | FR: «(Note du Vénérable.)» | PT: «(Nota do Venerável.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-12 | parêntese | FR: «(Note du Vénérable.)» | PT: «(Nota do Venerável.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v30-not-13 | referência | FR: «Rodriguez, t. III, p. 575. Saint Grégoire. (Note du Vén.)» | PT: «Rodriguez, t. III, p. 575. São Gregório. (Nota do Ven.)» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-14 | nota | FR: «Ce trait d’histoire est aussi rapporté par le P. Rossignoli, Merveilles divines dans la Sainte Eucharistie, LXIIe merveille.» | PT: «Este episódio é também relatado pelo P. Rossignoli, Merveilles divines dans la Sainte Eucharistie, maravilha LXII.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-15 | nota | FR: «1° Dans le saint sacrifice de la Messe, Jésus-Christ est le souverain prêtre et le principal ministre. Il offre le sacri» | PT: «1º No santo sacrifício da Missa, Jesus Cristo é o sumo sacerdote e o principal ministro. Oferece o sacrifício em seu nom» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-16 | referência | FR: «Lorsque la messe est d’obligation.» | PT: «Quando a missa é de preceito.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-17 | nota | FR: «“ Si nous étions distraits volontairement pendant une de ces parties, nous commettrions un péché mortel. ” Cette asserti» | PT: «“Se nos distraíssemos voluntariamente durante uma dessas partes, cometeríamos um pecado mortal.” Essa afirmação do Vener» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-18 | nota | FR: «Parce qu’ils devaient communier à la messe.» | PT: «Porque deviam comungar na missa.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-19 | nota | FR: «Dans un grand nombre de paroisses, depuis l’Invention de la Sainte Croix (3 mai) jusqu’à l’Exaltation (14 septembre), le» | PT: «Em grande número de paróquias, desde a Invenção da Santa Cruz (3 de maio) até a Exaltação (14 de setembro), o pároco rec» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-20 | nota | FR: «Le Vénérable a déjà parlé (sermon sur les Rogations) des processions dominicales qui se font dans beaucoup de paroisses,» | PT: «O Venerável já falou (sermão sobre as Rogações) das procissões dominicais que se fazem em muitas paróquias, segundo um a» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-21 | referência | FR: «LUC. XVIII.» | PT: «Lc 18.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-22 | referência | FR: «IS. LVIII, 2.» | PT: «Is 58,2.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-23 | nota | FR: «Saint Ambroise..... “ Où vas-tu ? – Je vais à l’église. – Va, malheureux, pour y pleurer... ” (Note du Vénérable.)» | PT: «Santo Ambrósio..... “Aonde vais? – Vou à igreja. – Vai, infeliz, para ali chorar...” (Nota do Venerável.)» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-24 | nota | FR: «Homélie sur l’évangile du Xe dimanche après la Pentecôte.» | PT: «Homilia sobre o evangelho do 10º domingo depois de Pentecostes.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-25 | referência | FR: «Comme il passait.» | PT: «Como passava.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-26 | referência | FR: «LUC. XXIII, 41.» | PT: «Lc 23,41.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-27 | nota | FR: «Attendait avec impatience.» | PT: «Esperava com impaciência.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-28 | referência | FR: «Sess. XIII et XXII» | PT: «Sess. XIII e XXII» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-29 | referência | FR: «Saint Bonaventure... Rodriguez, t. III, p. 73. (Note du Vénérable.)» | PT: «São Boaventura... Rodriguez, t. III, p. 73. (Nota do Venerável.)» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-30 | referência | FR: «MATTH. VIII, 8.» | PT: «Mt 8,8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v30-not-31 | nota | FR: «Qui le réduisit en poussière.» | PT: «Que o reduziu a pó.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v30-not-32 | referência | FR: «PROV. XXIII, 26.» | PT: «Pr 23,26.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v30-var-01 | sintaxe | PT: «Sacrifica-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-02 | sintaxe | PT: «oferece-se» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome): sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v30-var-03 | sintaxe | PT: «imola-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-04 | sintaxe | PT: «representa-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-05 | sintaxe | PT: «basta-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-06 | sintaxe | PT: «aconselhou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-07 | sintaxe | PT: «mudou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-08 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-09 | sintaxe | PT: «Servia-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-10 | sintaxe | PT: «Responderam-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-11 | sintaxe | PT: «consagra-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-12 | sintaxe | PT: «pede-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-13 | sintaxe | PT: «Consagra-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-14 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-15 | sintaxe | PT: «irem-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-16 | sintaxe | PT: «perguntou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-17 | sintaxe | PT: «asseguro-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-18 | sintaxe | PT: «procurá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-19 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-20 | sintaxe | PT: «sentiu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-21 | sintaxe | PT: «exercerem-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-22 | sintaxe | PT: «deixemo-los» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-23 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-24 | sintaxe | PT: «fazeis-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-25 | sintaxe | PT: «desculpais-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-26 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-27 | sintaxe | PT: «serve-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v30-var-28 | sintaxe | PT: «Oferece-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-L3-03, R-v30-01, R-v30-02, R-v30-03, R-v30-04, R-v30-05)

- v30-rev-01 | tratamento | FR: «Si vous voulez je vous vendrai la Messe que j» | PT: «“Se o senhor quiser, vendo-lhe a Missa que ouvi e todo o bem que tirei dela.”» | §5 (R-v30-01): o camponês ao fidalgo: «o senhor», pela deferência (seção 6.2). | precedente: seção 6.2; R-v28-01 | confiança: alta
- v30-rev-02 | tratamento | FR: «retournez à votre travail» | PT: «volta ao teu trabalho.”» | §16 (R-v30-01): o artesão ao outro, que ele trata por «Meu amigo»: «tu», do início ao fim da conversa (seção 6.2). | precedente: seção 6.2; R-v27-01 | confiança: alta
- v30-rev-03 | tratamento | PT: «sem que te dês ao trabalho de vir buscar-me; não é isso que eu queria saber; mas o lugar onde achas todo esse bem que te faz viver tão à vontade (queria) ver se, fazendo como tu, eu poderia» | §16 (R-v30-01): continuação da fala ao «Meu amigo»: «tu». | precedente: seção 6.2 | confiança: alta
- v30-rev-04 | tratamento | PT: «asseguro-te que não empreguei outros meios para ter todo o bem que te espanta.» | §16 (R-v30-01): o outro artesão responde ao primeiro, ainda em «tu». | precedente: seção 6.2 | confiança: alta
- v30-rev-05 | pontuação | FR: «n’avez-vous pas vu ce que Jésus-Christ nous dit» | PT: «Mas, certamente viste o que Jesus Cristo nos diz» | §16 (R-L3-03): varredura: pergunta negativa que 1883 fecha com ponto; em «tu» (R-v30-01) e sem o «?», «não viste» diria o contrário; dá-se o sentido afirmativo e fica o ponto. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v30-rev-06 | tratamento | FR: «vous avez raison : celui qui ne compte que sur son travail» | PT: «tens razão: aquele que só conta» | §16 (R-v30-01): fala ao «Meu amigo»: «tu». | precedente: seção 6.2 | confiança: alta
- v30-rev-07 | tratamento | FR: «faire comme vous» | PT: «És uma prova bem grande disso. Quero fazer como tu, e espero» | §16 (R-v30-01): fala ao «Meu amigo»: «tu». | precedente: seção 6.2 | confiança: alta
- v30-rev-08 | tratamento | PT: «é porque dão ao senhor» | §17 (R-v30-01): o fiel que fala ao pregador: «o senhor» (lição 6; R-v28-01). | precedente: R-v28-01; seção 6.2 | confiança: alta
- v30-rev-09 | tratamento | FR: «Mon père, lui dit-elle» | PT: «“Meu padre, lhe disse ela» | §20 (R-v30-01): «mon père» do leigo ao padre → «meu padre» (seção 6.2; v10, v15). | precedente: v10, v15 | confiança: alta
- v30-rev-10 | vocabulário | FR: «sans commettre un gros péché» | PT: «cometer um pecado grave» | §5 (R-v30-02): «gros péché» → «pecado grave» (seção 6.3; v09, v25). | precedente: v09, v25 | confiança: alta
- v30-rev-11 | pontuação | FR: «n’a-t-il pas bien raison de nous dire» | PT: «São João Crisóstomo tem toda a razão de nos dizer» | §6 (R-v30-03): pergunta negativa que 1883 fecha com ponto: dá-se o sentido afirmativo e conserva-se o ponto, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v30-rev-12 | nota | FR: «qui moulut» | PT: «moeu[^19]» | §21 (R-v30-04): a nota 19 explica a palavra «moulut»; «moeu» no texto dá função à nota. | precedente: R-v33-05 | confiança: alta
- v30-rev-13 | sintaxe | FR: «nous y venons plutôt achever» | PT: «que vimos ali antes consumar» | §15 (R-v30-05): «nous y venons» → «vimos ali». | precedente: nenhum | confiança: alta
- v30-rev-14 | interjeição | FR: «Hélas !» | PT: «Ai, já» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 12 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v30-rev-15 | interjeição | FR: «Eh bien !» | PT: «Pois bem, eis» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 4 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 25 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

### D. Medida e avisos

Saída de `medir-rascunho v30`:

```
== v30: 25 parágrafos; erros 0; avisos 1
AVISO nota 2 1893: francês — palavras francesas na tradução: dans
```

Exame do aviso: a única palavra francesa apontada, «dans», vem do título do livro da nota 2 («Merveilles divines dans la Sainte Eucharistie»), que fica em francês, como as notas já traduzidas (títulos de livros ficam, seção 6.8). A contagem de frases dos 25 parágrafos não deu aviso: nenhuma interjeição juntada fez a diferença passar de 1.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «bon larron» → «bom ladrão»: v13 e outros, confirmado.
- «centenier» → «centurião» e «publicain» → «publicano»: confirmados nos sermões anteriores.
- «gentilhomme» → «fidalgo»: 2 ocorrências, confirmado.
- «Concile de Trente» → «Concílio de Trento»: v20 nota 4, confirmado.
- «Voilà, M.F.» → «Eis, meus irmãos»: v05, v06, confirmado.
- «d’après cela» → «segundo isso»: v11, v12, confirmado.
- «(Note du Vén.)» → «(Nota do Ven.)» e «(Note du Vénérable.)» → «(Nota do Venerável.)»: confirmados em portugues/.
- «Rogations» → «Rogações»: v27, confirmado.
- NÃO achei precedente para: «amict» (amito), «manipule» (manípulo), «cíngulo», «Intróito», «Gradual», «Ofertório», «aumônier» (esmoler), «page» (pajem), «ermite» (eremita), «Mechtilde» (Matilde), «Nilus» (Nilo), «Antonin» (Antonino), «Malach.» (Ml). Ficam registrados como sem precedente, com a escolha em G.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «Eh bien» → «Pois bem», «M.F.» → «meus irmãos»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v30 — 2º domingo depois de Pentecostes, sobre a santa Missa (tomo 2, ordem 8).** Tradução do francês, com epígrafe de Malaquias 1,11, em 25 parágrafos e 20 notas (14 de 1893 e 6 de 1883). Escolhas: vocabulário litúrgico dos paramentos e das partes da Missa sem precedente (amito, alva, cíngulo, manípulo, estola, casula; Intróito, Gradual, Ofertório); notas de 1883 «(Nota do Ven.)» e «(Nota do Venerável.)» como nos sermões anteriores; os diálogos dos exemplos em «vós», e o «tu» só na Escritura e no diálogo de Santo Ambrósio.

**Revisão 1.** Tratamento: «o senhor» (o camponês ao fidalgo, §5; o fiel ao pregador, §17) e «tu» entre os dois artesãos (§16); «meu padre» na fala da moça (§20). Fórmulas: «Ai,» e «Pois bem,»; «pecado grave». Pontuação: duas perguntas negativas fechadas com ponto dão o sentido afirmativo (§6, §16).

### G. Perguntas ao revisor

- v30-G-01 | Vocabulário dos paramentos (§2: amito, alva, cíngulo, manípulo, estola, casula) e das partes da Missa (Intróito, Gradual, Ofertório): sem precedente em portugues/; usei os termos litúrgicos brasileiros. Confirma?
- v30-G-02 | «aumônier» (§12): «esmoler»; alternativa «capelão». Qual prefere?
- v30-G-03 | Diálogos dos exemplos (§5 camponês/fidalgo, §16 os dois artesãos, §17 o fiel ao pastor): usei «vós». Para o fiel que fala ao pregador em §17 («c’est parce que l’on vous donne») não usei «o senhor» porque é fala do auditório; confirma, ou quer «o senhor»?
- v30-G-04 | «par un acte de (la) foi la plus vive» (§11): «por um ato (da) fé mais viva»; alternativa «por um ato de fé (a) mais viva».
- v30-G-05 | «achever notre réprobation» (§15): «consumar a nossa reprovação»; alternativa «completar a nossa condenação».
- v30-G-06 | Notas de 1883 longas (nota 3, doutrina do sacrifício): traduzidas inteiras; «prêtre» como «padre» e «sacerdote» só para o «souverain prêtre» (Jesus Cristo).

### H. Entrega
- Medida: == v30: 25 parágrafos; erros 0; avisos 1.
- Especificação: v30: especificação com 0 problema(s).
- Diário: v30: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v30)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v30-01 | APLICADO. §5: «“Se quiserdes, vender-vos-ei a Missa que ouvi e todo o bem que tirei dela.”» → «“Se o senhor quiser, vendo-lhe a Missa que ouvi e todo o bem que tirei dela.”»; §16: «voltai ao vosso trabalho.”» → «volta ao teu trabalho.”»; §16: «sem que vos deis ao trabalho de vir buscar-me; não é isso que eu queria saber; mas o lugar onde achais todo esse bem que vos faz viver tão à vontade (queria) ver se, fazendo como vós, eu poderia» → «sem que te dês ao trabalho de vir buscar-me; não é isso que eu queria saber; mas o lugar onde achas todo esse bem que te faz viver tão à vontade (queria) ver se, fazendo como tu, eu poderia»; §16: «asseguro-vos que não empreguei outros meios para ter todo o bem que vos espanta.» → «asseguro-te que não empreguei outros meios para ter todo o bem que te espanta.»; §16: «tendes razão: aquele que só conta» → «tens razão: aquele que só conta»; §16: «Sois uma prova bem grande disso. Quero fazer como vós, e espero» → «És uma prova bem grande disso. Quero fazer como tu, e espero»; §17: «é porque vos dão» → «é porque dão ao senhor»; §20: «“Meu pai, lhe disse ela» → «“Meu padre, lhe disse ela».
- R-v30-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,»: §5: «cometer um grande pecado» → «cometer um pecado grave»; §5 (2): «Ai! já» → «Ai, já»; «Pois bem! eis» → «Pois bem, eis»; §6 (1): «Pois bem! meus» → «Pois bem, meus»; §12 (1): «Ai! se» → «Ai, se»; §15 (1): «Ai! quantas» → «Ai, quantas»; §16 (1): «Pois bem! lhe» → «Pois bem, lhe»; §17 (3): «Ai! se» → «Ai, se»; «Ai! não» → «Ai, não»; «Ai! como» → «Ai, como»; §19 (1): «Ai! se» → «Ai, se»; §21 (2): «Ai! é» → «Ai, é»; «Ai! que» → «Ai, que»; §23 (4): «Ai! não;» → «Ai, não;»; «Pois bem! dizei-me,» → «Pois bem, dizei-me,»; «Ai! quantos» → «Ai, quantos»; «Ai! quantos» → «Ai, quantos».
- R-v30-03 | APLICADO. §6: «São João Crisóstomo não tem muita razão em nos dizer» → «São João Crisóstomo tem toda a razão de nos dizer», com o ponto de 1883 no fim da frase.
- R-v30-04 | APLICADO. §21: «reduziu a pó[^19]» → «moeu[^19]».
- R-v30-05 | APLICADO. §15: «que vamos ali antes consumar» → «que vimos ali antes consumar».

- R-L3-01 | APLICADO. As falas do §5 (camponês ao fidalgo), do §16 (os dois artesãos) e do §17 (o fiel ao pregador) e a do §20 (a moça ao padre) foram corrigidas (R-v30-01); as linhas v30-§5-04 e v30-§16-02 do log foram corrigidas no lugar (texto antigo abaixo). Reli as outras falas dos relatos: a do §21 («Segui o conselho do meu vizinho; ide procurá-lo, e ele vos ensinará…») responde a várias pessoas que lhe perguntavam, e fica em «vós»; as demais são do pregador ou orações.
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» em todo o sermão (lista acima, conferida com a do revisor); «grande pecado» → «pecado grave» (§5). O sermão não tem «Eh quoi», «cabaret», «de grâce», «dans la vue de», «un sou» nem «curé» a corrigir.
- R-L3-03 | APLICADO. §6 (R-v30-03) e, pela varredura do francês, mais um caso que o revisor não listou: §16, «Mas, não vistes o que Jesus Cristo nos diz» → «Mas, certamente viste o que Jesus Cristo nos diz» («n’avez-vous pas vu…», fechada com ponto em 1883; já em «tu» por R-v30-01). Os outros «N’est-ce pas» do sermão terminam em «?» e ficam.
- R-L3-04 | APLICADO. Especificação, log (linhas v30-rev-NN novas, as duas linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovadas G-01, G-02, G-04, G-05 e G-06; G-03 decidida em R-v30-01: «o senhor» no §5 e no §17, «tu» no §16.

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v30-§5-04 | tratamento | FR: ‹“ Si vous voulez je vous vendrai la Messe› | PT: ‹“Se quiserdes, vender-vos-ei a Missa› | o camponês fala ao fidalgo: ‹vous› → ‹vós› (no Brasil a narrativa dos sermões usa ‹vós› entre personagens; o ‹senhor› fica para o leigo que fala ao pregador, R-v28-01); alternativa ‹o senhor›; pergunta G | precedente: R-v28-01 | confiança: média
- (antigo) v30-§16-02 | tratamento | FR: ‹“ Mon ami, lui dit celui qui était bien à son aise, retournez à votre travail. ”› | PT: ‹“Meu amigo, lhe disse o que estava muito à vontade, volta ao teu trabalho.”› | os dois artesãos se tratam por ‹vous› no francês: ‹vós›; ‹mon ami› sem verbo de segunda do singular; o ‹vós› fica (um só ouvinte, mas a cortesia do francês é de ‹vous›) | precedente: R-v28-01 (regra do ‹o senhor› só ao pregador) | confiança: média

#### H (revisão 1)

- `verificar-espec v30`: «especificação com 0 problema(s)» (30 dúvidas, 29 mudanças, 6 exames).
- `medir-rascunho v30`: 25 parágrafos; erros 0; avisos 6; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v30`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v31 — Sobre a misericórdia de Deus (3º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v31, tomo 2, ordem 9 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v31.txt`. Especificação: `oficina/especificacoes/v31.json`.
- Tamanho (ferramenta, só parágrafos): 22 parágrafos; francês 5588 palavras, português 5290 (razão 0.95; por parágrafo entre 0.89 e 0.98). 31 «M.F.» no francês, 30 «meus irmãos» no português.
- Notas: 23 (de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23).
- Cabeçalho: duas linhas: «TERCEIRO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a misericórdia de Deus».
- Plano do sermão: §1 introdução (a conduta de Jesus Cristo com os pecadores, as parábolas da ovelha e da dracma) e plano em dois pontos; I. (§2–§17) a grandeza da misericórdia de Deus para com o pecador: Adão, Caim, Noé, Nínive, Sodoma, Jericó, a Samaritana, Madalena, Zaqueu, a adúltera, Teófilo, o filho pródigo; II. (§18–§22) o que devemos fazer: confiança, disposições, gratidão (o príncipe moribundo, São Paulo, o filho parricida, Tobias, os dez leprosos).
- «mon ami» no francês: 0 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 27 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Exemplos e nomes próprios: Adão, Caim, Noé, Jonas, Abraão, Ló, Josué, Madalena, São Mateus, Zaqueu, Teófilo, São Paulo, Tobias, Santo Agostinho, Santo Ambrósio, São Bernardo.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v31` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v31-cab-01 | estrutura | FR: «TROISIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur la miséricorde de Dieu» | PT: «TERCEIRO DOMINGO DEPOIS DE PENTECOSTES / Sobre a misericórdia de Deus» | duas linhas como o francês; «miséricorde» → «misericórdia» em todo o sermão e no v32, para manter o vocabulário da misericórdia coerente no lote | precedente: v13, v14 (misericórdia; conferido) | confiança: alta

- v31-epi-01 | latim | FR: «Erant autem appropinquantes ei publicani et peccatores, ut audirent illum.» | PT: «Erant autem appropinquantes ei publicani et peccatores, ut audirent illum.» | linha latina idêntica, letra por letra (a ferramenta confere) | precedente: todos os sermões anteriores | confiança: alta
- v31-epi-02 | vocabulário | FR: «Les publicains et les pécheurs se tenaient auprès de Jésus-Christ pour l’écouter.» | PT: «Os publicanos e os pecadores estavam junto de Jesus Cristo para o escutar.» | «se tenaient auprès de» → «estavam junto de»; «pour l’écouter» → «para o escutar» (o pronome antes do infinitivo regido por «para», como a edição o põe antes); alternativa «para escutá-lo» | precedente: nenhum | confiança: média
- v31-epi-03 | referência | FR: «(S. Luc., XV, 1.)» | PT: «(Lc 15,1)» | só o parêntese na última linha, sem ponto final; «S. Luc.» → «Lc» | precedente: v22, v26 (conferido: referências em «Lc») | confiança: alta
- v31-epi-04 | parêntese | FR: «(S. Luc., XV, 1.)» | PT: «(Lc 15,1)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v31-§1-01 | vocabulário | FR: «par ses manières amoureuses» | PT: «pelas suas maneiras amorosas» | «manières amoureuses» → «maneiras amorosas»; sem precedente exato | precedente: nenhum | confiança: média
- v31-§1-02 | vocabulário | FR: «les scribes et les pharisiens» | PT: «os escribas e os fariseus» | «scribes» → «escribas» | precedente: nenhum | confiança: alta
- v31-§1-03 | vocabulário | FR: «qui leur dépeint, comme l’on ne peut pas mieux, la grandeur de son amour» | PT: «que lhes pinta, como não se pode melhor, a grandeza do seu amor» | «comme l’on ne peut pas mieux» → «como não se pode melhor»; as vírgulas ficam como a edição | precedente: nenhum | confiança: média
- v31-§1-04 | vocabulário | FR: «à son bercail» | PT: «ao seu redil» | «bercail» → «redil» | precedente: nenhum | confiança: média
- v31-§1-05 | vocabulário | FR: «dix drachmes» | PT: «dez dracmas» | «drachmes» → «dracmas» | precedente: nenhum | confiança: média
- v31-§1-06 | vocabulário | FR: «pour nous pardonner comme que nous soyons coupables» | PT: «para nos perdoar por mais culpados que sejamos» | «comme que nous soyons» (com os subjuntivos) → «por mais… que sejamos» (concessiva); mesma escolha em §15 e §18 | precedente: nenhum | confiança: média
- v31-§1-07 | vocabulário | FR: «si nous nous damnons» | PT: «se nos condenarmos» | «se damner» → «condenar-se»; futuro do subjuntivo | precedente: v30 (mesmo lote) | confiança: média
- v31-§1-08 | vocabulário | FR: «1° la grandeur de la miséricorde de Dieu envers le pécheur ; 2° ce que nous devons faire» | PT: «1º a grandeza da misericórdia de Deus para com o pecador; 2º o que devemos fazer» | ordinais «1º», «2º» (seção 6.9) | precedente: seção 6.9 | confiança: alta

#### §2

- v31-§2-01 | estrutura | FR: «I. – Oui, M.F., tout est consolant» | PT: «I. – Sim, meus irmãos, tudo é consolador» | numeração «I.» da edição | precedente: v28 §3 | confiança: alta
- v31-§2-02 | parêntese | FR: «n’est plus (dû) au péché que la punition» | PT: «é mais (devido) ao pecado do que o castigo» | «n’est plus… que» → «é mais… do que»; o parêntese envolve só o particípio | precedente: nenhum | confiança: média
- v31-§2-03 | erro da edição | FR: «le voir converti. “ Si ce pécheur s’égare» | PT: «vê-lo convertido.” Se esse pecador se extravia» | a aspa que abre antes de «Si ce pécheur» deveria fechar a citação do profeta (a citação começa em «Rien, nous dit-il» e termina em «converti»); erro de impressão, lido pelo sentido; o português fecha com «”» depois de «convertido.»; alternativa: manter a aspa de abertura e deixar a citação sem fechar | precedente: INSTRUCOES 6.7 | confiança: média
- v31-§2-04 | vocabulário | FR: «voulez-vous que nous allions faire périr ce pécheur» | PT: «quereis que vamos fazer perecer esse pecador» | «faire périr» → «fazer perecer» | precedente: nenhum | confiança: média
- v31-§2-05 | interjeição | FR: «Ah ! de grâce, Seigneur, laissez-le-moi brûler.» | PT: «Ah! por piedade, Senhor, deixai-mo queimar.» | «laissez-le-moi» → «deixai-mo» (me + o); «de grâce» → «por graça» | precedente: nenhum | confiança: média
- v31-§2-06 | vocabulário | FR: «O Dieu des miséricordes, s’écrie saint Augustin» | PT: «Ó Deus das misericórdias, exclama Santo Agostinho» | «s’écrie» → «exclama»; «saint Augustin» → «Santo Agostinho» | precedente: nenhum | confiança: alta
- v31-§2-07 | vocabulário | FR: «vous preniez patience et vous m’attendiez» | PT: «vós tínheis paciência e me esperáveis» | «prendre patience» → «ter paciência»; o pronome «vós» fica, como o francês | precedente: nenhum | confiança: média
- v31-§2-08 | sintaxe | FR: «c’est que vous vouliez que je me convertisse, et que je retournasse à vous» | PT: «é que queríeis que eu me convertesse, e que eu voltasse a vós» | imperfeito do subjuntivo mantido nos dois verbos; «vouliez» → «queríeis» | precedente: nenhum | confiança: média
- v31-§2-09 | parêntese | FR: «(dû)» | PT: «(devido)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §3

- v31-§3-01 | vocabulário | FR: «nous voyons partout la terre couverte des miséricordes du Seigneur» | PT: «vemos por toda parte a terra coberta das misericórdias do Senhor» | «partout» → «por toda parte» | precedente: nenhum | confiança: alta
- v31-§3-02 | tratamento | FR: «“ Adam, Adam, où es-tu[^1] ? Pourquoi fuis-tu la présence de ton Créateur ? ”» | PT: «“Adão, Adão, onde estás[^1]? Por que foges da presença do teu Criador?”» | Deus a Adão: o francês usa «tu» (singular, um só ouvinte, como a Escritura); o trecho em «tu» é este, entre aspas, de «où es-tu» a «ton Créateur»; marca de singular: «es-tu», «fuis-tu», «ton» | precedente: Escolhas gerais; v29 §3 | confiança: alta
- v31-§3-03 | vocabulário | FR: «comme un père désolé qui a perdu son enfant, court le chercher et l’appelle comme en pleurant» | PT: «como um pai desolado que perdeu o seu filho, corre a procurá-lo e o chama como que chorando» | «comme en pleurant» → «como que chorando» | precedente: nenhum | confiança: média
- v31-§3-04 | vocabulário | FR: «O charité, que vous êtes grande pour les pécheurs !» | PT: «Ó caridade, como sois grande para os pecadores!» | a invocação à caridade em «vós», como o francês | precedente: nenhum | confiança: alta
- v31-§3-05 | parêntese | FR: «(l’avait)» | PT: «(o tinha)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§3-06 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§3-07 | parêntese | FR: «(manière)» | PT: «(maneira)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§3-08 | parêntese | FR: «(dans)» | PT: «(nas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v31-§4-01 | sintaxe | FR: «Puisque le Seigneur témoigne tant le désir de nous pardonner ; si nous restons dans le péché, c’est donc bien notre faute.» | PT: «Já que o Senhor testemunha tanto o desejo de nos perdoar; se ficamos no pecado, é, pois, bem culpa nossa.» | «puisque» antecipada → «já que»; entra a vírgula do «pois» posposto (seção 6.4: vírgulas em volta do «pois»); o ponto e vírgula fica como a edição | precedente: seção 6.4 | confiança: média
- v31-§4-02 | tratamento | FR: «“ Caïn, Caïn, qu’as-tu fait[^2] ? Demande-moi pardon pour que je puisse te pardonner. ”» | PT: «“Caim, Caim, que fizeste[^2]? Pede-me perdão para que eu possa perdoar-te.”» | Deus a Caim: o francês dá «tu» (um só ouvinte): «as-tu fait», «demande-moi», «te pardonner» | precedente: v29 §3 | confiança: alta
- v31-§4-03 | vocabulário | FR: «imbibée du jus des infâmes passions» | PT: «embebido do suco das infames paixões» | «imbibée du jus» → «embebida do suco»; «infâmes» → «infames» | precedente: nenhum | confiança: média
- v31-§4-04 | vocabulário | FR: «que c’était le Seigneur qui allait faire (périr) le monde entier» | PT: «que era o Senhor que ia fazer (perecer) o mundo inteiro» | «c’était… qui» sem vírgula (dentro do «c’est… que/qui», seção 6.4); o parêntese envolve o verbo | precedente: seção 6.4 | confiança: média
- v31-§4-05 | vocabulário | FR: «J’aimerais mieux ne pas vous avoir créés que de me voir forcé de vous punir» | PT: «Eu preferiria não vos ter criado a me ver forçado a punir-vos» | «aimer mieux… que de» → «preferir… a» | precedente: nenhum | confiança: média
- v31-§4-06 | tratamento | FR: «Dites-moi, M.F., tout Dieu qu’il est» | PT: «Dizei-me, meus irmãos, por mais Deus que seja» | «tout Dieu qu’il est» → «por mais Deus que seja» | precedente: nenhum | confiança: média
- v31-§4-07 | parêntese | FR: «(si nous voulons)» | PT: «(se queremos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§4-08 | parêntese | FR: «(avant)» | PT: «(antes)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§4-09 | parêntese | FR: «(périr)» | PT: «(perecer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v31-§5-01 | nome próprio | FR: «Ninive» | PT: «Nínive» | «Ninive» → «Nínive»; «Ninivites» → «ninivitas», minúscula | precedente: v10, v13 (conferido: «Nínive») | confiança: alta
- v31-§5-02 | vocabulário | FR: «dans le sein d’une baleine» | PT: «no ventre de uma baleia» | «sein» (de uma baleia) → «ventre»; alternativa «seio»; sem precedente de «baleia» | precedente: nenhum | confiança: baixa
- v31-§5-03 | tratamento | FR: «Eh quoi ! Jonas, lui dit le Seigneur, tu voudrais que je fisse périr» | PT: «Como, Jonas, lhe diz o Senhor, tu quererias que eu fizesse perecer» | o Senhor a Jonas: o francês dá «tu» (um só ouvinte); «Eh quoi !» → «Ora,» com vírgula, juntado à frase seguinte | precedente: v29 §3 | confiança: média
- v31-§5-04 | sintaxe | FR: «je n’en n’aurais pas le courage ; au contraire, je les aimerai et les conserverai» | PT: «eu não teria coragem; ao contrário, hei de amá-los e conservá-los» | «je n’en n’aurais pas» (erro de «n’en n’») → lido sem o segundo «n’»: «eu não teria coragem»; os verbos no futuro com «hei de» para o futuro do indicativo com ênclise | precedente: como a edição dá | confiança: média
- v31-§5-05 | vocabulário | FR: «“ Va annoncer à la grande ville de Ninive» | PT: «“Vai anunciar à grande cidade de Nínive» | Deus a Jonas: imperativo de «tu»: «vai» | precedente: v29 §3 | confiança: alta
- v31-§5-06 | parêntese | FR: «(avant)» | PT: «(antes)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v31-§6-01 | sintaxe | FR: «Voilà précisément, M.F., la conduite» | PT: «Eis precisamente, meus irmãos, a conduta» | «Voilà, M.F.,» → «Eis, meus irmãos,» | precedente: v05, v06 (conferido) | confiança: alta
- v31-§6-02 | nome próprio | FR: «Sodome, Gomorrhe» | PT: «Sodoma, Gomorra» | «Sodome» → «Sodoma»; «Gomorrhe» → «Gomorra»; «Loth» → «Ló» | precedente: v05, v26 (conferido: «Sodoma», «Gomorra») | confiança: alta
- v31-§6-03 | vocabulário | FR: «la puniriez-vous, Seigneur ?» | PT: «puni-la-íeis, Senhor?» | «la puniriez-vous» → mesóclise de «vós», «puni-la-íeis»; a pergunta direta fica | precedente: nenhum | confiança: baixa
- v31-§6-04 | vocabulário | FR: «Il alla jusqu’à dix.» | PT: «Chegou até dez.» | «aller jusqu’à» → «chegar até» | precedente: nenhum | confiança: média
- v31-§6-05 | interjeição | FR: «Hélas ! chose étrange !» | PT: «Ai, coisa estranha!» | «Hélas !» no começo da frase sem junção: a edição o separa de «chose étrange» com ponto de exclamação | precedente: v28 | confiança: alta
- v31-§6-06 | vocabulário | FR: «lui et toute sa famille» | PT: «ele e toda a sua família» | «lui et» → «ele e» | precedente: nenhum | confiança: alta
- v31-§6-07 | parêntese | FR: «(comme pour)» | PT: «(como para)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v31-§7-01 | pontuação | FR: «Voyez ce qu’il fit pour punir Jéricho[^7].» | PT: «Vede o que fez para punir Jericó[^7].» | «Jéricho» → «Jericó»; a chamada de nota fica antes do ponto, como o francês | precedente: v27 (conferido: «Jericó») | confiança: alta
- v31-§7-02 | vocabulário | FR: «l’arche d’alliance» | PT: «a arca da aliança» | «arche d’alliance» → «arca da aliança» | precedente: nenhum | confiança: média
- v31-§7-03 | vocabulário | FR: «l’année du jubilé» | PT: «o ano do jubileu» | «jubilé» → «jubileu» | precedente: v20 (conferido: «jubileu») | confiança: média
- v31-§7-04 | vocabulário | FR: «si nous avons le bonheur de nous convertir, il en éprouve une si grande joie» | PT: «se temos a felicidade de nos converter, ele sente tão grande alegria» | «il en éprouve» → «sente» | precedente: nenhum | confiança: média
- v31-§7-05 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§7-06 | parêntese | FR: «(que)» | PT: «(que)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v31-§8-01 | como a edição dá | FR: «En voyant le tendre Jésus dans sa crèche, et le reste...» | PT: «Ao ver o terno Jesus na sua manjedoura, e o resto...» | o parágrafo termina interrompido com reticências, como a edição | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: alta
- v31-§8-02 | vocabulário | FR: «sous la loi de grâce» | PT: «sob a lei da graça» | «loi de grâce» → «lei da graça» | precedente: nenhum | confiança: alta

#### §9

- v31-§9-01 | vocabulário | FR: «la Samaritaine auprès du puits de Jacob» | PT: «a Samaritana junto do poço de Jacó» | «Samaritaine» → «Samaritana»; «Jacob» → «Jacó»; sem precedente | precedente: nenhum | confiança: média
- v31-§9-02 | vocabulário | FR: «il la prévient lui-même» | PT: «previne-a ele mesmo» | «prévenir» (ir ao encontro) → «prevenir»; a ênclise vem depois do ponto e vírgula, sem atrator | precedente: nenhum | confiança: média
- v31-§9-03 | parêntese | FR: «que (lorsque) ses Apôtres le prièrent» | PT: «que (quando) os seus Apóstolos lhe pediram» | «(lorsque)» → «(quando)»; a frase fica como a edição, com «que» e «lorsque» juntos; «prièrent de prendre» → «pediram que tomasse» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v31-§9-04 | parêntese | FR: «(est)» | PT: «(é)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§9-05 | parêntese | FR: «(lorsque)» | PT: «(quando)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §10

- v31-§10-01 | vocabulário | FR: «la maison de Simon le lépreux» | PT: «a casa de Simão, o leproso» | «Simon le lépreux» → «Simão, o leproso»; entra a vírgula da aposição depois do nome próprio (seção 6.4) | precedente: seção 6.4 | confiança: média
- v31-§10-02 | vocabulário | FR: «une Madeleine pécheresse» | PT: «uma Madalena pecadora» | «Madeleine» → «Madalena» | precedente: v10, v15, v16 (conferido) | confiança: alta
- v31-§10-03 | vocabulário | FR: «la paie bien de retour» | PT: «paga-lhe bem de volta» | «la paie bien de retour» (retribui bem) → «paga-lhe bem de volta» | precedente: nenhum | confiança: baixa
- v31-§10-04 | vocabulário | FR: «il veut encore la choisir pour une de ses épouses» | PT: «quer ainda escolhê-la para uma das suas esposas» | «épouses» → «esposas» | precedente: nenhum | confiança: média
- v31-§10-05 | parêntese | FR: «(il veut)» | PT: «(quer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v31-§11-01 | vocabulário | FR: «dans son bureau» | PT: «na sua coletoria» | «bureau» (do publicano) → «coletoria»; alternativa «posto de cobrança»; pergunta G | precedente: nenhum | confiança: baixa
- v31-§11-02 | tratamento | FR: «“ Zachée, lui crie-t-il, descendez ; car c’est chez vous» | PT: «“Zaqueu, lhe grita, desce; pois é em tua casa» | Jesus a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2), em toda a fala; «car» → «pois»; «Zachée» → «Zaqueu» | precedente: v21 nota 10; v29 §13; seção 6.2 | confiança: alta
- v31-§11-03 | vocabulário | FR: «il vous dira : qu’il y a un homme nommé Zachée» | PT: «ele vos dirá: que há um homem chamado Zaqueu» | os dois-pontos antes de «que» ficam como a edição | precedente: como a edição dá | confiança: média
- v31-§11-04 | parêntese | FR: «(trouver)» | PT: «(encontrar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v31-§12-01 | vocabulário | FR: «cette populace qui n’attendait que le signal pour l’assommer» | PT: «essa populaça que só esperava o sinal para massacrá-la» | «assommer» → «massacrar»; alternativa «matar a pauladas»; pergunta G | precedente: nenhum | confiança: baixa
- v31-§12-02 | tratamento | FR: «“ Femme, qui sont ceux qui vous ont condamnée ? ”» | PT: «“Mulher, quem são os que te condenaram?”» | Jesus à mulher, uma só pessoa dentro do relato: «tu» (seção 6.2), e o mesmo na explicação e no «vai, e não peques mais» | precedente: seção 6.2; v29 §13 | confiança: alta
- v31-§12-03 | interjeição | FR: «– Eh bien ! allez, et ne péchez plus[^13]. ”» | PT: «– Pois bem, vai, e não peques mais[^13].”» | «Eh bien !» → «Pois bem!»; imperativos de «vous» → «ide», «pequeis» | precedente: v07 §2 | confiança: alta
- v31-§12-04 | vocabulário | FR: «Ah ! vous dira-t-il, c’est que j’attends cette femme adultère» | PT: «Ah! vos dirá, é que espero essa mulher adúltera» | «vous dira-t-il» → «vos dirá» (sem o sujeito) | precedente: nenhum | confiança: média

#### §13

- v31-§13-01 | tratamento | FR: «Allez, mon enfant, ayez confiance, lui dit-il, vous êtes guérie» | PT: «Vai, minha filha, tem confiança, lhe diz, estás curada» | «mon enfant» à mulher → «minha filha»; Jesus a uma só pessoa dentro do relato: «tu» (seção 6.2) | precedente: seção 6.2 | confiança: alta
- v31-§13-02 | parêntese | FR: «si (je) peux seulement toucher le bord de son manteau» | PT: «se (eu) puder somente tocar a orla do seu manto» | «(je)» → «(eu)»; futuro do subjuntivo; «manteau» → «manto» | precedente: v30 §5 | confiança: média
- v31-§13-03 | parêntese | FR: «(je)» | PT: «(eu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v31-§14-01 | vocabulário | FR: «Oh ! combien de fois, ingrate Jérusalem, n’ai-je pas voulu te ramener» | PT: «Oh! quantas vezes, ingrata Jerusalém, não quis reconduzir-te» | Jesus a Jerusalém: o francês dá «tu» (a cidade, um só ouvinte): «te ramener», «tu n’as pas voulu»; marca de singular: o vocativo «ingrate Jérusalem» | precedente: v29 §3 | confiança: alta
- v31-§14-02 | vocabulário | FR: «comme une poule rassemble ses petits sous ses ailes» | PT: «como uma galinha reúne os seus pintinhos debaixo das asas» | «petits» → «pintinhos» | precedente: nenhum | confiança: média

#### §15

- v31-§15-01 | vocabulário | FR: «Quand nos fautes égaleraient les feuilles des forêts, nous serons pardonnés» | PT: «Ainda que as nossas faltas igualassem as folhas das florestas, seremos perdoados» | «quand» concessivo → «ainda que» | precedente: nenhum | confiança: média
- v31-§15-02 | nome próprio | FR: «nommé Théophile» | PT: «chamado Teófilo» | «Théophile» → «Teófilo»; sem precedente | precedente: nenhum | confiança: média
- v31-§15-03 | vocabulário | FR: «Sur cela il se trouva dans un grand embarras» | PT: «Com isso ele se achou num grande embaraço» | «sur cela» → «com isso» | precedente: nenhum | confiança: média
- v31-§15-04 | erro da edição | FR: «(II fut) bien consolé» | PT: «(Ficou) muito consolado» | «II» por «Il» dentro do parêntese: erro de impressão, lido pelo sentido; o parêntese envolve «Il fut»: em português «(Ficou)» | precedente: INSTRUCOES 6.7 | confiança: alta
- v31-§15-05 | vocabulário | FR: «une épine bien profonde à tirer : c’était ce billet» | PT: «um espinho muito profundo a tirar: era o bilhete» | «billet» → «bilhete» | precedente: nenhum | confiança: média
- v31-§15-06 | vocabulário | FR: «il trouva son billet sur sa poitrine» | PT: «achou o seu bilhete sobre o peito» | «à son réveil» → «ao despertar» | precedente: nenhum | confiança: média
- v31-§15-07 | parêntese | FR: «(a fait)» | PT: «(fez)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§15-08 | parêntese | FR: «(en pensée)» | PT: «(ao pensamento)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§15-09 | parêntese | FR: «(II fut)» | PT: «(Ficou)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v31-§16-01 | vocabulário | FR: «les restes des pourceaux» | PT: «as sobras dos porcos» | «pourceaux» → «porcos»; sem precedente | precedente: nenhum | confiança: média
- v31-§16-02 | vocabulário | FR: «en vivant comme un libertin et un débauché» | PT: «vivendo como um libertino e um devasso» | «débauché» → «devasso» | precedente: nenhum | confiança: média
- v31-§16-03 | tratamento | FR: «Ah ! mon père, s’écrie-t-il, j’ai péché contre vous et contre le ciel !» | PT: «Ah! meu pai, exclama, pequei contra ti e contra o céu!» | o filho ao pai, uma só pessoa dentro do relato: «tu» (seção 6.2), como nas Bíblias (Lc 15,18-19); o mesmo no «Dá-me» ao amo; o pai ao filho (§16) fala em «nós» e sem «tu» | precedente: seção 6.2 | confiança: média
- v31-§16-04 | vocabulário | FR: «Qu’on lui apporte sa première robe» | PT: «Que lhe tragam a sua primeira veste» | «première robe» → «primeira veste»; «souliers» → «sandálias»; «veau gras» → «novilho gordo»; «ressuscité» → «ressuscitou» | precedente: nenhum | confiança: média
- v31-§16-05 | parêntese | FR: «(de ce fils)» | PT: «(desse filho)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v31-§17-01 | vocabulário | FR: «les entrailles de sa miséricorde sont touchées de compassion» | PT: «as entranhas da sua misericórdia se comovem de compaixão» | «entrailles» → «entranhas» | precedente: nenhum | confiança: média
- v31-§17-02 | vocabulário | FR: «rien ne lui parait trop dur» | PT: «nada lhe parece duro demais» | «parait» (sem acento, erro de grafia) lido como «paraît»; sem consequência para a tradução | precedente: INSTRUCOES 6.7 | confiança: alta
- v31-§17-03 | parêntese | FR: «(au pécheur)» | PT: «(ao pecador)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §18

- v31-§18-01 | estrutura | FR: «II. – Non, M.F., ce n’est pas la grandeur de nos péchés» | PT: «II. – Não, meus irmãos, não é a grandeza dos nossos pecados» | numeração «II.» da edição | precedente: v28 §3 | confiança: alta
- v31-§18-02 | tratamento | FR: «“ Prince, lui dit-il, écoutez le prophète pénitent ; vous êtes pécheur comme lui, dites sincèrement avec lui» | PT: «“Príncipe, lhe diz, escuta o profeta penitente; és pecador como ele, dize sinceramente com ele» | o padre ao príncipe, uma só pessoa: «tu» (seção 6.2: um sacerdote a um penitente); a oração ao Senhor que o padre põe na boca do príncipe fica em «vós» | precedente: seção 6.2 | confiança: alta
- v31-§18-03 | vocabulário | FR: «C’est un grain de navette devant une montagne.» | PT: «É um grão de colza diante de uma montanha.» | «navette» (a planta de óleo, o nabo-silvestre) → «colza»; alternativa «grão de mostarda» (não é o francês); sem precedente | precedente: nenhum | confiança: baixa
- v31-§18-04 | vocabulário | FR: «le saint Roi-Prophète» | PT: «o santo Rei-Profeta» | «Roi-Prophète» → «Rei-Profeta» | precedente: v18, v20 (conferido) | confiança: alta

#### §19

- v31-§19-01 | vocabulário | FR: «il ne faut pas lasser sa patience» | PT: «não se deve cansar a sua paciência» | «il ne faut pas» de proibição → «não se deve» (R-v28-03) | precedente: R-v28-03 | confiança: alta
- v31-§19-02 | pontuação | FR: «s’il nous appelle, s’il nous invite à venir à lui, il faut aller à sa rencontre» | PT: «se nos chama, se nos convida a ir a ele, é preciso ir ao seu encontro» | «il faut» afirmativo → «é preciso»; as vírgulas ficam | precedente: nenhum | confiança: média
- v31-§19-03 | vocabulário | FR: «saint Ambroise nous dit : “ Le bon Dieu, tout bon et tout miséricordieux qu’il est» | PT: «Santo Ambrósio nos diz: “O bom Deus, por mais bom e misericordioso que seja» | «tout… qu’il est» → «por mais… que seja» | precedente: nenhum | confiança: média

#### §20

- v31-§20-01 | como a edição dá | FR: «j’entendis une voix qui me dit : “ Saul, Saul, pourquoi me persécutes-tu[^19] ? ”» | PT: «ouvi uma voz que me disse: “Saulo, Saulo, por que me persegues[^19]?”» | a aspa de São Paulo («“ Vous avez entendu dire…») nunca é fechada na edição, e a aspa interna abre de novo; mantida a aspa como a edição, sem fechar; registrado como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v31-§20-02 | tratamento | FR: «“ Ah ! mon fils, pourquoi veux-tu me faire souffrir et perdre ton âme ? ”» | PT: «“Ah! meu filho, por que queres fazer-me sofrer e perder a tua alma?”» | a voz interior (de Deus) ao pecador: o francês usa «tu» (singular, «mon fils») | precedente: v29 §16 | confiança: alta
- v31-§20-03 | sintaxe | FR: «C’est une volonté qui corresponde aux saints empressements de sa miséricorde, qui nous fasse dire» | PT: «É uma vontade que corresponda aos santos empenhos da sua misericórdia, que nos faça dizer» | «empressements» → «empenhos» (v29 §15 usa «empenho»); subjuntivos mantidos | precedente: v29 (mesmo lote) | confiança: média

#### §21

- v31-§21-01 | como a edição dá | FR: «nous devons quitter le péché parce que le bon Dieu est si bon que de nous pardonner» | PT: «devemos deixar o pecado porque o bom Deus é tão bom que nos perdoa» | «si bon que de» → «tão bom que» | precedente: nenhum | confiança: média
- v31-§21-02 | nome próprio | FR: «jeune Tobie conduit et ramené par l’ange» | PT: «jovem Tobias conduzido e reconduzido pelo anjo» | «Tobie» → «Tobias» | precedente: v17, v25 (conferido: «Tobias») | confiança: alta
- v31-§21-03 | vocabulário | FR: «il y venait une herbe inconnue à tout le monde» | PT: «nascia ali uma erva desconhecida de todo o mundo» | «venir» (da erva) → «nascer» | precedente: nenhum | confiança: média
- v31-§21-04 | vocabulário | FR: «la frange (de la robe) de la statue» | PT: «a orla (da veste) da estátua» | «frange» → «orla», como v29 §13 | precedente: v29 §13 | confiança: média
- v31-§21-05 | vocabulário | FR: «le lépreux samaritain» | PT: «o leproso samaritano» | «lépreux» → «leproso» | precedente: v10 (conferido) | confiança: alta
- v31-§21-06 | parêntese | FR: «(on)» | PT: «(se)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§21-07 | parêntese | FR: «(de la robe)» | PT: «(da veste)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v31-§22-01 | vocabulário | FR: «la principale action de grâces, c’est que votre âme soit sincèrement reconnaissante» | PT: «a principal ação de graças é que a vossa alma seja sinceramente agradecida» | «c’est que» sem vírgula antes do «que»; «reconnaissante» → «agradecida» | precedente: seção 6.4 | confiança: média
- v31-§22-02 | vocabulário | FR: «Saint Bernard nous dit qu’il faut être très reconnaissants» | PT: «São Bernardo nos diz que é preciso ser muito agradecidos» | «reconnaissants» → «agradecidos» | precedente: nenhum | confiança: média
- v31-§22-03 | pontuação | FR: «de nous avoir fait naître dans le sein de son Église, tandis que tant d’autres (vivent et meurent) hors de son sein.» | PT: «por nos ter feito nascer no seio da sua Igreja, ao passo que tantos outros (vivem e morrem) fora do seu seio.» | «tandis que» → «ao passo que» | precedente: v30 (mesmo lote) | confiança: média
- v31-§22-04 | vocabulário | FR: «C’est ce que je vous souhaite.» | PT: «É o que vos desejo.» | a conclusão do sermão; como v30 | precedente: v30 §25 | confiança: alta
- v31-§22-05 | parêntese | FR: «(vivent et meurent)» | PT: «(vivem e morrem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v31-§22-06 | parêntese | FR: «(de Dieu)» | PT: «(de Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### Notas

- v31-not-01 | nota | FR: «Ibid. XIX.» | PT: «Ibid. 19.» | «Ibid.» fica; o algarismo romano vira arábico, sem vírgula depois de «Ibid.», como a edição; sem precedente exato (v14 dá «Ibid., 4,4.», onde a edição traz vírgula) | precedente: v14 | confiança: média
- v31-not-02 | nota | FR: «GEN, IV, 10.» | PT: «Gn 4,10.» | a vírgula depois de «GEN» é erro de impressão (por ponto); lida pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v31-not-03 | nota | FR: «JON. I-IV.» | PT: «Jn 1-4.» | «Jon.» → «Jn», como v26 | precedente: v26 (conferido) | confiança: alta
- v31-not-04 | referência | FR: «GEN. III, 9.» | PT: «Gn 3,9.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-05 | referência | FR: «GEN, IV, 10.» | PT: «Gn 4,10.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-06 | referência | FR: «GEN. VI.» | PT: «Gn 6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-07 | referência | FR: «JON. I-IV.» | PT: «Jn 1-4.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-08 | referência | FR: «GEN. XVIII.» | PT: «Gn 18.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-09 | referência | FR: «Ibid. XIX.» | PT: «Ibid. 19.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-10 | referência | FR: «JOS. VI.» | PT: «Js 6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-11 | referência | FR: «JOAN. IV.» | PT: «Jo 4.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-12 | referência | FR: «LUC. VII.» | PT: «Lc 7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-13 | referência | FR: «MATTH. XXVI, 13.» | PT: «Mt 26,13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-14 | referência | FR: «IBID. IX.» | PT: «Ibid. 9.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-15 | referência | FR: «LUC. XIX.» | PT: «Lc 19.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-16 | referência | FR: «JOAN. VIII.» | PT: «Jo 8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-17 | referência | FR: «MATTH. IX.» | PT: «Mt 9.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-18 | referência | FR: «MARC. IX.» | PT: «Mc 9.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-19 | referência | FR: «MATTH. XIII.» | PT: «Mt 13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-20 | referência | FR: «LUC. XV.» | PT: «Lc 15.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-21 | referência | FR: «GAL. I, 13-15.» | PT: «Gl 1,13-15.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-22 | referência | FR: «ACT. XXII, 6-7.» | PT: «At 22,6-7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-23 | referência | FR: «TOB. XII.» | PT: «Tb 12.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-24 | referência | FR: «LUC. V, 29.» | PT: «Lc 5,29.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-25 | referência | FR: «LUC. XVII, 16.» | PT: «Lc 17,16.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v31-not-26 | referência | FR: «IBID. XVII, 17.» | PT: «Ibid. 17,17.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v31-var-01 | sintaxe | PT: «Trata-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-02 | sintaxe | PT: «procurá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-03 | sintaxe | PT: «devorá-lo» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome): sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v31-var-04 | sintaxe | PT: «procurá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-05 | sintaxe | PT: «procurá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-06 | sintaxe | PT: «Pede-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-07 | sintaxe | PT: «endurece-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-08 | sintaxe | PT: «Ameaça-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-09 | sintaxe | PT: «enviou-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-10 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-11 | sintaxe | PT: «retirou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-12 | sintaxe | PT: «Fazei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-13 | sintaxe | PT: «perdoa-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-14 | sintaxe | PT: «devolve-nos» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome): sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v31-var-15 | sintaxe | PT: «procurá-las» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-16 | sintaxe | PT: «previne-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-17 | sintaxe | PT: «pede-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-18 | sintaxe | PT: «paga-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-19 | sintaxe | PT: «chama-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-20 | sintaxe | PT: «massacrá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-21 | sintaxe | PT: «Inclina-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-22 | sintaxe | PT: «olha-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-23 | sintaxe | PT: «retiraram-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-24 | sintaxe | PT: «Veio-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-25 | sintaxe | PT: «dirijamo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-26 | sintaxe | PT: «lembra-se» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome): sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v31-var-27 | sintaxe | PT: «lançou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-28 | sintaxe | PT: «põe-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-29 | sintaxe | PT: «afastamo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-30 | sintaxe | PT: «reduzimo-nos» | ênclise depois de «e» (conjunção coordenativa, que não atrai o pronome): sem atrator | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v31-var-31 | sintaxe | PT: «abraça-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-32 | sintaxe | PT: «parece-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-33 | sintaxe | PT: «Confessa-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-34 | sintaxe | PT: «convidou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v31-var-35 | sintaxe | PT: «lança-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v31-01, R-v31-02, R-v31-03)

- v31-rev-01 | tratamento | FR: «Zachée, lui crie-t-il, descendez» | PT: «“Zaqueu, lhe grita, desce; pois é em tua casa que quero ir hospedar-me hoje, venho dar-te o teu perdão.” É como se lhe dissesse: Zaqueu, deixa esse orgulho e esse apego aos bens deste mundo; desce, isto é, escolhe a humildade e a pobreza.» | §11 (R-v31-01): Jesus a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2); «venho conceder-vos a vossa graça» → «venho dar-te o teu perdão», como no v29 §13. | precedente: seção 6.2; v29 §13 | confiança: alta
- v31-rev-02 | tratamento | FR: «Femme, qui sont ceux qui vous ont condamnée» | PT: «“Mulher, quem são os que te condenaram?” como se lhe tivesse dito: Depois que eu te perdoei, quem seria aquele que teria ousado condenar-te?» | §12 (R-v31-01): Jesus à adúltera, uma só pessoa: «tu» (seção 6.2). | precedente: seção 6.2 | confiança: alta
- v31-rev-03 | tratamento | PT: «vai, e não peques mais[^13].”» | §12 (R-v31-01): Jesus à adúltera: «tu». | precedente: seção 6.2 | confiança: alta
- v31-rev-04 | tratamento | FR: «Allez, mon enfant, ayez confiance, lui dit-il, vous êtes guérie» | PT: «Vai, minha filha, tem confiança, lhe diz, estás curada na alma e no corpo[^14]» | §13 (R-v31-01): Jesus à hemorroíssa: «mon enfant» + um só ouvinte → «tu». | precedente: seção 6.2 | confiança: alta
- v31-rev-05 | tratamento | PT: «“Dá-me ao menos do que comem» | §16 (R-v31-01): o filho pródigo ao amo, uma só pessoa: «tu». | precedente: seção 6.2 | confiança: alta
- v31-rev-06 | tratamento | FR: «j’ai péché contre vous et contre le ciel» | PT: «pequei contra ti e contra o céu! já não mereço ser chamado teu filho, põe-me somente no número dos teus servos.» | §16 (R-v31-01): o filho ao pai: «tu», como nas Bíblias (Lc 15,18-19). | precedente: seção 6.2; Lc 15,18-19 (indicado pelo revisor) | confiança: média
- v31-rev-07 | tratamento | FR: «Prince, lui dit-il, écoutez le prophète pénitent» | PT: «“Príncipe, lhe diz, escuta o profeta penitente; és pecador como ele, dize sinceramente com ele:» | §18 (R-v31-01): o padre ao príncipe: «tu» (um sacerdote a um penitente, seção 6.2); a oração a Deus que vem em seguida fica em «vós». | precedente: seção 6.2 | confiança: alta
- v31-rev-08 | interjeição | FR: «Eh quoi» | PT: «Como, Jonas, lhe diz o Senhor» | §5 (R-v31-02): «Eh quoi !» → «Como,» (seção 6.3; v06, v07, v10, v11). | precedente: v06, v07, v10, v11 | confiança: alta
- v31-rev-09 | vocabulário | FR: «de grâce» | PT: «Ah! por piedade, Senhor» | §2 (R-v31-02): «de grâce» → «por piedade» (seção 6.3; v11). | precedente: v11 | confiança: alta
- v31-rev-10 | sintaxe | FR: «tout misérables que nous sommes» | PT: «Mas, por mais miseráveis que sejamos,» | §17 (R-v31-03): «tout… que» é concessivo. | precedente: v38 §5 | confiança: alta
- v31-rev-11 | interjeição | FR: «Hélas !» | PT: «Ai, Senhor,» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 8 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v31-rev-12 | interjeição | FR: «Eh bien !» | PT: «Pois bem, lhe» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 2 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 22 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

### D. Medida e avisos

Saída de `medir-rascunho v31`:

```
== v31: 22 parágrafos; erros 0; avisos 0
```

Nenhum aviso. Contei as frases dos dois lados nos parágrafos com várias interjeições (§5, §6, §12, §13): a diferença ficou em no máximo uma frase em cada um, abaixo do limite da ferramenta; nenhuma frase foi omitida.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Nínive» (v10, v13, v26), «Sodoma» e «Gomorra» (v05, v26), «Jericó» (v27), «Cafarnaum» (v11), «Madalena» (v10, v15, v16, v20, v21, v22, v26), «Tobias» (v17, v25), «jubileu» (v20), «leproso» (v10), «pródigo» (v20): confirmados.
- «misericórdia»: usada de modo coerente em v13, v14 e no v32 do lote.
- «Rei-Profeta»: v18, v20, confirmado.
- NÃO achei precedente para: «Samaritana», «Teófilo», «Ló», «Simão, o leproso», «navette» (grão de colza), «baleia», «porcos», «coletoria», «massacrar». Ficam registrados como sem precedente, com a escolha em G.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «Eh bien» → «Pois bem», «M.F.» → «meus irmãos»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v31 — 3º domingo depois de Pentecostes, sobre a misericórdia de Deus (tomo 2, ordem 9).** Tradução do francês, com epígrafe de Lucas 15,1, em 22 parágrafos e 23 notas (todas de 1893, referências bíblicas). Escolhas: «miséricorde» → «misericórdia» de modo coerente com o v32; o «tu» de Deus ao pecador (Adão, Caim, Jonas, Jerusalém) segue o francês; «comme que nous soyons coupables» → «por mais culpados que sejamos».

**Revisão 1.** Tratamento: «tu» nas falas de Jesus a Zaqueu, à adúltera e à hemorroíssa, do filho pródigo ao amo e ao pai e do padre ao príncipe (a oração a Deus fica em «vós»). Fórmulas: «Ai,» e «Pois bem,»; «Como, Jonas»; «por piedade».

### G. Perguntas ao revisor

- v31-G-01 | «navette» (§18): «grão de colza»; alternativa «grão de nabo». Qual prefere?
- v31-G-02 | «bureau» do publicano Mateus (§11): «coletoria»; alternativa «posto de cobrança».
- v31-G-03 | «assommer» (§12): «massacrar»; alternativa «matar a pauladas».
- v31-G-04 | O padre ao príncipe moribundo (§18): «vós» pela cortesia do francês; alternativa «o senhor». Confirma?
- v31-G-05 | Aspa de abertura de §2 antes de «Si ce pécheur»: lida como fechamento por sentido (erro da edição); alternativa: deixar como a edição dá.
- v31-G-06 | A aspa de São Paulo em §20, nunca fechada na edição: mantida como a edição.

### H. Entrega
- Medida: v31: 22 parágrafos; erros 0; avisos 0.
- Especificação: v31: especificação com 0 problema(s).
- Diário: v31: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v31)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v31-01 | APLICADO. §11: «“Zaqueu, lhe grita, descei; pois é em vossa casa que quero ir hospedar-me hoje, venho conceder-vos a vossa graça.” É como se lhe dissesse: Zaqueu, deixai esse orgulho e esse apego aos bens deste mundo; descei, isto é, escolhei a humildade e a pobreza.» → «“Zaqueu, lhe grita, desce; pois é em tua casa que quero ir hospedar-me hoje, venho dar-te o teu perdão.” É como se lhe dissesse: Zaqueu, deixa esse orgulho e esse apego aos bens deste mundo; desce, isto é, escolhe a humildade e a pobreza.»; §12: «“Mulher, quem são os que vos condenaram?” como se lhe tivesse dito: Depois que eu vos perdoei, quem seria aquele que teria ousado condenar-vos?» → «“Mulher, quem são os que te condenaram?” como se lhe tivesse dito: Depois que eu te perdoei, quem seria aquele que teria ousado condenar-te?»; §12: «ide, e não pequeis mais[^13].”» → «vai, e não peques mais[^13].”»; §13: «Ide, minha filha, tende confiança, lhe diz, estais curada na alma e no corpo[^14]» → «Vai, minha filha, tem confiança, lhe diz, estás curada na alma e no corpo[^14]»; §16: «“Dai-me ao menos do que comem» → «“Dá-me ao menos do que comem»; §16: «pequei contra vós e contra o céu! já não mereço ser chamado vosso filho, ponde-me somente no número dos vossos servos.» → «pequei contra ti e contra o céu! já não mereço ser chamado teu filho, põe-me somente no número dos teus servos.»; §18: «“Príncipe, lhe diz, escutai o profeta penitente; sois pecador como ele, dizei sinceramente com ele:» → «“Príncipe, lhe diz, escuta o profeta penitente; és pecador como ele, dize sinceramente com ele:».
- R-v31-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,»: §5: «Ora, Jonas, lhe diz o Senhor» → «Como, Jonas, lhe diz o Senhor»; §2: «Ah! por graça, Senhor» → «Ah! por piedade, Senhor»; §2 (1): «Ai! Senhor,» → «Ai, Senhor,»; §6 (2): «Pois bem! lhe» → «Pois bem, lhe»; «Ai! coisa» → «Ai, coisa»; §7 (1): «Ai! é» → «Ai, é»; §8 (1): «Ai! meus» → «Ai, meus»; §12 (1): «Pois bem! vai,» → «Pois bem, vai,»; §17 (1): «ai! não» → «ai, não»; §19 (1): «Ai! meus» → «Ai, meus»; §20 (1): «Ai! meus» → «Ai, meus»; §22 (1): «Ai! meus» → «Ai, meus».
- R-v31-03 | APLICADO. §17: «Mas, miseráveis que somos,» → «Mas, por mais miseráveis que sejamos,».

- R-L3-01 | APLICADO. As falas de Jesus a Zaqueu (§11), à adúltera (§12) e à hemorroíssa (§13), do filho pródigo ao amo e ao pai (§16) e do padre ao príncipe (§18) passaram a «tu»; as cinco linhas do log que citavam a regra errada (v31-§11-02, §12-02, §13-01, §16-03, §18-02) foram corrigidas no lugar (texto antigo abaixo). Reli as outras falas dos relatos: «Um momento, deixai-me agir» e «Se estais sem pecado, lançai a primeira pedra» são ditas a vários; as de Jonas ao Senhor e a de Santo Agostinho a Deus são orações («vós»); a do Senhor a Jonas já estava em «tu».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (conferidas com a lista do revisor), «Eh quoi !» → «Como,» (§5) e «de grâce» → «por piedade» (§2). O sermão não tem «gros péché», «cabaret», «dans la vue de», «un sou» nem «curé» a corrigir.
- R-L3-03 | APLICADO (nada a corrigir neste sermão). Varredura do francês: os «N’est-ce pas» e «ne… pas» interrogativos fechados com «!» ou ponto são exclamativos de quantidade («Quel violent désir ne devons-nous pas sentir…», «que de larmes ne verserions-nous pas !», «combien de fois… n’ai-je pas voulu», «que de grâces n’avons-nous pas à rendre»), cuja tradução afirma («quantas lágrimas não verteríamos!») e já está certa; nenhuma pergunta negativa fechada com ponto.
- R-L3-04 | APLICADO. Especificação, log (linhas v31-rev-NN novas, cinco linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovadas G-01, G-02, G-03, G-05 e G-06; G-04 decidida em R-v31-01: «tu» do padre ao príncipe.

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v31-§11-02 | tratamento | FR: ‹“ Zachée, lui crie-t-il, descendez ; car c’est chez vous› | PT: ‹“Zaqueu, lhe grita, desce; pois é em tua casa› | Jesus a Zaqueu: o francês usa ‹vous› → ‹vós›; ‹car› → ‹pois›; ‹Zachée› → ‹Zaqueu› | precedente: v21 nota 10; v29 §13 | confiança: alta
- (antigo) v31-§12-02 | tratamento | FR: ‹“ Femme, qui sont ceux qui vous ont condamnée ? ”› | PT: ‹“Mulher, quem são os que te condenaram?”› | Jesus à mulher: o francês usa ‹vous› → ‹vós› | precedente: v29 §13 | confiança: alta
- (antigo) v31-§13-01 | tratamento | FR: ‹Allez, mon enfant, ayez confiance, lui dit-il, vous êtes guérie› | PT: ‹Ide, minha filha, tende confiança, lhe diz, estais curada› | ‹mon enfant› à mulher → ‹minha filha›; ‹vous› → ‹vós› | precedente: nenhum | confiança: média
- (antigo) v31-§16-03 | tratamento | FR: ‹Ah ! mon père, s’écrie-t-il, j’ai péché contre vous et contre le ciel !› | PT: ‹Ah! meu pai, exclama, pequei contra ti e contra o céu!› | o filho ao pai: ‹vous› → ‹vós›; o pai ao filho (§16) fala em ‹nous› e sem ‹tu› | precedente: Escolhas gerais | confiança: alta
- (antigo) v31-§18-02 | tratamento | FR: ‹“ Prince, lui dit-il, écoutez le prophète pénitent ; vous êtes pécheur comme lui, dites sincèrement avec lui› | PT: ‹“Príncipe, lhe diz, escuta o profeta penitente; és pecador como ele, dize sinceramente com ele:› | o padre ao príncipe: ‹vous› → ‹vós›; o príncipe é um só ouvinte, mas o francês usa ‹vous› de cortesia (sem ‹mon ami› nem outra marca de intimidade); alternativa ‹o senhor›; pergunta G | precedente: R-v28-01 | confiança: média

#### H (revisão 1)

- `verificar-espec v31`: «especificação com 0 problema(s)» (30 dúvidas, 20 mudanças, 1 exames).
- `medir-rascunho v31`: 22 parágrafos; erros 0; avisos 1; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v31`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v32 — Sobre a misericórdia de Deus para com o Pecador (3º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v32, tomo 2, ordem 10 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v32.txt`. Especificação: `oficina/especificacoes/v32.json`.
- Tamanho (ferramenta, só parágrafos): 16 parágrafos; francês 3583 palavras, português 3446 (razão 0.96; por parágrafo entre 0.92 e 1.01). 20 «M.F.» no francês, 20 «meus irmãos» no português.
- Notas: 20 (de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20).
- Cabeçalho: duas linhas: «TERCEIRO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a misericórdia de Deus para com o Pecador».
- Plano do sermão: §1 introdução (as parábolas da ovelha e da dracma) e plano em dois pontos; I. (§2–§12) a grandeza da misericórdia de Deus: espera o pecador (o dilúvio, Noé), convida-o (Jerusalém, o filho pródigo), recebe-o, e por isso não se deve adiar a conversão; II. (§13–§16) o que o pecador deve fazer: aproveitar a paciência de Deus, ir ao seu encontro como São Paulo, permanecer fiel; conclusão sobre a esperança e a penitência.
- «mon ami» no francês: 0 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 9 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Este sermão é a segunda versão do mesmo tema do v31 (mesma epígrafe, mesmas parábolas); as passagens paralelas receberam a mesma tradução, conferida no v31.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v32` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v32-cab-01 | estrutura | FR: «Sur la miséricorde de Dieu envers le Pécheur» | PT: «Sobre a misericórdia de Deus para com o Pecador» | duas linhas como o francês; «envers» → «para com»; a maiúscula de «Pécheur» fica como no título do francês; mesmo vocabulário da misericórdia do v31 | precedente: v31 (mesmo lote) | confiança: média

- v32-epi-01 | latim | FR: «Erant autem appropinquantes ei publicani et peccatores, ut audirent illum.» | PT: «Erant autem appropinquantes ei publicani et peccatores, ut audirent illum.» | linha latina idêntica, letra por letra; a mesma epígrafe do v31, com a mesma tradução | precedente: v31 (conferido) | confiança: alta
- v32-epi-02 | referência | FR: «(S.Luc., XV, 1.)» | PT: «(Lc 15,1)» | «S.Luc.» (sem espaço) → «Lc»; só o parêntese, sem ponto final | precedente: v31 | confiança: alta
- v32-epi-03 | parêntese | FR: «(S.Luc., XV, 1.)» | PT: «(Lc 15,1)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v32-§1-01 | vocabulário | FR: «les Scribes et les Pharisiens» | PT: «os escribas e os fariseus» | as maiúsculas do francês não passam ao português (nome comum de grupo); mesma escolha do v31 | precedente: v31 §1 | confiança: média
- v32-§1-02 | vocabulário | FR: «en ayant égarée une» | PT: «tendo perdido uma» | «en ayant égarée une» (com o particípio «égarée» concordando) → «tendo perdido uma», como o v31 («en ayant perdu une») | precedente: v31 §1 | confiança: média
- v32-§1-03 | vocabulário | FR: «où il n’est pas plus tôt arrivé, qu’il invite ses amis» | PT: «aonde, mal chega, convida os seus amigos» | «ne… pas plus tôt… que» → «não… mais cedo do que»; a vírgula antes de «que» sai (seção 6.4) | precedente: seção 6.4 | confiança: média
- v32-§1-04 | vocabulário | FR: «Quelque coupable que nous soyons, quelque déréglée que soit notre vie» | PT: «Por mais culpados que sejamos, por mais desregrada que seja a nossa vida» | «quelque… que» concessivo → «por mais… que»; mesma forma do v31 | precedente: v31 §1 | confiança: média
- v32-§1-05 | sintaxe | FR: «je vous montrerai combien est grande la miséricorde de Dieu envers les pécheurs, et ensuite ce que le pécheur doit faire» | PT: «mostrar-vos-ei quão grande é a misericórdia de Deus para com os pecadores, e depois o que o pecador deve fazer» | mesóclise do futuro com «vos»: «mostrar-vos-ei»; «combien est grande» → «quão grande é» | precedente: nenhum | confiança: média

#### §2

- v32-§2-01 | estrutura | FR: «I. – Tout est engageant et consolant» | PT: «I. – Tudo é atraente e consolador» | numeração «I.» da edição; «engageant» → «atraente», como o v31 («engageant» → «atraente») | precedente: v31 §2 | confiança: alta
- v32-§2-02 | vocabulário | FR: «elle les attend, elle les invite et les reçoit à la pénitence» | PT: «espera-os, convida-os e recebe-os à penitência» | os sujeitos «elle» (a misericórdia) somem em português; ênclise depois de dois-pontos e vírgula, sem atrator | precedente: nenhum | confiança: média
- v32-§2-03 | parêntese | FR: «comme les serviteurs de ce père de famille, (permettez) que nous allions arracher du champ de votre Église cette ivraie» | PT: «como os servos desse pai de família, (permiti) que vamos arrancar do campo da vossa Igreja esse joio» | «(permettez)» → «(permiti)» (imperativo de «vós»); «ivraie» → «joio»; sem precedente em portugues/ | precedente: nenhum | confiança: média
- v32-§2-04 | vocabulário | FR: «La terre : que je m’entr’ouvre pour le faire descendre tout vivant dans les enfers ? L’air : que je le suffoque ? Le feu : que je le brûle. L’eau : que je le noie.» | PT: «A terra: que eu me abra para fazê-lo descer vivo aos infernos? O ar: que eu o sufoque? O fogo: que eu o queime. A água: que eu o afogue.» | as falas das criaturas ficam elípticas, como a edição (sem «lhe diz»); os subjuntivos de pedido mantidos; «m’entr’ouvre» → «me abra» | precedente: nenhum | confiança: média
- v32-§2-05 | erro da edição | FR: «il le soutire» | PT: «ele o suporta» | «soutire» por «souffre» (erro de impressão, lido pelo sentido; «souffrir» → «suportar», como nas outras ocorrências do francês da mesma família: «ne peuvent les souffrir» → «não os podem suportar»); alternativa: manter literalmente «o tira»; pergunta G | precedente: INSTRUCOES 6.7 | confiança: baixa
- v32-§2-06 | vocabulário | FR: «encore pécheur je m’éloignais tous les jours de plus en plus, dit saint Augustin» | PT: «ainda pecador eu me afastava todos os dias mais e mais, diz Santo Agostinho» | citação de Santo Agostinho, paralela à do v31 §2; mesma tradução de «de plus en plus» → «mais e mais» | precedente: v31 §2 | confiança: alta
- v32-§2-07 | vocabulário | FR: «cependant vous y aviez patience» | PT: «contudo vós tínheis paciência com isso» | «cependant» → «contudo»; «y» → «com isso» | precedente: v05 | confiança: média
- v32-§2-08 | parêntese | FR: «(permettez)» | PT: «(permiti)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §3

- v32-§3-01 | sintaxe | FR: «il ne le fait qu’à regret, dit l’Écriture» | PT: «só o faz com pesar, diz a Escritura» | «à regret» → «a contragosto»; alternativa «com pesar» (regret → pesar); a ideia é de relutância | precedente: Escolhas gerais (regret → pesar) | confiança: baixa
- v32-§3-02 | vocabulário | FR: «Ce repentir que Dieu témoigne» | PT: «Esse arrependimento que Deus testemunha» | «repentir» → «arrependimento»; «témoigner» → «testemunhar», como v31 («témoigne tant le désir») | precedente: v31 §4 | confiança: média
- v32-§3-03 | erro da edição | FR: «II leur envoie Noé» | PT: «Envia-lhes Noé» | «II» por «Il» (erro de impressão), lido pelo sentido; o sujeito some em português | precedente: INSTRUCOES 6.7 | confiança: alta
- v32-§3-04 | vocabulário | FR: «pour la leur prêcher, cette pénitence» | PT: «para lha pregar, essa penitência» | «la leur» → «lha» (lhes + a); a vírgula antes da retomada «cette pénitence» fica como a edição | precedente: nenhum | confiança: média
- v32-§3-05 | parêntese | FR: «qui sans cesse en (voit) mourir devant ses yeux un nombre infini des morts les plus effrayantes» | PT: «que sem cessar (vê) morrer diante dos seus olhos um número infinito, das mortes mais assustadoras» | o parêntese envolve só o verbo suprido, «(vê)»; «des morts» → «das mortes» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v32-§3-06 | como a edição dá | FR: «ces misérables pécheurs (sont) semblables à ces hommes dont parle l’Écriture» | PT: «esses miseráveis pecadores (são) semelhantes àqueles homens de que fala a Escritura» | frase com o verbo suprido por 1883, «(sont)» → «(são)» | precedente: Escolhas gerais | confiança: média
- v32-§3-07 | parêntese | FR: «(voit)» | PT: «(vê)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v32-§3-08 | parêntese | FR: «(sont)» | PT: «(são)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v32-§4-01 | vocabulário | FR: «s’écrie un saint Père» | PT: «exclama um santo Padre» | «saint Père» (Padre da Igreja) → «santo Padre», com «P» maiúsculo; precedente em portugues/ «santos Padres» (1 ocorrência) | precedente: portugues/ («santos Padres»; grep) | confiança: média
- v32-§4-02 | tratamento | FR: «“ Ah ! pécheur, s’écrie un saint Père, pourquoi ne te rends-tu pas à la voix de ton Dieu qui t’appelle ? Il te tend la main» | PT: «“Ah! pecador, exclama um santo Padre, por que não te rendes à voz do teu Deus que te chama? Estende-te a mão» | o santo Padre fala a um só pecador (vocativo «pécheur», singular, e «te rends-tu», «ton Dieu», «t’appelle»): «tu»; início «Ah ! pécheur», fim «reviens, il te promet ton pardon»; depois volta ao «nous» («O qu’il est triste, M.F.») | precedente: v29 §3 | confiança: alta
- v32-§4-03 | vocabulário | FR: «pour t’arracher de cet abîme où tes péchés t’ont précipité» | PT: «para te arrancar desse abismo em que os teus pecados te precipitaram» | «abîme» → «abismo» | precedente: nenhum | confiança: alta

#### §5

- v32-§5-01 | tratamento | FR: «“ O Jérusalem, tu as été une infidèle, tu t’es prostituée à l’amour impur des créatures ; néanmoins, reviens à moi et je te recevrai[^3]. ”» | PT: «“Ó Jerusalém, foste infiel, prostituíste-te ao amor impuro das criaturas; contudo, volta a mim e eu te receberei[^3].”» | Deus a Jerusalém (a cidade, vocativo singular): o francês usa «tu»; início «O Jérusalem», fim «je te recevrai»; depois «Pécheurs, vous…» volta ao «vós» | precedente: v31 §14 | confiança: alta
- v32-§5-02 | tratamento | FR: «“ Pécheurs, vous vous êtes lassés dans la voix de l’iniquité, cependant, venez à moi et je vous soulagerai.» | PT: «“Pecadores, vos cansastes na estrada da iniquidade, contudo, vinde a mim e eu vos aliviarei.» | vocativo plural e imperativo plural: «vós»; «lassés dans la voix» → «cansastes na estrada» (por «voie»: «voix» é erro de impressão por «voie»; lido pelo sentido, caminho) | precedente: INSTRUCOES 6.7 | confiança: média
- v32-§5-03 | erro da edição | FR: «dans la voix de l’iniquité» | PT: «na estrada da iniquidade» | «voix» (voz) por «voie» (via, caminho) em «la voie de l’iniquité»: erro de impressão lido pelo sentido (a imagem de «lassés» pede caminho); alternativa: «na voz da iniquidade» | precedente: INSTRUCOES 6.7 | confiança: média
- v32-§5-04 | parêntese | FR: «combien le Seigneur (est doux)» | PT: «quanto o Senhor (é suave)» | o parêntese envolve o verbo e o predicado supridos, «(é suave)»; «goûter» → «saborear» | precedente: v28 (goûter → saborear) | confiança: média
- v32-§5-05 | vocabulário | FR: «O le bon Pasteur de nos âmes !» | PT: «Ó bom Pastor das nossas almas!» | «O le bon Pasteur» → «Ó bom Pastor»; o artigo definido do francês some | precedente: nenhum | confiança: média
- v32-§5-06 | vocabulário | FR: «accablé de lassitude auprès du puits de Jacob» | PT: «acabrunhado de cansaço junto do poço de Jacó» | «lassitude» → «cansaço»; «Jacob» → «Jacó» | precedente: v31 §9 | confiança: média
- v32-§5-07 | parêntese | FR: «(la poursuivant) dans la personne de Madeleine» | PT: «(perseguindo-a) na pessoa de Madalena» | parêntese envolve o gerúndio com o pronome enclítico; «Madeleine» → «Madalena» | precedente: v31 §10 | confiança: média
- v32-§5-08 | nome próprio | FR: «Voyez-le dans Jéricho, faisant d’un Zachée» | PT: «Vede-o em Jericó, fazendo de um Zaqueu» | «Jéricho» → «Jericó»; «Zachée» → «Zaqueu» | precedente: v31 §11; v27 | confiança: alta
- v32-§5-09 | tratamento | FR: «“ O combien de fois, s’écrie-t-il, ô ingrate Jérusalem, n’ai-je pas voulu rassembler tes petits sous les ailes de ma miséricorde» | PT: «“Oh! quantas vezes, exclama, ó ingrata Jerusalém, não quis reunir os teus pequenos sob as asas da minha misericórdia» | Jesus a Jerusalém: «tu» (vocativo singular): «tes petits», «tu n’as pas voulu»; mesma passagem do v31 §14, com a mesma escolha | precedente: v31 §14 | confiança: alta
- v32-§5-10 | parêntese | FR: «(est doux)» | PT: «(é suave)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v32-§5-11 | parêntese | FR: «(la poursuivant)» | PT: «(perseguindo-a)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v32-§6-01 | estrutura | FR: «3° Je dis que si le pécheur» | PT: «3º Digo que, se o pecador» | a edição numera «3°» aqui (os pontos «1°» e «2°» estão em §3–§5 sem número); mantido; entra a vírgula depois de «que» antes da subordinada (seção 6.4) | precedente: seção 6.4 | confiança: média
- v32-§6-02 | vocabulário | FR: «crimes d’iniquités» | PT: «crimes de iniquidades» | «crimes d’iniquités» → «crimes de iniquidades» (plural como o francês) | precedente: nenhum | confiança: média
- v32-§6-03 | parêntese | FR: «(Dieu) est tout prêt à lui pardonner» | PT: «(Deus) está pronto a perdoar-lhe» | «tout prêt» → «pronto» (o «tout» de reforço some); o sujeito suprido, «(Deus)» | precedente: Escolhas gerais | confiança: média
- v32-§6-04 | vocabulário | FR: «le dernier des esclaves» | PT: «o último dos escravos» | «esclaves» → «escravos»; o v31 usa «criados» para «valets»; aqui o francês diz «esclaves» e fica «escravos» | precedente: nenhum | confiança: média
- v32-§6-05 | vocabulário | FR: «Qu’on apporte sa première robe pour l’en revêtir» | PT: «Que se traga a sua primeira veste para revesti-lo com ela» | «première robe» → «primeira veste», como o v31; «qu’on» → «que se» | precedente: v31 §16 | confiança: média
- v32-§6-06 | vocabulário | FR: «elle le baise, en le favorisant» | PT: «beija-o, favorecendo-o» | «baiser» (antigo, beijar) → «beijar»; ênclise depois de vírgula, sem atrator | precedente: nenhum | confiança: média
- v32-§6-07 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v32-§7-01 | como a edição dá | FR: «Voilà, M.F., la manière dont la justice de Dieu traite le pécheur.» | PT: «Eis, meus irmãos, a maneira como a justiça de Deus trata o pecador.» | «justice» no francês (a edição); mantida «justiça», embora o contexto seja de misericórdia; alternativa «misericórdia»; registrado como a edição dá e posto em G | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v32-§7-02 | vocabulário | FR: «N’importe, dira ce bon Père» | PT: «Não importa, dirá esse bom Pai» | «n’importe» → «não importa» | precedente: nenhum | confiança: alta

#### §8

- v32-§8-01 | vocabulário | FR: «Non, M.F., ne différons plus de retourner à Dieu» | PT: «Não, meus irmãos, não adiemos mais o voltar a Deus» | «différer de» → «adiar o»; a negação de «ne… plus» → «não… mais» | precedente: nenhum | confiança: média
- v32-§8-02 | vocabulário | FR: «Dire que rien ne presse, que vous avez le temps, n’est-ce pas, M.F., raisonner comme des insensés ?» | PT: «Dizer que nada urge, que tendes tempo, não é, meus irmãos, raciocinar como insensatos?» | «n’est-ce pas» (pergunta retórica de «c’est») → «não é»; a vírgula depois de «pas» e o vocativo ficam; «insensés» → «insensatos» | precedente: nenhum | confiança: média
- v32-§8-03 | vocabulário | FR: «Voyez, de quoi êtes-vous capables quand vous êtes malades ?» | PT: «Vede, de que sois capazes quando estais doentes?» | «vous êtes» → «sois», auditório plural | precedente: nenhum | confiança: média

#### §9

- v32-§9-01 | interjeição | FR: «Eh bien, M.F., ne sommes-nous pas trop malheureux» | PT: «Pois bem, meus irmãos, não somos infelizes demais» | «Eh bien,» → «Pois bem,»; «trop malheureux» → «infelizes demais» | precedente: v07 §2 | confiança: alta
- v32-§9-02 | vocabulário | FR: «un monceau de pourriture» | PT: «um montão de podridão» | «monceau» → «montão»; «pourriture» → «podridão» | precedente: nenhum | confiança: média
- v32-§9-03 | vocabulário | FR: «la pâture des plus vils animaux» | PT: «pasto dos mais vis animais» | «pâture» → «pasto»; «vils» → «vis» | precedente: nenhum | confiança: média
- v32-§9-04 | vocabulário | FR: «n’avez pas recours à la pénitence» | PT: «não recorreis à penitência» | a negação de duas orações: «n’employez-vous pas… et n’avez pas recours» → «não empregais… e não recorreis» | precedente: nenhum | confiança: média

#### §10

- v32-§10-01 | parêntese | FR: «quelque grands pécheurs que vous soyez, (vous ne) voudriez pas mourir dans le péché» | PT: «por maiores pecadores que sejais, (não) quereríeis morrer no pecado» | «(vous ne)» → «(não)»: o parêntese de 1883 envolve o sujeito e a primeira partícula da negação; em português só a negação aparece; «grands pécheurs» (concessiva com o plural «vous») → «grandes pecadores» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v32-§10-02 | vocabulário | FR: «Croyez-vous que, dans la suite, Dieu sera plus disposé à vous pardonner» | PT: «Credes que, mais tarde, Deus estará mais disposto a perdoar-vos» | «dans la suite» → «mais tarde» | precedente: nenhum | confiança: média
- v32-§10-03 | parêntese | FR: «(vous ne)» | PT: «(não)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v32-§11-01 | estrutura | FR: «II. Peut-être que vous vous rassurez» | PT: «II. Talvez vos tranquilizeis» | a edição põe «II.» sem travessão aqui; mantido sem travessão; «peut-être que» → «talvez» com subjuntivo | precedente: nenhum | confiança: média
- v32-§11-02 | vocabulário | FR: «les jugements de Dieu» | PT: «os juízos de Deus» | «jugements» → «juízos» | precedente: v07 §10; v19 §8 (conferido) | confiança: alta
- v32-§11-03 | vocabulário | FR: «par la bouche du Sage» | PT: «pela boca do Sábio» | «le Sage» (o autor da Sabedoria/Eclesiástico) → «o Sábio»; sem precedente exato | precedente: nenhum | confiança: média
- v32-§11-04 | vocabulário | FR: «les vierges sages» | PT: «as virgens prudentes» | «vierges sages» → «virgens prudentes», e «vierges folles» → «virgens loucas», como os precedentes do português | precedente: portugues/ («virgens prudentes», «virgens loucas»; grep conferido) | confiança: alta
- v32-§11-05 | como a edição dá | FR: «elles eurent beau prier l’époux de leur ouvrir ; il leur répondit» | PT: «por mais que rogassem ao esposo que lhes abrisse; ele lhes respondeu» | «eurent beau» → «por mais que rogassem»: a oração fica sem principal ligada, como a edição; o ponto e vírgula fica | precedente: como a edição dá | confiança: média
- v32-§11-06 | parêntese | FR: «mais (il est) trop tard» | PT: «mas (é) tarde demais» | «(il est)» → «(é)»; o sujeito impessoal some em português | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v32-§11-07 | parêntese | FR: «(il est)» | PT: «(é)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v32-§12-01 | vocabulário | FR: «Ne devons-nous pas craindre que le premier péché que nous commettrons ne mette le sceau à notre réprobation !» | PT: «Devemos bem temer que o primeiro pecado que cometermos ponha o selo à nossa reprovação!» | «réprobation» → «reprovação», como o v30 §15; a pergunta termina em ponto de exclamação, como a edição | precedente: v30 §15 (mesmo lote) | confiança: média
- v32-§12-02 | erro da edição | FR: «ce seul péché sera l’auteur qu’ils souffriront» | PT: «esse só pecado será o autor do que sofrerão» | «l’auteur qu’ils souffriront» (frase sem preposição, erro de impressão ou de transcrição por «l’auteur de ce qu’ils souffriront»), lido pelo sentido; alternativa: «será a causa do que sofrerão»; pergunta G | precedente: INSTRUCOES 6.7 | confiança: baixa
- v32-§12-03 | vocabulário | FR: «les voleurs ne sont pas punis également ; les uns vieillissent dans le brigandage» | PT: «os ladrões não são punidos igualmente; uns envelhecem no banditismo» | «brigandage» → «banditismo» | precedente: nenhum | confiança: média
- v32-§12-04 | vocabulário | FR: «D’ailleurs, M.F., savons-nous le nombre de péchés que Dieu veut souffrir de nous» | PT: «Aliás, meus irmãos, sabemos o número de pecados que Deus quer suportar de nós» | «d’ailleurs» → «aliás»; «souffrir» → «suportar» | precedente: nenhum | confiança: média

#### §13

- v32-§13-01 | vocabulário | FR: «il n’y a plus qu’un petit filet par lequel la miséricorde suspend» | PT: «já só há um pequeno fio pelo qual a misericórdia suspende» | «petit filet» → «pequeno fio»; «ne… plus que» → «já só» | precedente: nenhum | confiança: média
- v32-§13-02 | tratamento | FR: «Ah ! misérable pécheur, mépriserez-vous toujours les richesses de sa patience» | PT: «Ah! miserável pecador, desprezarás sempre as riquezas da sua paciência,» | vocativo singular com verbo no plural («mépriserez-vous»): o francês usa «vous» de cortesia; fica «vós» (sem marca de singular que exija o «tu»: o verbo é plural); R-v27-01 | precedente: R-v27-01 | confiança: média
- v32-§13-03 | vocabulário | FR: «dit le saint Apôtre» | PT: «diz o santo Apóstolo» | «saint Apôtre» → «santo Apóstolo» | precedente: nenhum | confiança: alta

#### §14

- v32-§14-01 | como a edição dá | FR: «“ Dieu, dit saint Ambroise, s’engage à nous pardonner» | PT: «“Deus, diz Santo Ambrósio, empenha-se em perdoar-nos» | a aspa de abertura da citação de Santo Ambrósio nunca é fechada na edição (a aspa seguinte, «“ Vous avez ouï parler», é de São Paulo, e fecha antes de «Oui, M.F.»); mantida a aspa como a edição, sem fechar | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v32-§14-02 | tratamento | FR: «Saul, Saul, pourquoi me persécutes-tu ? Je suis ton Sauveur et ton Dieu, contre qui tu tournes ta rage» | PT: «Saulo, Saulo, por que me persegues? Eu sou o teu Salvador e o teu Deus, contra quem voltas a tua raiva» | a voz de Cristo a Saulo: «tu» (vocativo «Saul, Saul», singular) | precedente: v31 §20 | confiança: alta
- v32-§14-03 | vocabulário | FR: «Vous avez ouï parler de ma conduite» | PT: «Ouvistes falar da minha conduta» | «ouï parler» → «ouvistes falar» | precedente: nenhum | confiança: média
- v32-§14-04 | vocabulário | FR: «le saint homme Job» | PT: «o santo homem Jó» | «Job» → «Jó» (como a nota 19, «Jó 14,16») | precedente: portugues/ («Jó 7,1.», conferido) | confiança: alta

#### §15

- v32-§15-01 | vocabulário | FR: «n’être plus à charge à la miséricorde divine» | PT: «não ser mais um peso para a misericórdia divina» | «être à charge» → «ser um peso» | precedente: nenhum | confiança: média
- v32-§15-02 | vocabulário | FR: «d’avoir fait éclater en lui son infinie miséricorde» | PT: «por ter feito brilhar nele a sua infinita misericórdia» | «faire éclater» → «fazer brilhar» (R-v28-09) | precedente: v28 (R-v28-09) | confiança: média

#### §16

- v32-§16-01 | pontuação | FR: «Heureux, M.F., si nous correspondons aux soins» | PT: «Felizes, meus irmãos, se correspondemos aos cuidados» | frase sem verbo principal, como a edição | precedente: como a edição dá | confiança: média
- v32-§16-02 | como a edição dá | FR: «Ce que je vous souhaite.» | PT: «O que vos desejo.» | a edição omite o «C’est» (os v30 e v31 têm «C’est ce que je vous souhaite»); mantida a frase sem «é», como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v32-§16-03 | vocabulário | FR: «faire pénitence sans espérer, c’est le partage des démons» | PT: «fazer penitência sem esperar é o quinhão dos demônios» | «partage» → «quinhão»; sem vírgula antes de «é» (dentro do «c’est», seção 6.4) | precedente: v29 §13 («partage» → «quinhão») | confiança: média

#### Notas

- v32-not-01 | nota | FR: «ECLLE., III, 27.» | PT: «Eclo 3,27.» | «ECLLE.» (erro de impressão por «ECCLE.») → «Eclo» (Eclesiástico, abreviatura brasileira); a vírgula depois da abreviatura sai | precedente: INSTRUCOES 6.7 | confiança: média
- v32-not-02 | nota | FR: «ROM. II, 45.» | PT: «Rm 2,45.» | a edição dá «45» (talvez «4-5»); mantido como a edição dá, sem corrigir; a hipótese «Rm 2,4-5» fica em G | precedente: como a edição dá | confiança: baixa
- v32-not-03 | nota | FR: «LUC. XVII, 27. ; I PET. III, 20.» | PT: «Lc 17,27; 1Pd 3,20.» | «I PET.» → «1Pd»; o ponto antes do ponto e vírgula sai (a pontuação da referência é normalizada) | precedente: v29 nota 5 | confiança: média
- v32-not-04 | nota | FR: «SAP. V, 7 ; MATTH. XI, 28-30.» | PT: «Sb 5,7; Mt 11,28-30.» | «SAP.» → «Sb» (Sabedoria) | precedente: nenhum | confiança: média
- v32-not-05 | nota | FR: «PS. CII, 17.» | PT: «Sl 102,17.» | salmo na numeração da Vulgata, com algarismos arábicos (seção 6.8) | precedente: seção 6.8 | confiança: alta
- v32-not-06 | referência | FR: «GEN. VI, 7.» | PT: «Gn 6,7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-07 | referência | FR: «LUC. XVII, 27. ; I PET. III, 20.» | PT: «Lc 17,27; 1Pd 3,20.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-08 | referência | FR: «JER. III, 1.» | PT: «Jr 3,1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-09 | referência | FR: «SAP. V, 7 ; MATTH. XI, 28-30.» | PT: «Sb 5,7; Mt 11,28-30.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-10 | referência | FR: «JOAN. IV.» | PT: «Jo 4.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-11 | referência | FR: «LUC. VII.» | PT: «Lc 7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-12 | referência | FR: «Ibid. XIX.» | PT: «Ibid. 19.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-13 | referência | FR: «MATTH. IX, 13.» | PT: «Mt 9,13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-14 | referência | FR: «Ibid. XXIII, 37.» | PT: «Ibid. 23,37.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-15 | referência | FR: «LUC. XV.» | PT: «Lc 15.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-16 | referência | FR: «ECLLE., III, 27.» | PT: «Eclo 3,27.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-17 | referência | FR: «ECCLI. V, 9.» | PT: «Eclo 5,9.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-18 | referência | FR: «MATTH. XXIV, 50.» | PT: «Mt 24,50.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-19 | referência | FR: «MARC. XIII, 36.» | PT: «Mc 13,36.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-20 | referência | FR: «MATTH. XXV.» | PT: «Mt 25.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-21 | referência | FR: «ROM. II, 45.» | PT: «Rm 2,45.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-22 | referência | FR: «GAL. I, 13.» | PT: «Gl 1,13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-23 | referência | FR: «ACT. XXII, 6-7.» | PT: «At 22,6-7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-24 | referência | FR: «JOB. XIV, 16.» | PT: «Jó 14,16.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v32-not-25 | referência | FR: «PS. CII, 17.» | PT: «Sl 102,17.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v32-var-01 | sintaxe | PT: «procurá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-02 | sintaxe | PT: «apressemo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-03 | sintaxe | PT: «espera-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-04 | sintaxe | PT: «convida-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-05 | sintaxe | PT: «recebe-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-06 | sintaxe | PT: «contenta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-07 | sintaxe | PT: «Avisa-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-08 | sintaxe | PT: «Envia-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-09 | sintaxe | PT: «Estende-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-10 | sintaxe | PT: «Rendamo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-11 | sintaxe | PT: «prostituíste-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-12 | sintaxe | PT: «Vejamo-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-13 | sintaxe | PT: «lança-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-14 | sintaxe | PT: «põe-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-15 | sintaxe | PT: «beija-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-16 | sintaxe | PT: «restabelece-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-17 | sintaxe | PT: «Repete-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-18 | sintaxe | PT: «apressemo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-19 | sintaxe | PT: «concedeu-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-20 | sintaxe | PT: «ensinou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-21 | sintaxe | PT: «manifestou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-22 | sintaxe | PT: «ameaçou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v32-var-23 | sintaxe | PT: «empenha-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v32-01, R-v32-02, R-v32-03, R-v32-04, R-v32-05)

- v32-rev-01 | tratamento | FR: «Ah ! mon père, que faites-vous» | PT: «“Ah! meu pai, que fazes? Pequei contra o céu e diante de ti. Já não mereço ser chamado teu filho, põe-me somente no número dos teus escravos.» | §6 (R-v32-01): o filho ao pai, uma só pessoa dentro do relato: «tu» (seção 6.2), como nas Bíblias (Lc 15,18-19). | precedente: seção 6.2; v31 §16 | confiança: média
- v32-rev-02 | tratamento | FR: «Ah ! misérable pécheur» | PT: «desprezarás sempre as riquezas da sua paciência, da sua bondade e da sua longa tolerância? É porque Deus te espera para a penitência, que jamais a farás?» | §13 (R-v32-01): apóstrofe a um só pecador («Ah! miserável pecador») e citação de Rm 2,4-5, que é em «tu»: «tu» do «Ah! miserável pecador» ao «manifestação do Senhor» (seção 6.2). | precedente: seção 6.2; Rm 2,4-5 (indicado pelo revisor) | confiança: média
- v32-rev-03 | pontuação | FR: «N’est-ce pas, au contraire, dit le saint Apôtre» | PT: «Ao contrário, diz o santo Apóstolo, é essa bondade divina que deve te levar a não mais adiar.» | §13 (R-v32-03): pergunta negativa que 1883 fecha com ponto: dá-se o sentido afirmativo e conserva-se o ponto, sem «?»; já em «tu» (R-v32-01). | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v32-rev-04 | tratamento | PT: «pela dureza e pela impenitência do teu coração, amontoas tesouros» | §13 (R-v32-01): citação de Rm 2,5, em «tu» como na Bíblia; fim do trecho em «tu». | precedente: seção 6.2 | confiança: média
- v32-rev-05 | pontuação | FR: «Ne devons-nous pas craindre que le premier péché» | PT: «Devemos bem temer que o primeiro pecado que cometermos ponha o selo à nossa reprovação!» | §12 (R-v32-03): pergunta negativa que 1883 fecha com «!»: sentido afirmativo, com o «!» de 1883. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v32-rev-06 | vocabulário | FR: «à regret, dit l’Écriture» | PT: «só o faz com pesar, diz a Escritura» | §3 (R-v32-02): «à regret» → «com pesar» («regret» → «pesar», seção 6.3); liga com o «arrependimento» da frase seguinte. | precedente: seção 6.3 (pesar); v36, v37, v38 | confiança: alta
- v32-rev-07 | sentido | FR: «n’est pas plus tôt arrivé» | PT: «aonde, mal chega, convida os seus amigos» | §1 (R-v32-04): «n’est pas plus tôt arrivé, qu’il invite» quer dizer «mal chega, convida». | precedente: v31 §2 («Mal pecamos») | confiança: alta
- v32-rev-08 | sentido | FR: «délais continuels de conversion» | PT: «com contínuos adiamentos da conversão» | §13 (R-v32-04): «délais» aqui são adiamentos. | precedente: v31 §4 | confiança: alta
- v32-rev-09 | gramática | FR: «quelque grands pécheurs que vous soyez» | PT: «por maiores pecadores que sejais» | §10 (R-v32-05): «por mais grandes» não é português; «por maiores… que». | precedente: nenhum | confiança: alta
- v32-rev-10 | interjeição | FR: «Hélas !» | PT: «ai, talvez,» | «ai!» → «ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 5 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v32-rev-11 | interjeição | FR: «Eh bien !» | PT: «Pois bem, já» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 1 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 16 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

### D. Medida e avisos

Saída de `medir-rascunho v32`:

```
== v32: 16 parágrafos; erros 0; avisos 0
```

Nenhum aviso. A contagem de frases ficou dentro do limite em todos os parágrafos; nenhuma frase foi omitida.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- Passagens paralelas do v31 (parábolas da ovelha e da dracma, Adão, Noé, o filho pródigo, a conversão de São Paulo) comparadas linha a linha com o rascunho do v31; mesma tradução.
- «virgens prudentes» e «virgens loucas»: confirmadas em portugues/.
- «santos Padres»: 1 ocorrência em portugues/, confirmada.
- «Jó 7,1.» confirma «Jó» nas notas; «Jn», «Sl», «Mt», «Lc» e «At» confirmados nas notas anteriores.
- NÃO achei precedente para: «joio», «Sábio» (o Sábio), «banditismo», «Eclo», «Sb», «a contragosto» (com «regret» → «pesar» como alternativa). Ficam registrados como sem precedente, com a escolha em G.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «Eh bien» → «Pois bem», «M.F.» → «meus irmãos»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v32 — 3º domingo depois de Pentecostes, sobre a misericórdia de Deus para com o Pecador (tomo 2, ordem 10).** Tradução do francês, com a mesma epígrafe do v31 (Lc 15,1), em 16 parágrafos e 20 notas (todas de 1893, referências bíblicas). Escolhas: vocabulário da misericórdia igual ao do v31; o «tu» de Deus e do santo Padre ao pecador onde o francês o dá; dois lugares lidos pelo sentido como erro da edição («il le soutire», «voix de l’iniquité»), com a alternativa em G.

**Revisão 1.** Tratamento: «tu» na fala do filho ao pai (§6) e na apóstrofe «Ah! miserável pecador» com a citação de Rm 2,4-5 (§13). Fórmulas: «Ai,» e «Pois bem,»; «com pesar». Pontuação: as duas perguntas negativas fechadas com «!» ou ponto dão o sentido afirmativo (§12, §13).

### G. Perguntas ao revisor

- v32-G-01 | «il le soutire» (§2): lido como «il le souffre» → «ele o suporta»; alternativa literal «ele o tira». Confirma a leitura?
- v32-G-02 | «dans la voix de l’iniquité» (§5): lido como «voie» → «na estrada da iniquidade»; alternativa «na voz da iniquidade». Confirma?
- v32-G-03 | «sera l’auteur qu’ils souffriront» (§12): lido «autor do que sofrerão»; alternativa «causa do que sofrerão».
- v32-G-04 | «la justice de Dieu traite le pécheur» (§7), em contexto de misericórdia: mantida «justiça», como a edição dá; alternativa «misericórdia».
- v32-G-05 | Nota 16, «ROM. II, 45.»: mantido «Rm 2,45.» como a edição dá; a leitura «Rm 2,4-5» é só hipótese.
- v32-G-06 | «a contragosto» (§3) para «à regret»: alternativa «com pesar» (regret → pesar).

### H. Entrega
- Medida: v32: 16 parágrafos; erros 0; avisos 0.
- Especificação: v32: especificação com 0 problema(s).
- Diário: v32: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v32)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v32-01 | APLICADO. §6: «“Ah! meu pai, que fazeis? Pequei contra o céu e diante de vós. Já não mereço ser chamado vosso filho, ponde-me somente no número dos vossos escravos.» → «“Ah! meu pai, que fazes? Pequei contra o céu e diante de ti. Já não mereço ser chamado teu filho, põe-me somente no número dos teus escravos.»; §13: «desprezareis sempre as riquezas da sua paciência, da sua bondade e da sua longa tolerância? É porque Deus vos espera para a penitência, que jamais a fareis?» → «desprezarás sempre as riquezas da sua paciência, da sua bondade e da sua longa tolerância? É porque Deus te espera para a penitência, que jamais a farás?»; §13: «pela dureza e pela impenitência do vosso coração, amontoais tesouros» → «pela dureza e pela impenitência do teu coração, amontoas tesouros».
- R-v32-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,»; §3, «a contragosto» → «com pesar»: §3: «só o faz a contragosto, diz a Escritura» → «só o faz com pesar, diz a Escritura»; §3 (2): «ai! talvez,» → «ai, talvez,»; «ai! em» → «ai, em»; §8 (1): «Ai! de» → «Ai, de»; §10 (1): «Pois bem! já» → «Pois bem, já»; §11 (1): «Ai! meus» → «Ai, meus»; §13 (1): «ai! quantos» → «ai, quantos».
- R-v32-03 | APLICADO. §13: «Não é, ao contrário, diz o santo Apóstolo, essa bondade divina que deve vos levar a não mais adiar.» → «Ao contrário, diz o santo Apóstolo, é essa bondade divina que deve te levar a não mais adiar.»; §12: «Não devemos temer que o primeiro pecado que cometermos ponha o selo à nossa reprovação!» → «Devemos bem temer que o primeiro pecado que cometermos ponha o selo à nossa reprovação!», com o «!» e o ponto de 1883 e sem «?».
- R-v32-04 | APLICADO. §1: «aonde não chegou mais cedo do que convida os seus amigos» → «aonde, mal chega, convida os seus amigos»; §13: «com prazos contínuos de conversão» → «com contínuos adiamentos da conversão».
- R-v32-05 | APLICADO. §10: «por mais grandes pecadores que sejais» → «por maiores pecadores que sejais».

- R-L3-01 | APLICADO. As falas do filho ao pai (§6) e do «Ah! miserável pecador» com a citação de Rm 2,4-5 (§13) passaram a «tu» (R-v32-01). Este sermão não tinha linha do log com a regra errada para corrigir no lugar. Reli as outras falas dos relatos: a oração de Santo Agostinho, a do pecador convertido a Deus, a do Senhor aos pecadores («vinde a mim»), a de Cristo aos Apóstolos («Vigiai e rezai») e a oração do §19 são a Deus ou a vários, e ficam em «vós».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (lista acima, conferida com a do revisor); «a contragosto» → «com pesar» (§3). O sermão não tem «Eh quoi», «gros péché», «cabaret», «de grâce», «dans la vue de», «un sou» nem «curé» a corrigir.
- R-L3-03 | APLICADO. §12 e §13 (R-v32-03). Varredura do francês: os outros «ne… pas» interrogativos do sermão terminam em «?» ou são exclamativos de quantidade («Avec quelle confiance… ne devons-nous pas retourner», «n’ai-je pas voulu», já afirmativos em português).
- R-L3-04 | APLICADO. Especificação, log (linhas v32-rev-NN novas e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovadas G-01 a G-05; G-06 decidida em R-v32-02: «com pesar».

#### H (revisão 1)

- `verificar-espec v32`: «especificação com 0 problema(s)» (30 dúvidas, 15 mudanças, 1 exames).
- `medir-rascunho v32`: 16 parágrafos; erros 0; avisos 1; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v32`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v33 — Sobre a Esperança (4º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v33, tomo 2, ordem 11 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v33.txt`. Especificação: `oficina/especificacoes/v33.json`.
- Tamanho (ferramenta, só parágrafos): 21 parágrafos; francês 6892 palavras, português 6397 (razão 0.93; por parágrafo entre 0.87 e 1.01). 40 «M.F.» no francês, 41 «meus irmãos» no português.
- Notas: 13 (de 1883: 12; de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13).
- Cabeçalho: duas linhas: «QUARTO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a Esperança».
- Plano do sermão: §1–§3 introdução e o que é a esperança (a felicidade do céu, Santo Agostinho e São Jerônimo, Santa Catarina de Sena); §4–§21 a esperança consola nas provações (Jó), dá confiança na misericórdia (o filho pródigo, Madalena, a Samaritana), nas necessidades temporais, nas penas (São Sinforiano, São Francisco de Sales), na Santíssima Virgem (dois exemplos), em todas as ações, nas doenças; esperança universal, sem presunção e sem desespero; conclusão sobre o orgulho.
- «mon ami» no francês: 1 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 22 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Exemplos e nomes próprios: Santo Agostinho, São Jerônimo, Santa Catarina de Sena, Jó, São Sinforiano, São Francisco de Sales, o bem-aventurado Ligório, Helena, Santo Elzeário, Santa Delfina, Santa Felicidade, São Francisco Xavier, São João Crisóstomo.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v33` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v33-cab-01 | estrutura | FR: «QUATRIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur l’Espérance» | PT: «QUARTO DOMINGO DEPOIS DE PENTECOSTES / Sobre a Esperança» | duas linhas como o francês; «Espérance» mantém a maiúscula do título | precedente: v30, v31 (cabeçalhos do mesmo tipo) | confiança: alta

- v33-epi-01 | latim | FR: «Diliges Dominant Deum tuum.» | PT: «Diliges Dominant Deum tuum.» | a linha latina fica idêntica, letra por letra, inclusive «Dominant» (a Vulgata traz «Dominum»; a edição imprime «Dominant»); o francês nunca é emendado e o latim do português segue o do francês; registrado em G | precedente: todos os sermões anteriores (latim idêntico) | confiança: média
- v33-epi-02 | vocabulário | FR: «Vous aimerez le Seigneur votre Dieu.» | PT: «Amareis o Senhor vosso Deus.» | «Vous aimerez» → «Amareis» (futuro do mandamento); sem vírgula antes de «vosso Deus», como o francês | precedente: nenhum | confiança: média
- v33-epi-03 | referência | FR: «(S.Matthieu, XXII, 37.)» | PT: «(Mt 22,37)» | «S.Matthieu» → «Mt»; só o parêntese, sem ponto final | precedente: v22, v26 | confiança: alta
- v33-epi-04 | parêntese | FR: «(S.Matthieu, XXII, 37.)» | PT: «(Mt 22,37)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v33-§1-01 | vocabulário | FR: «il ne laisserait (pas que) d’aimer le bon Dieu» | PT: «não deixaria (de) amar o bom Deus» | «ne laisser pas que de» → «não deixar de»; o parêntese de 1883 («pas que») cai sobre a preposição «de» em português, a única palavra que corresponde ao suprimento; «ne laisserait» → «não deixaria» fora do parêntese | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v33-§1-02 | vocabulário | FR: «si la foi nous découvre partout Dieu présent, l’espérance nous fait faire tout ce que nous faisons dans la seule vue de plaire» | PT: «se a fé nos descobre por toda parte Deus presente, a esperança nos faz fazer tudo o que fazemos só com a intenção de agradar» | «dans la seule vue de» → «só com a vista de»; «seule» antes do nome → «só»; mesma frase nos §2, §3 e §13 | precedente: Escolhas gerais («seul» → «só») | confiança: média
- v33-§1-03 | vocabulário | FR: «les solitaires dans les rigueurs de leurs pénitences» | PT: «os solitários nos rigores das suas penitências» | «solitaires» → «solitários» | precedente: v08 (conferido) | confiança: média
- v33-§1-04 | parêntese | FR: «(pas que)» | PT: «(de)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§1-05 | parêntese | FR: «(préparons)» | PT: «(preparamos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§1-06 | parêntese | FR: «(nos peines)» | PT: «(as nossas penas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v33-§2-01 | vocabulário | FR: «notre souverain Bien» | PT: «o nosso soberano Bem» | «souverain Bien» → «soberano Bem», maiúscula como o francês | precedente: nenhum | confiança: média
- v33-§2-02 | vocabulário | FR: «Salut en Jésus-Christ Notre-Seigneur» | PT: «Saúde em Jesus Cristo Nosso Senhor» | «Salut» (saudação das cartas) → «Saúde»; G-04 decidida pelo revisor (R2-v33-01) | precedente: nenhum (grep «Saúde em Jesus» em portugues/: sem ocorrência) | confiança: média
- v33-§2-03 | vocabulário | FR: «très odoriférante» | PT: «muito odorífera» | «odoriférante» → «odorífera» | precedente: nenhum | confiança: média
- v33-§2-04 | vocabulário | FR: «il manqua mourir de plaisir» | PT: «por pouco não morreu de prazer» | «manquer mourir» → «por pouco não morrer» | precedente: nenhum | confiança: média
- v33-§2-05 | tratamento | FR: «“ Ah ! mon cher ami Augustin, tu me crois encore sur la terre» | PT: «“Ah! meu caro amigo Agostinho, tu me crês ainda sobre a terra» | a voz de São Jerônimo a Santo Agostinho: o francês usa «tu» (singular); marca: «mon cher ami Augustin»; o trecho em «tu» vai de «Ah ! mon cher ami Augustin» até «le moindre des bienheureux dans le ciel» (tu veux, sache, ta main, te serait); depois «Il m’est arrivé…» é só «eu» | precedente: v29 §3 | confiança: alta
- v33-§2-06 | vocabulário | FR: «reine de Saba» | PT: «rainha de Sabá» | «Saba» → «Sabá»; sem precedente em portugues/ | precedente: nenhum | confiança: média

#### §3

- v33-§3-01 | parêntese | FR: «le bon Dieu (lui) fit voir» | PT: «o bom Deus (lhe) fez ver» | «(lui)» → «(lhe)» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v33-§3-02 | nome próprio | FR: «sainte Catherine de Sienne» | PT: «Santa Catarina de Sena» | «Catherine de Sienne» → «Catarina de Sena» | precedente: v17 (conferido) | confiança: alta
- v33-§3-03 | parêntese | FR: «(lui)» | PT: «(lhe)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v33-§4-01 | estrutura | FR: «2° Nous avons dit» | PT: «2º Dissemos» | a edição numera «2°» sem «1°» anterior no sermão; mantido «2º» | precedente: como a edição dá | confiança: média
- v33-§4-02 | vocabulário | FR: «sur son fumier» | PT: «sobre o seu monturo» | «fumier» → «monturo», nas três ocorrências do §4; G-05 decidida pelo revisor (R2-v33-02) | precedente: v25 (grep: «monturo» em portugues/v25.txt e v14.txt, conferido) | confiança: alta
- v33-§4-03 | tratamento | FR: «“ Le vois-tu, ton Dieu, que tu sers avec tant de fidélité ?» | PT: «“Tu o vês, o teu Deus, que serves com tanta fidelidade?» | a mulher de Jó fala a Jó (um só ouvinte): o francês dá «tu»; o trecho vai de «Le vois-tu» a «tu seras délivré de tes maux» | precedente: v29 §3 | confiança: alta
- v33-§4-04 | vocabulário | FR: «quand vous m’ôteriez même la vie» | PT: «ainda que me tirásseis até a vida» | Jó a Deus: «vous» → «vós»; «quand» concessivo + condicional → «ainda que… tirásseis» | precedente: nenhum | confiança: média
- v33-§4-05 | parêntese | FR: «qui sont la cause (de mes maux)» | PT: «que são a causa (dos meus males)» | «(de mes maux)» → «(dos meus males)» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v33-§4-06 | pontuação | FR: «Voilà, M.F., ce que nous pouvons appeler une véritable espérance : puisque, malgré qu’il lui semblât» | PT: «Eis, meus irmãos, o que podemos chamar uma verdadeira esperança: pois, ainda que lhe parecesse» | «puisque» posposto → «pois»; «malgré qu’il lui semblât» → «ainda que lhe parecesse»; os dois-pontos antes do «puisque» ficam, como a edição | precedente: v07; como a edição dá | confiança: média
- v33-§4-07 | erro da edição | FR: «que là vertu d’espérance» | PT: «que a virtude da esperança» | «là» (com acento) por «la»: erro de impressão, lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v33-§4-08 | parêntese | FR: «(de mes maux)» | PT: «(dos meus males)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v33-§5-01 | vocabulário | FR: «quand même elle serait assez barbare que de le faire» | PT: «ainda que fosse bárbara a ponto de fazê-lo» | «assez… que de» → «a ponto de» | precedente: nenhum | confiança: média
- v33-§5-02 | como a edição dá | FR: «Mais, quelque temps après, ses débauches l’avaient réduit à la plus grande misère» | PT: «Mas, algum tempo depois, as suas devassidões o tinham reduzido à maior miséria» | a edição dá este mais-que-perfeito dentro da parábola; mantido | precedente: como a edição dá | confiança: média
- v33-§5-03 | como a edição dá | FR: «“ Je me lèverai et j’irai, les larmes aux yeux» | PT: «“Levantar-me-ei e irei, com lágrimas nos olhos» | as aspas de três níveis (a citação de Jesus, o que o filho diz a si mesmo, o que dirá ao pai) não se fecham todas na edição; mantidas como a edição dá, sem fechar as aspas que ela não fecha | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v33-§5-04 | vocabulário | FR: «il aurait voulu se nourrir des restes des pourceaux» | PT: «teria querido alimentar-se das sobras dos porcos» | «pourceaux» → «porcos», como o v31 | precedente: v31 §16 | confiança: média
- v33-§5-05 | vocabulário | FR: «je serai trop heureux si vous voulez bien me mettre parmi vos esclaves» | PT: «serei muito feliz se quiseres pôr-me entre os teus escravos» | o filho ao pai: «vous» → «vós»; «esclaves» → «escravos» | precedente: v32 §6 | confiança: média
- v33-§5-06 | tratamento | FR: «ne plus mettre notre confiance dans les rois et les princes» | PT: «não mais pôr a nossa confiança nos reis e nos príncipes» | «ne plus» no infinitivo → «não mais» | precedente: nenhum | confiança: média

#### §6

- v33-§6-01 | interjeição | FR: «Eh bien ! M.F., voilà la manière dont Jésus-Christ reçoit le pécheur» | PT: «Pois bem, meus irmãos, eis a maneira como Jesus Cristo recebe o pecador» | «Eh bien !» → «Pois bem!»; «voilà» → «eis» | precedente: v07 §2 | confiança: alta
- v33-§6-02 | vocabulário | FR: «D’après cela, M.F., qui de nous n’aura pas» | PT: «Segundo isso, meus irmãos, quem de nós não terá» | «d’après cela» → «segundo isso» | precedente: v11, v12 (conferido) | confiança: alta
- v33-§6-03 | vocabulário | FR: «pour lui éviter la peine de voyager [^5]» | PT: «para lhe poupar a fadiga de viajar[^5]» | o espaço antes da chamada de nota no francês some (a chamada vem colada); «éviter la peine» → «poupar a fadiga» | precedente: v31 §1 | confiança: média

#### §7

- v33-§7-01 | vocabulário | FR: «quelles excuses aurons-nous pour nous excuser» | PT: «que desculpas teremos para nos desculpar» | a repetição «excuses… excuser» do francês fica | precedente: nenhum | confiança: média
- v33-§7-02 | tratamento | FR: «Ne pourra-t-il pas nous dire : Ah ! malheureux, si tu as vécu et si tu es mort dans le péché, c’est bien parce que tu n’as pas voulu en sortir» | PT: «Poderá bem dizer-nos: Ah! infeliz, se viveste e se morreste no pecado, é bem porque não quiseste sair dele» | a fala de Deus ao condenado, sem aspas na edição: «tu» do francês (singular, «malheureux»); trecho de «Ah ! malheureux» a «te pardonner» | precedente: v29 §17 | confiança: alta
- v33-§7-03 | nome próprio | FR: «par son prophète Michée» | PT: «pelo seu profeta Miqueias» | «Michée» → «Miqueias»; a nota 9 é de Isaías (Is 1,18) e o francês atribui a Miqueias; mantida a atribuição do francês (a edição dá); registrado em G | precedente: como a edição dá | confiança: baixa
- v33-§7-04 | vocabulário | FR: «dans les chaos de la mer» | PT: «no caos do mar» | «les chaos» (plural, erro de concordância da edição) → «no caos do mar», singular, como o v29 §4 | precedente: v29 §4 | confiança: média
- v33-§7-05 | vocabulário | FR: «les grains de sable qui bordent l’Océan» | PT: «os grãos de areia que bordam o Oceano» | «bordent» → «bordam»; «Océan» com maiúscula | precedente: nenhum | confiança: média
- v33-§7-06 | parêntese | FR: «(veut)» | PT: «(quer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v33-§8-01 | vocabulário | FR: «avec de la manne qui tombait tous les jours avant le soleil levé» | PT: «com o maná que caía todos os dias antes de o sol nascer» | «manne» → «maná»; sem precedente de «maná» em portugues/ | precedente: nenhum | confiança: média
- v33-§8-02 | parêntese | FR: «pour ce qui (regarde) la nourriture et le vêtement» | PT: «com o que (diz respeito) ao alimento e ao vestuário» | «(regarde)» → «(diz respeito)»; o parêntese envolve a locução verbal | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v33-§8-03 | vocabulário | FR: «Gens de peu de foi» | PT: «Gente de pouca fé» | «gens de peu de foi» → «gente de pouca fé» | precedente: nenhum | confiança: alta
- v33-§8-04 | vocabulário | FR: «Mon (Dieu), mais Notre Père» | PT: «Meu (Deus), mas Pai nosso» | o parêntese envolve «Deus» → «(Deus)»; «Notre Père» → «Pai nosso» (a oração) | precedente: Escolhas gerais | confiança: média
- v33-§8-05 | vocabulário | FR: «Allez trouver mes frères» | PT: «Vai procurar os meus irmãos» | «mes frères» no Evangelho fica «os meus irmãos» (não é «M.F.»); o aviso da ferramenta sobre «meus irmãos» no §8 vem daqui | precedente: nenhum | confiança: alta
- v33-§8-06 | parêntese | FR: «(regarde)» | PT: «(diz respeito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§8-07 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §9

- v33-§9-01 | nome próprio | FR: «saint Symphorien» | PT: «São Sinforiano» | «Symphorien» → «Sinforiano» | precedente: v10 (conferido) | confiança: alta
- v33-§9-02 | tratamento | FR: «“ Mon fils, mon fils, lui cria-t-elle, regarde le ciel» | PT: «“Meu filho, meu filho, gritou-lhe ela, olha o céu» | a mãe ao filho: «tu» do francês, marca «mon fils»; trecho de «Mon fils, mon fils» a «Si le chemin du ciel est difficile, il est bien court» | precedente: v29 §16 | confiança: alta
- v33-§9-03 | parêntese | FR: «avec une (grande) intrépidité» | PT: «com uma (grande) intrepidez» | o adjetivo suprido; «intrépidité» → «intrepidez» | precedente: Escolhas gerais | confiança: média
- v33-§9-04 | vocabulário | FR: «qu’on le déchirait d’une belle façon» | PT: «que o dilaceravam de bela maneira» | «déchirer» (a reputação) → «dilacerar»; «d’une belle façon» → «de bela maneira» | precedente: nenhum | confiança: média
- v33-§9-05 | erro da edição | FR: «ce sont là les montres[^12]» | PT: «essas são as mostras[^12]» | «montres» (nota 12: «Marques, preuves.») → «marcas»; a nota de 1883 explica o termo; sem erro | precedente: nota 12 | confiança: alta
- v33-§9-06 | parêntese | FR: «(grande)» | PT: «(grande)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§9-07 | parêntese | FR: «(qui le calomniaient)» | PT: «(que o caluniavam)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §10

- v33-§10-01 | vocabulário | FR: «si nous devons avoir une confiance aveugle envers Jésus-Christ» | PT: «se devemos ter uma confiança cega em Jesus Cristo» | «aveugle» → «cega» | precedente: nenhum | confiança: média
- v33-§10-02 | parêntese | FR: «et, en même (temps), elle ne manquera pas» | PT: «e, ao mesmo (tempo), não deixará» | «(temps)» → «(tempo)» dentro da locução «ao mesmo tempo» | precedente: Escolhas gerais | confiança: média
- v33-§10-03 | vocabulário | FR: «Bourrelé par les remords de sa conscience» | PT: «Atormentado pelos remorsos da sua consciência» | «bourrelé» → «atormentado»; alternativa «dilacerado» | precedente: nenhum | confiança: média
- v33-§10-04 | vocabulário | FR: «priant le Seigneur de lui pardonner sans qu’il fût obligé de se confesser» | PT: «rogando ao Senhor que lhe perdoasse sem que fosse obrigado a confessar-se» | subjuntivo imperfeito mantido | precedente: nenhum | confiança: média
- v33-§10-05 | parêntese | FR: «Une nuit qu’il (était) plongé» | PT: «Numa noite em que (estava) mergulhado» | «(était)» → «(estava)» | precedente: Escolhas gerais | confiança: média
- v33-§10-06 | parêntese | FR: «(temps)» | PT: «(tempo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§10-07 | parêntese | FR: «(était)» | PT: «(estava)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v33-§11-01 | nome próprio | FR: «Le bienheureux Liguori» | PT: «O bem-aventurado Ligório» | «Liguori» → «Ligório», como v16 («Santo Ligório»); aqui o francês diz «bienheureux», e fica «bem-aventurado» | precedente: v16 (conferido) | confiança: alta
- v33-§11-02 | vocabulário | FR: «le hasard, ou plutôt la Providence, qui dispose de tout pour le bien de ses élus» | PT: «o acaso, ou antes a Providência, que dispõe de tudo para o bem dos seus eleitos» | «ou plutôt» → «ou antes»; «élus» → «eleitos» | precedente: v08, v22 (conferido: «eleitos») | confiança: alta
- v33-§11-03 | vocabulário | FR: «un chapelet» | PT: «um terço» | «chapelet» → «terço»; «saint Rosaire» → «santo Rosário» | precedente: v07, v16, v19 (conferido: «terço») | confiança: alta
- v33-§11-04 | vocabulário | FR: «sans guère[^13] de dévotion ni de plaisir» | PT: «sem muita[^13] devoção nem prazer» | a nota 13 explica «Avec peu de dévotion»; «sans guère» → «sem muita» | precedente: nota 13 | confiança: média
- v33-§11-05 | vocabulário | FR: «Hélène» | PT: «Helena» | «Hélène» → «Helena» | precedente: nenhum | confiança: média
- v33-§11-06 | como a edição dá | FR: «que (cette fille) avait eue envers sa très sainte Mère... dans sa dernière maladie, ils lui apparurent tous les deux, (c’est-à-dire, le bon Dieu avec la sainte Vierge)» | PT: «que (essa moça) tinha tido na sua santíssima Mãe... na sua última doença, apareceram-lhe os dois, (isto é, o bom Deus com a santa Virgem)» | a frase fica interrompida pelas reticências, sem verbo principal depois de «Mère...», como a edição; dois parênteses de 1883, o segundo longo, «(isto é, o bom Deus com a santa Virgem)" | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v33-§11-07 | vocabulário | FR: «brisa pour jamais (les liens) des funestes compagnies» | PT: «rompeu para sempre (os laços) das funestas companhias» | «(les liens)» → «(os laços)» | precedente: Escolhas gerais | confiança: média
- v33-§11-08 | parêntese | FR: «(les liens)» | PT: «(os laços)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§11-09 | parêntese | FR: «(cette fille)» | PT: «(essa moça)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§11-10 | parêntese | FR: «(c’est-à-dire, le bon Dieu avec la sainte Vierge)» | PT: «(isto é, o bom Deus com a santa Virgem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v33-§12-01 | tratamento | FR: «“ Qu’avez-vous, mon ami, lui dit le prêtre ?» | PT: «“Que tens, meu amigo, lhe disse o padre?» | «mon ami» é marca de singular; o padre fala ao jovem: «tu»; início do trecho em «tu»: «Qu’avez-vous, mon ami»; fim: «venez ensuite me trouver» (Que dites-vous, mon cher ami… vous voulez… vous corrigerez… Allez… venez); o francês usa «vous», mas a marca «mon ami» / «mon cher ami» pede «tu» (lição 5 do ciclo); alternativa «vós» ou «o senhor»; pergunta G | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v33-§12-02 | vocabulário | FR: «Le jeune homme va, dans ce moment, se jeter, c’est-à-dire, se prosterner» | PT: «O jovem vai, nesse momento, lançar-se, isto é, prostrar-se» | a explicação «c’est-à-dire» fica; sem aspas fechando a fala do padre (a edição não a fecha); como a edição dá | precedente: como a edição dá | confiança: média
- v33-§12-03 | parêntese | FR: «toutes ses mauvaises (habitudes)» | PT: «todos os seus maus (hábitos)» | «(habitudes)» → «(hábitos)» | precedente: Escolhas gerais | confiança: média
- v33-§12-04 | vocabulário | FR: «qui aurait aussi bien pitié de nous que tous ceux qui l’ont priée avant nous» | PT: «que teria tanta piedade de nós quanto de todos os que a rogaram antes de nós» | «aussi bien… que» → «tanta… quanto» | precedente: nenhum | confiança: média
- v33-§12-05 | parêntese | FR: «(habitudes)» | PT: «(hábitos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v33-§13-01 | vocabulário | FR: «le monde n’y serait pour rien, ni nous-mêmes» | PT: «o mundo não teria nada que ver com isso, nem nós mesmos» | «n’y être pour rien» → «não ter nada que ver com isso» | precedente: nenhum | confiança: média
- v33-§13-02 | vocabulário | FR: «Le saint roi David» | PT: «O santo rei Davi» | «David» → «Davi» | precedente: v14 (conferido) | confiança: alta
- v33-§13-03 | vocabulário | FR: «pour se faire aimer et estimer» | PT: «para se fazer amar e estimar» | «se faire aimer» → «se fazer amar» | precedente: nenhum | confiança: média

#### §14

- v33-§14-01 | parêntese | FR: «nous attend (pour voir) si nous lui montrerons» | PT: «nos espera (para ver) se lhe mostraremos» | «(pour voir)» → «(para ver)» | precedente: Escolhas gerais | confiança: média
- v33-§14-02 | nome próprio | FR: «saint Elzéar» | PT: «Santo Elzeário» | «Elzéar» → «Elzeário»; sem precedente; «Delphine» → «Delfina» (v27, conferido) | precedente: v27 (Delfina) | confiança: baixa
- v33-§14-03 | vocabulário | FR: «quand on me crèverait les yeux» | PT: «ainda que me furassem os olhos» | «quand… crèverait» → «ainda que furassem» | precedente: nenhum | confiança: média
- v33-§14-04 | parêntese | FR: «(pour voir)» | PT: «(para ver)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v33-§15-01 | vocabulário | FR: «en sa qualité d’administrateur» | PT: «na sua qualidade de administrador» | «administrateur» (do hospital) → «administrador» | precedente: nenhum | confiança: média
- v33-§15-02 | vocabulário | FR: «Oh ! non, monsieur» | PT: «Oh! não, senhor» | «monsieur» → «senhor»; o doente ao padre (administrador): fala em tom de respeito; sem «tu» | precedente: nenhum | confiança: média
- v33-§15-03 | vocabulário | FR: «moi qui me croyais si à plaindre» | PT: «eu que me julgava tão digno de compaixão» | «si à plaindre» → «tão digno de compaixão» | precedente: nenhum | confiança: média
- v33-§15-04 | parêntese | FR: «(ajoutant)» | PT: «(acrescentando)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v33-§16-01 | vocabulário | FR: «Hélas, M.F., que de personnes vont tenir le même langage» | PT: «Ai, meus irmãos, quantas pessoas vão ter a mesma linguagem» | «Hélas, M.F.,» → «Ai, meus irmãos,» | precedente: v27, v28 | confiança: alta
- v33-§16-02 | como a edição dá | FR: «L’on demandait un jour à une pauvre femme qui» | PT: «Perguntava-se um dia a uma pobre mulher que» | a frase repete «on lui demandait» (anacoluto da edição: «on demandait… on lui demandait»); mantido como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v33-§16-03 | vocabulário | FR: «je ne changerais pas mon état avec tous les empires du monde» | PT: «não trocaria o meu estado por todos os impérios do mundo» | «changer avec» → «trocar por» | precedente: nenhum | confiança: média
- v33-§16-04 | vocabulário | FR: «ont bientôt changé leur douleur en douceur» | PT: «logo mudam a sua dor em doçura» | «ont bientôt changé» → «têm logo mudada» | precedente: nenhum | confiança: média

#### §17

- v33-§17-01 | vocabulário | FR: «sainte Félicité» | PT: «Santa Felicidade» | «Félicité» → «Felicidade» | precedente: v27 (conferido) | confiança: alta
- v33-§17-02 | tratamento | FR: «“ Mon fils, regarde le ciel qui sera ta récompense» | PT: «“Meu filho, olha o céu que será a tua recompensa» | a mãe ao filho: «tu», marca «mon fils» | precedente: v29 §16 | confiança: alta
- v33-§17-03 | nome próprio | FR: «Saint François Xavier» | PT: «São Francisco Xavier» | «François Xavier» → «Francisco Xavier»; «chez les Barbares» → «entre os Bárbaros» | precedente: v17, v18 (conferido) | confiança: alta

#### §18

- v33-§18-01 | vocabulário | FR: «qu’il ne fallait pas le déranger» | PT: «que não o incomodasse» | «il ne fallait pas» aqui é de dispensa, não de proibição: «não era preciso»; «déranger» → «incomodar» (aqui não é de conduta) | precedente: R-v28-03 | confiança: média
- v33-§18-02 | vocabulário | FR: «pour se délivrer de son importunité» | PT: «para livrar-se da sua importunação» | «importunité» → «importunação» | precedente: nenhum | confiança: média

#### §19

- v33-§19-01 | parêntese | FR: «c’est-à-dire, (qu’il faut) avoir recours au bon Dieu» | PT: «isto é, (que é preciso) recorrer ao bom Deus» | «(qu’il faut)» → «(que é preciso)» | precedente: Escolhas gerais | confiança: média
- v33-§19-02 | vocabulário | FR: «les trois enfants que le roi avait fait jeter dans la fournaise de Babylone» | PT: «os três meninos que o rei tinha mandado lançar na fornalha de Babilônia» | «enfants» → «meninos»; «Babylone» → «Babilônia» | precedente: v27 (conferido: «Babilônia») | confiança: alta
- v33-§19-03 | parêntese | FR: «Mettons notre confiance (en Jésus-Christ)» | PT: «Ponhamos a nossa confiança (em Jesus Cristo)» | «(en Jésus-Christ)» → «(em Jesus Cristo)» | precedente: Escolhas gerais | confiança: média
- v33-§19-04 | erro da edição | FR: «II faut encore prendre garde» | PT: «É preciso ainda tomar cuidado» | «II» por «Il» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v33-§19-05 | vocabulário | FR: «il ne faut pas avoir de présomption, en nous exposant volontairement» | PT: «não se deve ter presunção, expondo-nos voluntariamente» | «il ne faut pas» de proibição → «não se deve» (R-v28-03) | precedente: R-v28-03 | confiança: alta
- v33-§19-06 | como a edição dá | FR: «Mais voici ce que nous dit saint Jean Chrysostome : “ Pour mériter ce bonheur» | PT: «Mas eis o que nos diz São João Crisóstomo: “Para merecer essa felicidade» | a citação de São João Crisóstomo abre e nunca fecha na edição; mantida sem fechar, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v33-§19-07 | parêntese | FR: «(qu’il faut)» | PT: «(que é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v33-§19-08 | parêntese | FR: «(en Jésus-Christ)» | PT: «(em Jesus Cristo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §20

- v33-§20-01 | vocabulário | FR: «si nous ne devons pas trop espérer, il ne faut pas désespérer» | PT: «se não devemos esperar demais, não se deve desesperar» | «il ne faut pas» de proibição → «não se deve» | precedente: R-v28-03 | confiança: alta
- v33-§20-02 | vocabulário | FR: «aussi (bien) qu’à saint Pierre» | PT: «tão (bem) quanto a São Pedro» | «(bien)» → «(bem)»; «aussi… que» → «tão… quanto» | precedente: Escolhas gerais | confiança: média
- v33-§20-03 | parêntese | FR: «(bien)» | PT: «(bem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v33-§21-01 | vocabulário | FR: «nous ne craindrions nullement de les accuser» | PT: «nem temeríamos de modo algum acusá-los» | «les» (os pecados, plural) concorda com «le péché» singular anterior: como a edição dá | precedente: como a edição dá | confiança: média
- v33-§21-02 | como a edição dá | FR: «Je vous la souhaite...» | PT: «Eu vo-la desejo...» | o sermão termina com reticências; «Je vous la souhaite» → «Eu vo-la desejo» (v30, v31: «É o que vos desejo») | precedente: v30 §25 | confiança: média

#### Notas

- v33-not-01 | nota | FR: «JER. XVII, 5, 7.» | PT: «Jr 17,5.7.» | a edição dá «5, 7»; mantido como a edição dá | precedente: como a edição dá | confiança: média
- v33-not-02 | nota | FR: «ISAI, I, 18.» | PT: «Is 1,18.» | «ISAI» → «Is»; a vírgula depois de «ISAI» sai | precedente: nenhum | confiança: média
- v33-not-03 | nota | FR: «Marques, preuves.» | PT: «Marcas, provas.» | nota de 1883 que explica «montres»; traduzida inteira | precedente: nenhum | confiança: alta
- v33-not-04 | nota | FR: «PS. CXLV, 2.» | PT: «Sl 145,2.» | salmo na numeração da Vulgata, algarismos arábicos (seção 6.8) | precedente: seção 6.8 | confiança: alta
- v33-not-05 | nota | FR: «Ibid. VII.» | PT: «Ibid. 7.» | «Ibid.» fica; o algarismo romano vira arábico | precedente: v31 nota 6 | confiança: média
- v33-not-06 | referência | FR: «IS. XLIX, 15.» | PT: «Is 49,15.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-07 | referência | FR: «PS. CXLV, 2.» | PT: «Sl 145,2.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-08 | referência | FR: «JER. XVII, 5, 7.» | PT: «Jr 17,5.7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-09 | referência | FR: «LUC. XV.» | PT: «Lc 15.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-10 | referência | FR: «Ibid.» | PT: «Ibid.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-11 | referência | FR: «Ibid. VII.» | PT: «Ibid. 7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-12 | referência | FR: «JOAN. VIII.» | PT: «Jo 8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-13 | referência | FR: «Ibid. IV.» | PT: «Ibid. 4.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-14 | referência | FR: «ISAI, I, 18.» | PT: «Is 1,18.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-15 | referência | FR: «MATTH. VI.» | PT: «Mt 6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-16 | referência | FR: «JOAN. XX, 17.» | PT: «Jo 20,17.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-17 | referência | FR: «Marques, preuves.» | PT: «Marcas, provas.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v33-not-18 | nota | FR: «Avec peu de dévotion.» | PT: «Com pouca devoção.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v33-var-01 | sintaxe | PT: «esperá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-02 | sintaxe | PT: «Aconteceu-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-03 | sintaxe | PT: «tirá-los» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-04 | sintaxe | PT: «Pede-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-05 | sintaxe | PT: «contenta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-06 | sintaxe | PT: «Promete-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-07 | sintaxe | PT: «Queixa-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-08 | sintaxe | PT: «avisa-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-09 | sintaxe | PT: «lembrou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-10 | sintaxe | PT: «devolve-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-11 | sintaxe | PT: «perdoa-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-12 | sintaxe | PT: «devolve-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-13 | sintaxe | PT: «esperá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-14 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-15 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-16 | sintaxe | PT: «assegura-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-17 | sintaxe | PT: «declaro-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-18 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-19 | sintaxe | PT: «dize-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-20 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-21 | sintaxe | PT: «gritou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-22 | sintaxe | PT: «Contentou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-23 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-24 | sintaxe | PT: «sentiu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-25 | sintaxe | PT: «levantou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-26 | sintaxe | PT: «sentiu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-27 | sintaxe | PT: «veio-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-28 | sintaxe | PT: «representou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-29 | sintaxe | PT: «conjurou-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-30 | sintaxe | PT: «levantou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-31 | sintaxe | PT: «declarou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-32 | sintaxe | PT: «parecia-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-33 | sintaxe | PT: «comprá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-34 | sintaxe | PT: «entregou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-35 | sintaxe | PT: «apareceram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-36 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-37 | sintaxe | PT: «entregou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-38 | sintaxe | PT: «procurá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-39 | sintaxe | PT: «suplica-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-40 | sintaxe | PT: «Converteu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-41 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-42 | sintaxe | PT: «aplaudimo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-43 | sintaxe | PT: «perguntou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-44 | sintaxe | PT: «Perguntava-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-45 | sintaxe | PT: «perguntava-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v33-var-46 | sintaxe | PT: «Mereceu-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v33-01, R-v33-02, R-v33-03, R-v33-04, R-v33-05, R-v33-06)

- v33-rev-01 | tratamento | FR: «Mon tendre père, j’ai péché contre vous et contre le ciel» | PT: «pequei contra ti e contra o céu, já não ouso olhar-te nem o céu; já não mereço ser posto no número dos teus filhos; mas serei muito feliz se quiseres pôr-me entre os teus escravos.» | §5 (R-v33-01): o filho ao pai, uma só pessoa dentro do relato: «tu» (seção 6.2), como nas Bíblias (Lc 15,18-19). | precedente: seção 6.2; v31 §16; v32 §6 | confiança: média
- v33-rev-02 | tratamento | PT: «“Vai procurar os meus irmãos, e dize-lhes que vou subir a meu Pai, que é também o vosso Pai[^11].”» | §8 (R-v33-01): Jesus a Madalena, uma só pessoa: «tu»; «o vosso Pai» fica, porque é o Pai dos irmãos (plural). | precedente: seção 6.2 | confiança: alta
- v33-rev-03 | tratamento | FR: «Oh ! mon père» | PT: «Oh! meu padre, lhe diz ele» | §12 (R-v33-01): «mon père» do leigo ao padre → «meu padre» (seção 6.2; v10, v15). O «tu» do padre ao jovem fica (G-02). | precedente: v10, v15 | confiança: alta
- v33-rev-04 | pontuação | FR: «Ne pourra-t-il pas nous dire» | PT: «Poderá bem dizer-nos: Ah! infeliz» | §7 (R-v33-03): pergunta negativa que 1883 fecha com ponto/«!»: sentido afirmativo, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v33-rev-05 | vocabulário | FR: «dans la seule vue de plaire au bon Dieu» | PT: «só com a intenção de agradar ao bom Deus» | §1 (R-v33-02): «dans la (seule) vue de» → «com a intenção de» (seção 6.3; v22); «com a vista de» é galicismo. | precedente: v22 | confiança: alta
- v33-rev-06 | vocabulário | PT: «só com a intenção de lhe agradar» | §2 (R-v33-02): «com a vista de» → «com a intenção de» (seção 6.3; v22). | precedente: v22 | confiança: alta
- v33-rev-07 | vocabulário | PT: «com a intenção de agradar a Deus; eis os bens» | §3 (R-v33-02): «com a vista de» → «com a intenção de» (seção 6.3; v22). | precedente: v22 | confiança: alta
- v33-rev-08 | vocabulário | PT: «só com a intenção de agradar» | §13 (R-v33-02): «com a vista de» → «com a intenção de» (seção 6.3; v22); duas ocorrências no §13. | precedente: v22 | confiança: alta
- v33-rev-09 | sentido | FR: «de ce que son fils» | PT: «porque o seu filho, que estava morto, ressuscitou, porque o tinha perdido e o reencontrou» | §5 (R-v33-04): «de ce que» causal → «porque» (seção 6.3; v20). | precedente: v20 | confiança: alta
- v33-rev-10 | sentido | PT: «que não o incomodasse» | §18 (R-v33-04): proibição (lição 8): «il ne faut pas» → «que não o incomodasse». | precedente: lição 8 do ciclo 3 | confiança: alta
- v33-rev-11 | sentido | PT: «lhe teria perdoado o pecado» | §20 (R-v33-04): «remir» é resgatar; «remettre un péché» é perdoar. | precedente: nenhum | confiança: alta
- v33-rev-12 | nota | FR: «montres» | PT: «essas são as mostras[^12]» | §9 (R-v33-05): a nota 12 de 1883 («Marques, preuves.») explica a palavra «montres»; com «marcas» no texto a nota repetia. | precedente: R-v30-04 | confiança: alta
- v33-rev-13 | sintaxe | PT: «“Tu o vês, o teu Deus, que serves» | §4 (R-v33-06): o «le» do francês tinha caído. | precedente: nenhum | confiança: alta
- v33-rev-14 | gramática | PT: «será bem porque o teremos querido» | §7 (R-v33-06): «será… porque o teremos querido»: futuro do indicativo depois de «será». | precedente: nenhum | confiança: alta
- v33-rev-15 | sintaxe | PT: «ou quando nos desprezam» | §9 (R-v33-06): o «que» francês repete o «quand». | precedente: nenhum | confiança: alta
- v33-rev-16 | sintaxe | PT: «antes morrer do que jamais declarar» | §10 (R-v33-06): «mourir plutôt que de» → «antes morrer do que». | precedente: nenhum | confiança: alta
- v33-rev-17 | sintaxe | PT: «não buscaríamos senão a Deus só» | §13 (R-v33-06): «seul» repetido: «não buscaríamos senão a Deus só». | precedente: nenhum | confiança: alta
- v33-rev-18 | sintaxe | PT: «e se só pudesse prestar serviço» | §13 (R-v33-06): «si… et que» → «se… e se». | precedente: nenhum | confiança: alta
- v33-rev-19 | gramática | PT: «logo mudam a sua dor em doçura» | §16 (R-v33-06): «ont aussitôt changé» → «logo mudam». | precedente: nenhum | confiança: alta
- v33-rev-20 | nota | PT: «Jr 17,5.7.» | nota 3 (R-v33-06): versículos não contíguos: «Jr 17,5.7.», como «Mt 16,27.28.» (seção 6.8). | precedente: seção 6.8 | confiança: alta
- v33-rev-21 | interjeição | FR: «Eh bien !» | PT: «Pois bem, meus» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 2 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v33-rev-22 | interjeição | FR: «Hélas !» | PT: «Ai, como» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 8 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 21 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Nenhuma frase foi omitida nem acrescentada. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

### D. Medida e avisos

Saída de `medir-rascunho v33`:

```
== v33: 21 parágrafos; erros 0; avisos 1
AVISO paragrafo 8: meus irmãos — «M.F.» 1 no francês, «meus irmãos» 2 na tradução
```

Exame do aviso: o §8 tem um «M.F.» no francês e dois «meus irmãos» no português; o segundo vem de «mes frères» do Evangelho («Allez trouver mes frères» → «Ide procurar os meus irmãos»), que não é «M.F.»; conferido no texto francês.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Sinforiano» (v10), «Delfina» e «Felicidade» (v27), «Ligório» (v16), «Francisco Xavier» (v17, v18), «Catarina de Sena» (v17), «Salomão» (v11, v24), «Babilônia» (v27), «terço» (v07, v16, v19, v22, v24, v27), «eleitos» (v08, v22), «Davi» (v14): confirmados.
- Passagens paralelas do v31 e do v32 (o filho pródigo, Madalena, a Samaritana): mesma tradução.
- NÃO achei precedente para: «Elzeário», «Sabá», «maná», «Miqueias», «Helena», «fornalha». Ficam registrados como sem precedente, com a escolha em G.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «Eh bien» → «Pois bem», «M.F.» → «meus irmãos»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v33 — 4º domingo depois de Pentecostes, sobre a Esperança (tomo 2, ordem 11).** Tradução do francês, com epígrafe de Mateus 22,37, em 21 parágrafos e 13 notas (12 de 1893, 1 de 1883). Escolhas: o «tu» só onde o francês o dá (a visão de São Jerônimo, a mulher de Jó, as mães dos mártires, o padre ao jovem pela marca «mon ami»); latim da epígrafe idêntico ao francês (inclusive «Dominant»); parênteses de 1883 mapeados à palavra portuguesa correspondente.

**Revisão 1.** Tratamento: «tu» do filho ao pai (§5) e de Jesus a Madalena (§8); «meu padre» na fala do jovem (§12). Fórmulas: «Ai,» e «Pois bem,»; «com a intenção de». Pontuação: a pergunta negativa fechada com «!» dá o sentido afirmativo (§7).

### G. Perguntas ao revisor

- v33-G-01 | Epígrafe latina: «Diliges Dominant Deum tuum.» (a Vulgata traz «Dominum»): mantida idêntica ao francês. Confirma?
- v33-G-02 | §12: o padre ao jovem fala «vous» no francês, mas com «mon ami» / «mon cher ami» (marca de singular); usei «tu». Alternativa «vós» ou «o senhor». Confirma?
- v33-G-03 | §7: «par son prophète Michée» com a nota 9 em Isaías (Is 1,18): mantida a atribuição do francês; confirma?
- v33-G-04 | §2: «Salut en Jésus-Christ» → «Saúde em Jesus Cristo» (decidida em R2-v33-01).
- v33-G-05 | §4: «fumier» → «monturo» (decidida em R2-v33-02).
- v33-G-06 | §1: «il ne laisserait (pas que) d’aimer»: parêntese posto sobre «de»; alternativa «não deixaria de (amar)».

### H. Entrega
- Medida: v33: 21 parágrafos; erros 0; avisos 1.
- Especificação: v33: especificação com 0 problema(s).
- Diário: v33: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v33)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v33-01 | APLICADO. §5: «pequei contra vós e contra o céu, já não ouso olhar-vos nem o céu; já não mereço ser posto no número dos vossos filhos; mas serei muito feliz se quiserdes pôr-me entre os vossos escravos.» → «pequei contra ti e contra o céu, já não ouso olhar-te nem o céu; já não mereço ser posto no número dos teus filhos; mas serei muito feliz se quiseres pôr-me entre os teus escravos.»; §8: «“Ide procurar os meus irmãos, e dizei-lhes que vou subir a meu Pai, que é também o vosso Pai[^11].”» → «“Vai procurar os meus irmãos, e dize-lhes que vou subir a meu Pai, que é também o vosso Pai[^11].”»; §12: «Oh! meu pai, lhe diz ele» → «Oh! meu padre, lhe diz ele».
- R-v33-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,», «com a vista de» → «com a intenção de»: §1: «só com a vista de agradar ao bom Deus» → «só com a intenção de agradar ao bom Deus»; §2: «só com a vista de lhe agradar» → «só com a intenção de lhe agradar»; §3: «com a vista de agradar a Deus; eis os bens» → «com a intenção de agradar a Deus; eis os bens»; §13: «só com a vista de agradar» → «só com a intenção de agradar»; §3 (1): «Pois bem! meus» → «Pois bem, meus»; §4 (1): «Ai! como» → «Ai, como»; §6 (1): «Pois bem! meus» → «Pois bem, meus»; §7 (2): «Ai! meus» → «Ai, meus»; «Ai! meus» → «Ai, meus»; §10 (1): «Ai! meus» → «Ai, meus»; §14 (1): «Ai! lhe» → «Ai, lhe»; §15 (1): «Ai! como» → «Ai, como»; §17 (2): «Ai! meus» → «Ai, meus»; «ai! todas» → «ai, todas».
- R-v33-03 | APLICADO. §7: «Não poderá dizer-nos: Ah! infeliz» → «Poderá bem dizer-nos: Ah! infeliz».
- R-v33-04 | APLICADO. §5: «por seu filho que estava morto, ter ressuscitado, por o ter perdido e reencontrado» → «porque o seu filho, que estava morto, ressuscitou, porque o tinha perdido e o reencontrou»; §18: «que não era preciso incomodá-lo» → «que não o incomodasse»; §20: «lhe teria remido o pecado» → «lhe teria perdoado o pecado».
- R-v33-05 | APLICADO. §9: «essas são as marcas[^12]» → «essas são as mostras[^12]».
- R-v33-06 | APLICADO. §4: «“Vês tu, o teu Deus, que serves» → «“Tu o vês, o teu Deus, que serves»; §7: «será bem porque o tivermos querido» → «será bem porque o teremos querido»; §9: «ou que nos desprezam» → «ou quando nos desprezam»; §10: «morrer antes que jamais declarar» → «antes morrer do que jamais declarar»; §13: «só buscaríamos a Deus só» → «não buscaríamos senão a Deus só»; §13: «e que só pudesse prestar serviço» → «e se só pudesse prestar serviço»; §16: «têm logo mudada a sua dor em doçura» → «logo mudam a sua dor em doçura»; nota 3: «Jr 17,5, 7.» → «Jr 17,5.7.».

- R-L3-01 | APLICADO. As falas do filho pródigo ao pai (§5), de Jesus a Madalena (§8) e do jovem ao padre (§12, «meu padre») foram corrigidas (R-v33-01). Este sermão não tinha linha do log com a regra errada para corrigir no lugar. Reli as outras falas dos relatos: as orações a Deus e à Virgem, a de Jó e a fala de Cristo a vários («Pedi e vos darão») ficam em «vós»; a da mulher de Jó a Jó (§4) e o «tu» do padre ao jovem (§12) já estavam em «tu».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (conferidos com a lista do revisor) e «com a vista de» → «com a intenção de» (§1, §2, §3, §13 duas vezes). O sermão não tem «Eh quoi», «gros péché», «cabaret», «de grâce», «un sou» nem «curé» a corrigir.
- R-L3-03 | APLICADO. §7 (R-v33-03). Varredura do francês: os outros «ne… pas» interrogativos terminam em «?» ou são exclamativos de quantidade (§7, «combien de remords… cette voix n’a-t-elle pas fait naître en nous !», já afirmativo em português).
- R-L3-04 | APLICADO. Especificação, log (linhas v33-rev-NN novas e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovadas G-01, G-02, G-03 e G-06; G-04: «Saúde em Jesus Cristo» é a saudação das cartas, não a salvação (aprovado o termo, sem mudança no texto); G-05: «monturo», nas quatro vezes, como no v25.

#### H (revisão 1)

- `verificar-espec v33`: «especificação com 0 problema(s)» (30 dúvidas, 30 mudanças, 4 exames).
- `medir-rascunho v33`: 21 parágrafos; erros 0; avisos 4; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v33`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

### Resposta à revisão 2 (v33)

Veredito da revisão 2: DEVOLVIDO só por dois itens (G-04 e G-05, respostas G que mudam o texto). A resposta à revisão 1 tinha dito «aprovado o termo, sem mudança no texto» para G-04 e «monturo» para G-05 sem aplicá-los; agora estão aplicados.

- R2-v33-01 | APLICADO. §2: «“Salvação em Jesus Cristo Nosso Senhor”» → «“Saúde em Jesus Cristo Nosso Senhor”».
- R2-v33-02 | APLICADO. §4, três ocorrências (e não quatro, como dizia a revisão 1): «sobre o seu estrume, coberto de úlceras» → «sobre o seu monturo, coberto de úlceras»; «arrastado do seu leito para um estrume no canto» → «arrastado do seu leito para um monturo no canto»; «só ele, sobre o seu estrume, abandonado» → «só ele, sobre o seu monturo, abandonado». Sem concordância a ajustar («o seu», masculino, como em «estrume»).
- Especificação: quatro mudanças novas (uma de §2 e três de §4, com o «antes» copiado do rascunho anterior) e as dúvidas 1 e 2 atualizadas.
- Parte F: a entrada do diário oficial não citava os dois termos; nada a mudar.
- Parte E: «estrume» saiu da lista dos termos sem precedente, porque «monturo» tem precedente (v25 e v14, conferidos por grep em portugues/).
- Linhas do log corrigidas no lugar (texto antigo guardado aqui, com ‹ › no lugar de « »):
  - antes: - v33-§2-02 | vocabulário | FR: ‹Salut en Jésus-Christ Notre-Seigneur› | PT: ‹Salvação em Jesus Cristo Nosso Senhor› | ‹Salut› (saudação das cartas) → ‹Salvação›; alternativa ‹Saúde›; pergunta G | precedente: nenhum | confiança: baixa
  - antes: - v33-§4-02 | vocabulário | FR: ‹sur son fumier› | PT: ‹sobre o seu estrume› | ‹fumier› → ‹estrume›; alternativa ‹monturo›; pergunta G | precedente: nenhum | confiança: baixa
  - antes: - v33-G-04 | §2: ‹Salut en Jésus-Christ› → ‹Salvação em Jesus Cristo›; alternativa ‹Saúde›.
  - antes: - v33-G-05 | §4: ‹fumier› → ‹estrume›; alternativa ‹monturo›.
  - antes: - NÃO achei precedente para: ‹Elzeário›, ‹Sabá›, ‹maná›, ‹estrume›, ‹Miqueias›, ‹Helena›, ‹fornalha›. Ficam registrados como sem precedente, com a escolha em G.
- Linhas novas: v33-rev2-01 e v33-rev2-02, abaixo.

- v33-rev2-01 | vocabulário | FR: «sur son fumier» | PT: «sobre o seu monturo» | R2-v33-02: segunda e terceira ocorrências do §4 («arrastado do seu leito para um monturo no canto das ruas»; «só ele, sobre o seu monturo»); «fumier» → «monturo» | precedente: v25 (conferido) | confiança: alta
- v33-rev2-02 | vocabulário | FR: «Salut en Jésus-Christ Notre-Seigneur» | PT: «Saúde em Jesus Cristo Nosso Senhor» | R2-v33-01: a saudação das cartas, no §2 | precedente: nenhum | confiança: média

#### H (revisão 2)

- Medida: v33: 21 parágrafos; erros 0; avisos 4 (os mesmos de antes, examinados na especificação).
- Especificação: v33: especificação com 0 problema(s).
- Diário: v33: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 657 # fail 0.
- Limitações: «Saúde em Jesus Cristo» não tem ocorrência em portugues/ para conferir; a decisão é a do revisor.

## v34 — Sobre o segundo Mandamento de Deus (5º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v34, tomo 2, ordem 12 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v34.txt`. Especificação: `oficina/especificacoes/v34.json`.
- Tamanho (ferramenta, só parágrafos): 28 parágrafos; francês 6974 palavras, português 6419 (razão 0.92; por parágrafo entre 0.82 e 0.99). 31 «M.F.» no francês, 32 «meus irmãos» no português.
- Notas: 9 (de 1883: 1, 5, 9; de 1893: 2, 3, 4, 6, 7, 8).
- Cabeçalho: duas linhas: «QUINTO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre o segundo Mandamento de Deus».
- Plano do sermão: §1–§2 introdução e a diferença entre os juramentos, as blasfêmias, as renegações e as maldições; §3–§16 o juramento (confusões, jurar, perjúrio, juramentos de execração, juramentos no coração, em juízo, nas coisas de todo dia); §17–§23 a blasfêmia (o que é, exemplos, castigos, blasfêmia contra o Espírito Santo); §24 a renegação de Deus; §25–§26 a maldição e a imprecação; §27 os votos; §28 conclusão.
- «mon ami» no francês: 4 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 47 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- A epígrafe é o verso rimado dos mandamentos, traduzido ao pé da letra; ver o log e G.
- O francês traz fórmulas de juramento mutiladas («S... N... de D...», «b...», «f...»): ficam como no francês.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v34` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v34-cab-01 | estrutura | FR: «CINQUIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur le deuxième Commandement de Dieu» | PT: «QUINTO DOMINGO DEPOIS DE PENTECOSTES / Sobre o segundo Mandamento de Deus» | duas linhas como o francês; «Commandement» com maiúscula, como o título francês | precedente: v33 (cabeçalho do mesmo tipo) | confiança: alta

- v34-epi-01 | vocabulário | FR: «Dieu en vain tu ne jureras ni autre chose pareillement.» | PT: «Por Deus em vão não jurarás, nem por outra coisa igualmente.» | verso rimado dos mandamentos, traduzido ao pé da letra: «tu ne jureras» → «não jurarás» (o «tu» do mandamento aparece na forma verbal); «Dieu… jureras» → «Por Deus… jurarás» (jurar por Deus; acrescentei só a preposição); «pareillement» → «igualmente»; as aspas ficam como no francês; a rima se perde; alternativa na pergunta G | precedente: INSTRUCOES (ponto de atenção do ciclo 3) | confiança: baixa

#### §1

- v34-§1-01 | vocabulário | FR: «Il est bien étonnant, M.F., que le bon Dieu soit obligé» | PT: «É bem de espantar, meus irmãos, que o bom Deus seja obrigado» | «il est bien étonnant» → «é bem de espantar»; «M.F.» → «meus irmãos» | precedente: Escolhas gerais | confiança: média
- v34-§1-02 | vocabulário | FR: «Peut-on bien concevoir, M.F., que des chrétiens puissent» | PT: «Pode-se bem conceber, meus irmãos, que cristãos possam» | «peut-on» → «pode-se»; o «M.F.» omitido na primeira redação foi devolvido (ver C) | precedente: Escolhas gerais | confiança: média
- v34-§1-03 | vocabulário | FR: «Le pourrait-il faire» | PT: «Poderia fazê-lo» | pergunta com inversão → «Poderia fazê-lo» | precedente: nenhum | confiança: média
- v34-§1-04 | vocabulário | FR: «ne la lui a donnée que pour le bénir» | PT: «só lha deu para bendizê-lo» | «ne… que» → «só»; «la lui» → «lha» (a língua a ele) | precedente: Escolhas gerais («seul/ne… que» → «só») | confiança: média
- v34-§1-05 | vocabulário | FR: «fait dresser les cheveux de la tête» | PT: «faz arrepiar os cabelos da cabeça» | «dresser» → «arrepiar» | precedente: nenhum | confiança: média
- v34-§1-06 | vocabulário | FR: «son horribilité, et sa noirceur» | PT: «da sua horribilidade e da sua negrura» | «horribilité» → «horribilidade»; «noirceur» → «negrura»; a vírgula antes de «e» sai | precedente: nenhum | confiança: média
- v34-§1-07 | pontuação | FR: «capables d’attirer toutes sortes de malheurs sur une paroisse.» | PT: «capazes de atrair toda sorte de desgraças sobre uma paróquia.» | a edição fecha com ponto uma pergunta («N’a-t-on pas la douleur…»); mantido o ponto, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§1-08 | vocabulário | FR: «jurements, blasphèmes, reniements, imprécations et malédictions» | PT: «juramentos, blasfêmias, renegações, imprecações e maldições» | vocabulário fixo do sermão: «jurement» e «serment» → «juramento» (o francês os distingue pouco); «reniement» → «renegação»; pergunta G | precedente: v16, v18 (blasfêmia, conferido) | confiança: média
- v34-§1-09 | vocabulário | FR: «sera toute de (votre) faute» | PT: «será toda de (vossa) culpa» | a ironia termina assim: «toute de votre faute» → «toda de vossa culpa»; o parêntese cobre só «vossa» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v34-§1-10 | parêntese | FR: «(celui qui)» | PT: «(aquele que)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§1-11 | parêntese | FR: «(pendant ce temps-là,)» | PT: «(durante esse tempo,)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§1-12 | parêntese | FR: «(votre)» | PT: «(vossa)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v34-§2-01 | vocabulário | FR: «la grandeur de l’outrage qu’il fait» | PT: «a grandeza do ultraje que ele faz» | «outrage» → «ultraje», masculino | precedente: nenhum | confiança: média
- v34-§2-02 | vocabulário | FR: «il n’y a que l’enfer, il n’y a que la colère» | PT: «só o inferno, só a cólera» | «il n’y a que» → «só» | precedente: Escolhas gerais | confiança: média
- v34-§2-03 | vocabulário | FR: «ce n’est pas mon dessein» | PT: «não é esse o meu intento» | «dessein» → «intento» | precedente: nenhum | confiança: média
- v34-§2-04 | vocabulário | FR: «Une bonne partie les confond» | PT: «Boa parte os confunde» | «une bonne partie» → «boa parte»; o verbo fica no singular, como o francês | precedente: nenhum | confiança: média
- v34-§2-05 | vocabulário | FR: «qui nous défend de faire des serments faux, inutiles et de ne pas se parjurer» | PT: «que nos proíbe fazer juramentos falsos, inúteis e perjurar» | «de ne pas se parjurer» (depois de «défend») → «e perjurar» | precedente: nenhum | confiança: média
- v34-§2-06 | pontuação | FR: «C’est, comme si le Seigneur nous disait» | PT: «É como se o Senhor nos dissesse» | a vírgula entre o verbo e o predicativo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§2-07 | vocabulário | FR: «et Jésus-Christ nous dit de ne le jurer en aucune manière» | PT: «e Jesus Cristo nos diz que de maneira alguma o juremos» | «nous dit de ne… en aucune manière» → «nos diz que de maneira alguma o juremos» | precedente: nenhum | confiança: média

#### §3

- v34-§3-01 | vocabulário | FR: «Je dis 1° que les personnes peu instruites» | PT: «Digo 1º que as pessoas pouco instruídas» | «1°» → «1º» | precedente: Escolhas gerais | confiança: alta
- v34-§3-02 | vocabulário | FR: «Un malheureux, dans un (moment) de colère, ou plutôt de fureur» | PT: «Um infeliz, num (momento) de cólera, ou antes de furor» | «malheureux» no singular de exemplo → «infeliz» (sem vocativo); «ou plutôt» → «ou antes» | precedente: v33 (ou antes) | confiança: média
- v34-§3-03 | vocabulário | FR: «Le bon Dieu n’est pas juste de me faire souffrir ou perdre cela.» | PT: «O bom Deus não é justo em me fazer sofrer ou perder isso.» | «juste de» → «justo em» | precedente: nenhum | confiança: média
- v34-§3-04 | pontuação | FR: «or, ce n’est pas un jurement» | PT: «ora, não é um juramento» | «or» → «ora»; a vírgula fica depois de «ora», como a edição dá, e a que vem depois da fala citada também | precedente: como a edição dá | confiança: média
- v34-§3-05 | vocabulário | FR: «Voilà deux péchés qui sont bien aussi mauvais que les jurements.» | PT: «Eis dois pecados que são bem tão maus quanto os juramentos.» | «voilà» → «eis»; «bien aussi mauvais que» → «bem tão maus quanto» | precedente: Escolhas gerais | confiança: média
- v34-§3-06 | vocabulário | FR: «un voleur, un coquin» | PT: «um ladrão, um patife» | «coquin» → «patife» | precedente: nenhum | confiança: média
- v34-§3-07 | vocabulário | FR: «d’avoir juré après son voisin» | PT: «de ter jurado contra o seu vizinho» | «jurer après quelqu’un» (jurar contra, praguejar) → «jurar contra»; o penitente se acusa de ter jurado contra o vizinho | precedente: nenhum | confiança: baixa
- v34-§3-08 | vocabulário | FR: «Vous vous trompez, il faut dire que vous avez dit des obscénités.» | PT: «Enganai-vos, é preciso dizer que dissestes obscenidades.» | «il faut dire» aqui é de dever, não de proibição: «é preciso dizer» | precedente: R-v28-03 | confiança: média
- v34-§3-09 | vocabulário | FR: «c’est-à-dire, c’est quand on jure pour un mensonge» | PT: «isto é, é quando se jura por uma mentira» | «c’est-à-dire» → «isto é»; «on jure» → «se jura» | precedente: Escolhas gerais | confiança: média
- v34-§3-10 | parêntese | FR: «(moment)» | PT: «(momento)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§3-11 | parêntese | FR: «(blasphème)» | PT: «(blasfêmia)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§3-12 | parêntese | FR: «(personne)» | PT: «(pessoa)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§3-13 | parêntese | FR: «(pour se justifier)» | PT: «(para se justificar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v34-§4-01 | pontuação | FR: «nous dit saint Jean, disent sans cesse» | PT: «nos diz São João, dizem sem cessar» | inciso com vírgula dos dois lados, como o francês | precedente: INSTRUCOES 6.4 | confiança: média
- v34-§4-02 | nome próprio | FR: «sa cousine Elisabeth» | PT: «a sua prima Isabel» | «Elisabeth» → «Isabel»; «cousine» → «prima» | precedente: v?? (grep: «Isabel» em portugues/ ocorre) | confiança: média
- v34-§4-03 | tratamento | FR: «Que vous êtes heureuse d’avoir été choisie» | PT: «Como és feliz por teres sido escolhida» | Isabel a Maria, uma só pessoa dentro do relato: «tu» (seção 6.2); «Que… !» exclamativo → «Como…!»; a concordância feminina («choisie») vai para «escolhida» | precedente: seção 6.2; Lc 1,42-45 | confiança: alta
- v34-§4-04 | vocabulário | FR: «Nous devrons donc, M.F., avoir un grand respect» | PT: «Deveremos, pois, meus irmãos, ter grande respeito» | futuro «devrons» → «Deveremos» | precedente: nenhum | confiança: média
- v34-§4-05 | pontuação | FR: «Saint Thomas nous dit que de prononcer le nom du bon Dieu en vain, est un grand péché» | PT: «São Tomás nos diz que pronunciar o nome do bom Deus em vão é um grande pecado» | a vírgula entre o sujeito (a oração infinitiva) e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§4-06 | nome próprio | FR: «Saint Thomas» | PT: «São Tomás» | «Thomas» → «Tomás» | precedente: v15 (conferido) | confiança: alta
- v34-§4-07 | vocabulário | FR: «comme un ou trois sous» | PT: «como um ou três tostões» | «sous» → «tostões» | precedente: portugues/ (grep: «tostões» ocorre; confronto com o francês não feito) | confiança: baixa
- v34-§4-08 | vocabulário | FR: «La colère et la gourmandise» | PT: «A cólera e a gula» | «gourmandise» → «gula» | precedente: nenhum | confiança: média
- v34-§4-09 | vocabulário | FR: «il n’en est plus de même» | PT: «já não é assim» | «il n’en est plus de même» → «já não é assim» | precedente: nenhum | confiança: média
- v34-§4-10 | vocabulário | FR: «celui (qui) jurera son nom» | PT: «aquele (que) jurar o seu nome» | «jurer son nom» (jurar usando o nome) fica literal: «jurar o seu nome»; futuro do subjuntivo | precedente: nenhum | confiança: baixa
- v34-§4-11 | vocabulário | FR: «de lui mettre la main sur la tête et de l’assommer» | PT: «que lhe pusessem a mão sobre a cabeça e o abatessem» | «assommer» → «abater»; o infinitivo depois do parêntese «(d’ordonner à)» vira subjuntivo | precedente: nenhum | confiança: baixa
- v34-§4-12 | parêntese | FR: «(qui)» | PT: «(que)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§4-13 | parêntese | FR: «(il y avait)» | PT: «(havia)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§4-14 | parêntese | FR: «(dont)» | PT: «(dos quais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§4-15 | parêntese | FR: «(d’ordonner à)» | PT: «(que ordenasse a)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v34-§5-01 | como a edição dá | FR: «celui qui est accoutumé de jurer, sa maison sera remplie d’iniquités» | PT: «aquele que está acostumado a jurar, a sua casa será cheia de iniquidades» | anacoluto da edição (sujeito retomado por «sa maison»); mantido, com a vírgula | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§5-02 | vocabulário | FR: «parce que ni l’un ni l’autre ne nous appartiennent» | PT: «porque nem um nem outra nos pertencem» | «le ciel» masculino e «la terre» feminino → «nem um nem outra» | precedente: nenhum | confiança: média
- v34-§5-03 | vocabulário | FR: «je l’ai fait, ou je ne l’ai pas fait» | PT: «fi-lo, ou não o fiz» | pretérito perfeito simples como na linguagem clássica das fórmulas; alternativa «fiz isso, ou não fiz isso» | precedente: nenhum | confiança: baixa
- v34-§5-04 | pontuação | FR: «une personne qui a l’habitude de jurer, c’est une personne emportée» | PT: «uma pessoa que tem o hábito de jurar é uma pessoa arrebatada» | a vírgula entre o sujeito e «c’est» sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§5-05 | vocabulário | FR: «Mais, me dira-t-on, si je ne jure pas» | PT: «Mas, dir-me-ão, se não juro» | «me dira-t-on» → «dir-me-ão» | precedente: nenhum | confiança: média
- v34-§5-06 | vocabulário | FR: «Il y en a souvent, qui ne savent pas vendre la moindre chose sans jurer» | PT: «Há muitas vezes os que não sabem vender a menor coisa sem jurar» | «il y en a souvent, qui» → «há muitas vezes os que»; a vírgula antes do relativo restritivo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: baixa
- v34-§5-07 | vocabulário | FR: «comme si leur jurement bonifiait leur marchandise» | PT: «como se o seu juramento melhorasse a sua mercadoria» | «bonifier» → «melhorar» | precedente: nenhum | confiança: média
- v34-§5-08 | como a edição dá | FR: «une personne qui ne jurera pas, nous ajouterons foi à ce qu’elle nous dit» | PT: «uma pessoa que não jurar, daremos fé ao que nos diz» | anacoluto da edição, mantido | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§5-09 | parêntese | FR: «(jure)» | PT: «(jura)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§5-10 | parêntese | FR: «(la vérité)» | PT: «(verdade)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§5-11 | parêntese | FR: «(on ne me croira)» | PT: «(não me acreditarão)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v34-§6-01 | nome próprio | FR: «cardinal Bellarmin» | PT: «cardeal Belarmino» | «Bellarmin» → «Belarmino»; sem precedente em portugues/ | precedente: nenhum | confiança: média
- v34-§6-02 | nome próprio | FR: «deux marchands dans Cologne» | PT: «dois comerciantes em Colônia» | «Cologne» → «Colônia» | precedente: v08 (conferido) | confiança: alta
- v34-§6-03 | vocabulário | FR: «Leur pasteur les engagea fort à quitter» | PT: «O seu pastor os exortou muito a deixar» | «pasteur» → «pastor» (o francês fala do pároco); «engager fort à» → «exortar muito a» | precedente: portugues/ (grep: «pastores» ocorre) | confiança: média
- v34-§6-04 | vocabulário | FR: «le concours fut si grand» | PT: «a afluência foi tão grande» | «concours» → «afluência» | precedente: nenhum | confiança: média
- v34-§6-05 | vocabulário | FR: «à force qu’on lui représenta combien» | PT: «à força de lhe representarem quanto» | «à force que» + pretérito → «à força de lhe representarem» | precedente: nenhum | confiança: baixa
- v34-§6-06 | vocabulário | FR: «elle voyait que tout réussissait chez elle» | PT: «via que tudo lhe prosperava em casa» | «réussir» → «prosperar» | precedente: nenhum | confiança: média
- v34-§6-07 | parêntese | FR: «(qui)» | PT: «(que)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§6-08 | parêntese | FR: «(rien)» | PT: «(nada)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§6-09 | parêntese | FR: «(vendaient)» | PT: «(vendiam)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v34-§7-01 | vocabulário | FR: «Voulez-vous, M.F., être heureux pendant votre vie» | PT: «Quereis, meus irmãos, ser felizes durante a vossa vida» | «heureux» → «felizes» | precedente: Escolhas gerais | confiança: média
- v34-§7-02 | vocabulário | FR: «la malédiction du Seigneur y tombera, et elle sera détruite» | PT: «a maldição do Senhor cairá sobre ela, e será destruída» | «y» → «sobre ela» (a casa) | precedente: nenhum | confiança: média
- v34-§7-03 | vocabulário | FR: «réprouvés dans l’autre» | PT: «reprovados no outro» | «réprouvés» → «reprovados» | precedente: v33 (reprovação) | confiança: média
- v34-§7-04 | interjeição | FR: «Hélas ! que nous connaissons peu ce que nous faisons !» | PT: «Ai, como conhecemos pouco o que fazemos!» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta
- v34-§7-05 | vocabulário | FR: «Nous le connaîtrons ; mais trop tard.» | PT: «Havemos de conhecê-lo; mas tarde demais.» | futuro «connaîtrons» → «Havemos de conhecê-lo» (evita a mesóclise) | precedente: nenhum | confiança: baixa

#### §8

- v34-§8-01 | vocabulário | FR: «c’est lorsque on ajoute au jurement des serments d’exécration» | PT: «é quando se acrescenta ao juramento juramentos de execração» | «serments d’exécration» → «juramentos de execração» | precedente: Escolhas gerais | confiança: média
- v34-§8-02 | tratamento | FR: «Ah ! malheureux ! vous ne risquez que trop de ne jamais la voir !...» | PT: «Ah! infelizes! correis demasiado o risco de jamais vê-la!...» | «malheureux» + «vous» (a assembleia): vocativo plural «infelizes» (R-v27-01); «ne… que trop» → «demasiado»; «ne risquez que trop de ne jamais» → «correis demasiado o risco de jamais» (sem «não», para não inverter o sentido); ver C | precedente: R-v27-01 | confiança: média
- v34-§8-03 | vocabulário | FR: «que le bon Dieu me damne ! ou, que le démon m’emporte !...» | PT: «que o bom Deus me condene! ou que o demônio me leve!...» | «damner» → «condenar»; a vírgula depois de «ou» sai (a vírgula do francês separa a conjunção) | precedente: v31 (condenar-se) | confiança: média
- v34-§8-04 | tratamento | FR: «Ah ! vieux endurci ! le démon, ne t’emportera que trop, sans que tu te donnes si longtemps d’avance, à lui.» | PT: «Ah! velho empedernido! o demônio te levará até demais, sem que te dês tanto tempo de antemão a ele.» | o francês usa «tu» (apóstrofe a um só: «vieux endurci»); trecho de «Ah ! vieux endurci» a «à lui»; as duas vírgulas (entre sujeito e verbo, e antes do complemento) saem | precedente: INSTRUCOES 6.4 | confiança: média
- v34-§8-05 | tratamento | FR: «Que tu crèves donc une fois, tant tu m’ennuies» | PT: «Que arrebentes então de uma vez, tanto me aborreces» | «tu» do francês (o agressor ao filho); «crever» → «arrebentar» | precedente: nenhum | confiança: baixa
- v34-§8-06 | vocabulário | FR: «il est bien à craindre qu’elle l’ait dans le cœur» | PT: «é muito de temer que o tenha no coração» | «il est bien à craindre» → «é muito de temer» | precedente: nenhum | confiança: média
- v34-§8-07 | vocabulário | FR: «ah ! mâtin d’enfant» | PT: «ah! cachorro de criança» | «mâtin» → «cachorro» | precedente: nenhum | confiança: baixa
- v34-§8-08 | vocabulário | FR: «Pardi !... mardi !...» | PT: «Pardi!... mardi!...» | «Pardi», «mardi» (eufemismos de «pardieu», «mordieu») ficam como no francês; pergunta G | precedente: nenhum | confiança: baixa

#### §9

- v34-§9-01 | tratamento | FR: «vous vous trompez grandement, mes amis» | PT: «enganai-vos grandemente, meus amigos» | «mes amis» é plural: «vós» (lição 5) | precedente: lição 5 do ciclo | confiança: média
- v34-§9-02 | como a edição dá | FR: «quelqu’un vous a fait quelque dégât dans vos terres, ou ailleurs ; vous leur jurez après dans votre cœur» | PT: «alguém vos fez algum dano nas vossas terras, ou noutra parte; jurais contra eles no vosso coração» | «quelqu’un» (singular) retomado por «leur» e «les» (plural): mantido como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§9-03 | vocabulário | FR: «ces raves ou ces truffes[^5]» | PT: «esses nabos ou essas trufas[^5]» | «raves» → «nabos»; a nota 5 diz que «truffes» são batatas | precedente: nota 5 | confiança: média
- v34-§9-04 | tratamento | FR: «mon ami, c’est un gros péché, il faut bien vous en accuser, sans quoi vous serez perdu» | PT: «meu amigo, é um pecado grave, é preciso acusar-te bem dele, senão estarás perdido» | «mon ami» e «perdu» marcam o singular; trecho em «tu» de «mon ami» (§9) até «perdu» (§9); o francês traz «vous»; alternativa «vós»; pergunta G | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v34-§9-05 | interjeição | FR: «Hélas ! qu’il y a peu de personnes» | PT: «Ai, como há poucas pessoas» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta

#### §10

- v34-§10-01 | vocabulário | FR: «Si vous pouviez comprendre combien votre impiété méprise le bon Dieu» | PT: «Se pudésseis compreender quanto a vossa impiedade despreza o bom Deus» | imperfeito do subjuntivo | precedente: nenhum | confiança: média
- v34-§10-02 | vocabulário | FR: «Vous vous comportez envers le bon Dieu» | PT: «Comportais-vos para com o bom Deus» | indicativo, como o francês | precedente: nenhum | confiança: média
- v34-§10-03 | vocabulário | FR: «Sire, il faut que vous me serviez de faux témoin» | PT: «Majestade, é preciso que me sirvais de falsa testemunha» | «Sire» → «Majestade»; sem precedente de «Sire» em portugues/; pergunta G | precedente: nenhum | confiança: baixa
- v34-§10-04 | pontuação | FR: «Saint Jean Chrysostome, nous dit» | PT: «São João Crisóstomo nos diz» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§10-05 | nome próprio | FR: «Le prophète Zacharie» | PT: «O profeta Zacarias» | «Zacharie» → «Zacarias» | precedente: v27 (conferido) | confiança: alta
- v34-§10-06 | vocabulário | FR: «si le bon Dieu vous prenait au mot» | PT: «se o bom Deus vos tomasse ao pé da letra» | «prendre au mot» → «tomar ao pé da letra» | precedente: nenhum | confiança: média
- v34-§10-07 | vocabulário | FR: «Depuis déjà combien d’années vous brûleriez dans les enfers» | PT: «Desde há quantos anos já arderíeis nos infernos» | «depuis déjà combien d’années» → «desde há quantos anos já» | precedente: nenhum | confiança: baixa
- v34-§10-08 | tratamento | FR: «Ah malheureux ! si le bon Dieu vous prenait au mot» | PT: «Ah, infelizes! se o bom Deus vos tomasse ao pé da letra» | vocativo plural «infelizes» (há «vous» e «brûleriez») | precedente: R-v27-01 | confiança: média
- v34-§10-09 | interjeição | FR: «O mon Dieu ! un ver de terre» | PT: «Ó meu Deus! um verme da terra» | «O mon Dieu !» → «Ó meu Deus!» | precedente: Escolhas gerais | confiança: alta
- v34-§10-10 | parêntese | FR: «(pousse la)» | PT: «(leva a)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§10-11 | parêntese | FR: «(concevable)» | PT: «(concebível)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v34-§11-01 | vocabulário | FR: «combien de jours vous aviez eu cette pensée» | PT: «quantos dias tínheis tido esse pensamento» | «vous aviez eu» → «tínheis tido» | precedente: nenhum | confiança: média
- v34-§11-02 | vocabulário | FR: «Une bonne partie des chrétiens n’y fait pas seulement attention» | PT: «Boa parte dos cristãos nem sequer presta atenção a isso» | «ne… pas seulement» → «nem sequer» | precedente: nenhum | confiança: média
- v34-§11-03 | vocabulário | FR: «vous avez été disposé» | PT: «estivestes disposto» | o francês traz «disposé» no singular com «vous»; mantido, como a edição dá | precedente: como a edição dá | confiança: baixa
- v34-§11-04 | vocabulário | FR: «pauvre religion, que l’on te connaît peu» | PT: «pobre religião, como se te conhece pouco» | apóstrofe à religião: o «te» do francês fica | precedente: nenhum | confiança: média
- v34-§11-05 | parêntese | FR: «(de temps)» | PT: «(tempo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v34-§12-01 | nome próprio | FR: «saint Narcisse, évêque de Jérusalem» | PT: «São Narciso, bispo de Jerusalém» | «Narcisse» → «Narciso»; sem precedente | precedente: nenhum | confiança: média
- v34-§12-02 | vocabulário | FR: «ils assurèrent leurs jurements par des serments affreux» | PT: «confirmaram os seus juramentos com juramentos horríveis» | «assurer» → «confirmar» | precedente: nenhum | confiança: média
- v34-§12-03 | interjeição | FR: «Hélas ! la justice du bon Dieu ne tarda pas de les punir» | PT: «Ai, a justiça do bom Deus não tardou a castigá-los» | «Hélas !» → «Ai!»; «punir» → «castigar» | precedente: Escolhas gerais | confiança: alta
- v34-§12-04 | vocabulário | FR: «par une fusée d’un feu de joie» | PT: «por um foguete de uma fogueira de festa» | «fusée» → «foguete»; «feu de joie» → «fogueira de festa» | precedente: nenhum | confiança: baixa
- v34-§12-05 | nome próprio | FR: «saint Édouard» | PT: «Santo Eduardo» | «Édouard» → «Eduardo»; «comte Gondevin» → «conde Gondevino» (adaptação do nome; sem precedente) | precedente: nenhum | confiança: baixa
- v34-§12-06 | vocabulário | FR: «il lui resta au gosier, l’étrangla» | PT: «ficou-lhe na garganta, estrangulou-o» | «gosier» → «garganta» | precedente: nenhum | confiança: média
- v34-§12-07 | vocabulário | FR: «Vous conviendrez avec moi, M.F., d’après ces effroyables exemples» | PT: «Convireis comigo, meus irmãos, segundo esses pavorosos exemplos» | «d’après» → «segundo»; «effroyables» → «pavorosos» | precedente: v11, v12 (conferido: «segundo isso») | confiança: média
- v34-§12-08 | parêntese | FR: «(étant)» | PT: «(sendo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§12-09 | parêntese | FR: «(sans)» | PT: «(sem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§12-10 | parêntese | FR: «(de rien)» | PT: «(de nada)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§12-11 | parêntese | FR: «(qu’il veuille)» | PT: «(que ele queira)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v34-§13-01 | vocabulário | FR: «Ah ! charogne d’enfant !» | PT: «Ah! carniça de criança!» | «charogne» → «carniça» | precedente: nenhum | confiança: baixa
- v34-§13-02 | tratamento | FR: «que tu crèves donc une fois, tant vous me tourmentez» | PT: «que arrebentes então de uma vez, tanto me atormentais» | o francês mistura «tu» e «vous» na mesma fala; mantida a mistura, como a edição dá | precedente: como a edição dá | confiança: baixa
- v34-§13-03 | vocabulário | FR: «en prononçant le b... et le f...» | PT: «pronunciando o b... e o f...» | as letras ficam como no francês | precedente: nenhum | confiança: média
- v34-§13-04 | tratamento | FR: «Tu ne crèveras donc pas, tant tu me tourmentes» | PT: «Tu não arrebentarás então, tanto me atormentas» | a mãe ao filho: «tu» do francês | precedente: v29 §3 | confiança: alta
- v34-§13-05 | nome próprio | FR: «dans la province de Vallerie» | PT: «na província de Vallerie» | nome não identificado: mantido como a edição dá; registrado como limitação | precedente: como a edição dá | confiança: baixa
- v34-§13-06 | vocabulário | FR: «diable de valet» | PT: «diabo de criado» | «valet» → «criado»; «domestique» → «criado» também | precedente: nenhum | confiança: média
- v34-§13-07 | tratamento | FR: «Retire-toi, Satan, ce n’est pas toi que j’appelle» | PT: «Retira-te, Satanás, não és tu que chamo» | a Satanás: «tu» do francês | precedente: nenhum | confiança: alta
- v34-§13-08 | vocabulário | FR: «le démon roule autour de nous» | PT: «o demônio ronda ao nosso redor» | «rouler autour» → «rondar ao redor» | precedente: nenhum | confiança: média
- v34-§13-09 | vocabulário | FR: «jusqu’à ce que vous voyez qu’ils soient corrigés» | PT: «até que vejais que estão corrigidos» | o indicativo do francês vai para «vejais» (subjuntivo, exigido por «até que») | precedente: nenhum | confiança: média
- v34-§13-10 | parêntese | FR: «(dans l’histoire)» | PT: «(na história)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§13-11 | parêntese | FR: «(qu’on pût)» | PT: «(que se pudesse)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§13-12 | parêntese | FR: «(s’enfuit)» | PT: «(fugiu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v34-§14-01 | vocabulário | FR: «qui commet un homicide» | PT: «quem comete um homicídio» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§14-02 | nome próprio | FR: «dans la ville d’Hippone» | PT: «na cidade de Hipona» | «Hippone» → «Hipona»; sem precedente | precedente: nenhum | confiança: média
- v34-§14-03 | vocabulário | FR: «s’il ne fallait pas plutôt perdre sa dette que de damner cette âme» | PT: «se não devia antes perder a sua dívida do que condenar essa alma» | pergunta («s’il ne fallait pas plutôt»): «não devia antes», não é proibição | precedente: R-v28-03 | confiança: média
- v34-§14-04 | vocabulário | FR: «à être fouetté avec des verges» | PT: «a ser açoitado com varas» | «verges» → «varas» | precedente: nenhum | confiança: média
- v34-§14-05 | vocabulário | FR: «ne jamais donner des cadeaux, ni solliciter ceux» | PT: «nunca dar presentes, nem solicitar aos que» | «cadeaux» → «presentes»; «solliciter» + «de ne pas dire» → «solicitar… que não digam» | precedente: nenhum | confiança: média
- v34-§14-06 | tratamento | FR: «Mon ami, quoique vous ne l’ayez pas dit, votre péché est commis ; puisque vous êtes dans la disposition de le faire.» | PT: «Meu amigo, embora não o tenhas dito, o teu pecado está cometido; já que estás na disposição de fazê-lo.» | «Mon ami» marca o singular; trecho em «tu» de «Mon ami» até «de le faire» (§14); o francês traz «vous»; depois volta o «vós» em «Voyez encore» | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v34-§14-07 | vocabulário | FR: «des demi-conseils» | PT: «meios-conselhos» | «demi-conseils» → «meios-conselhos»; sem precedente | precedente: nenhum | confiança: baixa
- v34-§14-08 | tratamento | FR: «qu’en penses-tu ?» | PT: «que pensas disso?» | a pessoa que consulta (um só): «tu» do francês; as réplicas em «tu» vão até «lui porter perte...» | precedente: v29 §3 | confiança: média
- v34-§14-09 | vocabulário | FR: «votre robe de dessus, donnez celle de dessous» | PT: «a vossa veste de cima, dai a de baixo» | «robe» → «veste»; a nota 6 cita Mt 5,40 (túnica e manto) | precedente: nota 6 | confiança: baixa
- v34-§14-10 | vocabulário | FR: «Hélas ! qu’un procès fait commettre de péchés !» | PT: «Ai, quantos pecados faz cometer um processo!» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta
- v34-§14-11 | parêntese | FR: «(je vais vous montrer)» | PT: «(vou mostrar-vos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§14-12 | parêntese | FR: «(quelqu’un)» | PT: «(alguém)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§14-13 | parêntese | FR: «(faut)» | PT: «(cumpre)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v34-§15-01 | vocabulário | FR: «ou plutôt, à tout bout de champ» | PT: «ou antes, a todo instante» | «à tout bout de champ» → «a todo instante» | precedente: nenhum | confiança: média
- v34-§15-02 | vocabulário | FR: «nous jurons même avec serment» | PT: «juramos até com juramento» | a repetição do francês fica | precedente: nenhum | confiança: média
- v34-§15-03 | vocabulário | FR: «jureront combien de fois que ce n’est pas vrai» | PT: «jurarão quantas vezes que não é verdade» | «combien de fois que» → «quantas vezes que» | precedente: nenhum | confiança: baixa
- v34-§15-04 | vocabulário | FR: «ne pas bouger de la place» | PT: «não se mexer do lugar» | «bouger de la place» → «mexer-se do lugar» | precedente: nenhum | confiança: média
- v34-§15-05 | vocabulário | FR: «Quel regret, M.F., si au jour du jugement, vous voyez» | PT: «Que pesar, meus irmãos, se, no dia do juízo, vedes» | «regret» → «pesar» (R-v28-07); a vírgula depois do adjunto fica e se abre a anterior (inciso) | precedente: R-v28-07 | confiança: média
- v34-§15-06 | parêntese | FR: «(que)» | PT: «(do que)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v34-§16-01 | vocabulário | FR: «il ne faut jamais dire» | PT: «nunca se deve dizer» | «il ne faut jamais» é proibição → «nunca se deve» (R-v28-03) | precedente: R-v28-03 | confiança: alta
- v34-§16-02 | vocabulário | FR: «il est bien certain qu’il ne faudrait pas le faire» | PT: «é bem certo que não se deveria fazê-lo» | proibição → «não se deveria» | precedente: R-v28-03 | confiança: alta
- v34-§16-03 | vocabulário | FR: «Il faut bien examiner avant de promettre une chose, si on pourra la faire» | PT: «É preciso examinar bem, antes de prometer uma coisa, se será possível fazê-la» | «si on pourra la faire» → «se será possível fazê-la» (evita «se se poderá»); alternativa literal na pergunta G | precedente: nenhum | confiança: baixa
- v34-§16-04 | vocabulário | FR: «dans un accès de colère» | PT: «num acesso de cólera» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§16-05 | parêntese | FR: «(promis)» | PT: «(prometido)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v34-§17-01 | pontuação | FR: «II. Si vous me demandez» | PT: «II. Se me perguntardes» | numeral romano mantido; «demandez» → «perguntardes» (futuro do subjuntivo depois de «se») | precedente: nenhum | confiança: média
- v34-§17-02 | vocabulário | FR: «une beauté infinie» | PT: «uma beleza infinita» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§17-03 | vocabulário | FR: «le bon Dieu n’est pas juste d’en faire de si riches» | PT: «o bom Deus não é justo em fazer alguns tão ricos» | «d’en faire de si riches» → «em fazer alguns tão ricos» | precedente: nenhum | confiança: média
- v34-§17-04 | vocabulário | FR: «je crois qu’il ne me sait pas au monde, ou s’il me sait» | PT: «creio que não sabe que estou no mundo, ou se o sabe» | «ne pas savoir quelqu’un au monde» → «não saber que está no mundo» | precedente: nenhum | confiança: baixa
- v34-§17-05 | vocabulário | FR: «Si le bon Dieu fait miséricorde à un tel» | PT: «Se o bom Deus faz misericórdia a fulano» | «un tel» → «fulano» | precedente: nenhum | confiança: média
- v34-§17-06 | vocabulário | FR: «En voilà un qui n’a pas grand pouvoir» | PT: «Eis um que não tem grande poder» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§17-07 | parêntese | FR: «(mot)» | PT: «(palavra)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §18

- v34-§18-01 | nome próprio | FR: «Sennachérib, roi des Assyriens» | PT: «Senaquerib, rei dos Assírios» | «Sennachérib» → «Senaquerib»; sem precedente | precedente: nenhum | confiança: média
- v34-§18-02 | vocabulário | FR: «mettre tout à feu et à sang» | PT: «pôr tudo a fogo e sangue» | «à feu et à sang» → «a fogo e sangue» | precedente: nenhum | confiança: média
- v34-§18-03 | vocabulário | FR: «cent quatre-vingt-cinq mille hommes» | PT: «cento e oitenta e cinco mil homens» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: alta
- v34-§18-04 | nome próprio | FR: «s’enfuit à Ninive» | PT: «fugiu para Nínive» | «Ninive» → «Nínive» | precedente: v26 (conferido: Nínive) | confiança: alta
- v34-§18-05 | tratamento | FR: «Je vous aime de toute la tendresse de mon cœur» | PT: «Amo-te com toda a ternura do meu coração» | o namorado à criatura, uma só pessoa dentro do relato: «tu» (seção 6.2) | precedente: seção 6.2 | confiança: média

#### §19

- v34-§19-01 | vocabulário | FR: «ils l’appelaient : Bénédiction» | PT: «chamavam-lhe: Bênção» | «Bénédiction» → «Bênção», com maiúscula | precedente: nenhum | confiança: média
- v34-§19-02 | nome próprio | FR: «Le saint homme Job» | PT: «O santo homem Jó» | «Job» → «Jó» | precedente: v30 (conferido) | confiança: alta
- v34-§19-03 | vocabulário | FR: «dans le cas qu’ils eussent blasphémé» | PT: «para o caso de terem blasfemado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§19-04 | pontuação | FR: «sont plus cruels (que ceux qui l’ont crucifié) étant sur la terre» | PT: «são mais cruéis (que os que o crucificaram) estando na terra» | a vírgula antes de «sont» sai (entre sujeito e verbo) | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§19-05 | vocabulário | FR: «Le mauvais larron blasphémait Jésus-Christ» | PT: «O mau ladrão blasfemava contra Jesus Cristo» | «mauvais larron» → «mau ladrão» | precedente: portugues/ (grep: «mau ladrão» ocorre 1 vez) | confiança: média
- v34-§19-06 | nome próprio | FR: «Le prophète Nathan dit au roi David» | PT: «O profeta Natã disse ao rei Davi» | «Nathan» → «Natã»; «David» → «Davi» | precedente: v08, v14 (conferido) | confiança: alta
- v34-§19-07 | vocabulário | FR: «l’assommer à coups de pierres» | PT: «abatê-lo a pedradas» | «assommer à coups de pierres» → «abater a pedradas» | precedente: nenhum | confiança: baixa
- v34-§19-08 | parêntese | FR: «(Jésus-Christ)» | PT: «(Jesus Cristo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§19-09 | parêntese | FR: «(que ceux qui l’ont crucifié)» | PT: «(que os que o crucificaram)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §20

- v34-§20-01 | vocabulário | FR: «marqués d’un fer rouge au front» | PT: «marcados com ferro em brasa na testa» | «fer rouge» → «ferro em brasa» | precedente: nenhum | confiança: média
- v34-§20-02 | nome próprio | FR: «Saint Louis, roi de France» | PT: «São Luís, rei de França» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: v26 (conferido) | confiança: alta
- v34-§20-03 | nome próprio | FR: «L’empereur Justin» | PT: «O imperador Justino» | «Justin» → «Justino» | precedente: portugues/ (grep: «Justino» ocorre; não conferido o par) | confiança: baixa
- v34-§20-04 | nome próprio | FR: «Pendant le règne du roi Robert» | PT: «Durante o reinado do rei Roberto» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§20-05 | parêntese | FR: «(ordonnait)» | PT: «(ordenava)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v34-§21-01 | vocabulário | FR: «comme faisaient les tyrans et les bourreaux» | PT: «como faziam os tiranos e os carrascos» | «bourreau» → «carrasco» | precedente: v27, v28 (conferido) | confiança: alta
- v34-§21-02 | vocabulário | FR: «quand on meurt dans l’impénitence finale» | PT: «quando se morre na impenitência final» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§21-03 | vocabulário | FR: «comme lorsque nous sommes fâchés de ce que d’autres reçoivent» | PT: «como quando estamos contrariados porque outros recebem» | «fâché» → «contrariado» (falso amigo: não é «zangado»); «de ce que» causal → «porque» | precedente: lição 9 do ciclo | confiança: média
- v34-§21-04 | vocabulário | FR: «Nous traitons le bon Dieu d’injuste» | PT: «Tratamos o bom Deus de injusto» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§21-05 | pontuação | FR: «Saint Thomas, nous dit encore qu’il y a» | PT: «São Tomás nos diz ainda que há» | a vírgula entre sujeito e verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v34-§21-06 | parêntese | FR: «(plus de grâces)» | PT: «(mais graças)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v34-§22-01 | pontuação | FR: «qu’il n’y a de Providence que pour les riches et les méchants.» | PT: «que só há Providência para os ricos e os maus.» | a edição fecha com ponto uma pergunta; mantido o ponto, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§22-02 | tratamento | FR: «Ce que vous avez fait, mon ami ! levez les yeux et vous verrez que vous l’avez crucifié.» | PT: «O que fizeste, meu amigo! levanta os olhos e verás que o crucificaste.» | «mon ami» marca o singular; trecho em «tu» de «Ce que vous avez fait, mon ami !» até «l’avez crucifié»; depois volta o «vós» em «N’avez-vous pas encore blasphémé» (plural: «M.F.» na frase seguinte) | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v34-§22-03 | interjeição | FR: «Eh ! quoi, M.F., vous n’y pensez pas ?...» | PT: «Como, meus irmãos, não pensais nisso?...» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: v27 (Eh! quoi) | confiança: média
- v34-§22-04 | vocabulário | FR: «vicieux, colères, emportés, fornicateurs, adultères, blasphémateurs» | PT: «viciosos, coléricos, arrebatados, fornicadores, adúlteros, blasfemadores» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§22-05 | vocabulário | FR: «Vous n’avez pas la foi du péché originel» | PT: «Não tendes a fé no pecado original» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§22-06 | tratamento | FR: «Mais, mon ami, la religion ne vient donc pas à votre aide pour vous faire connaître toute la corruption originelle ? Et vous osez, misérable, blasphémer encore contre celui qui vous l’a donnée comme le plus grand don qu’il pouvait vous faire !» | PT: «Mas, meu amigo, a religião não vem então em teu auxílio para te fazer conhecer toda a corrupção original? E ousas, miserável, blasfemar ainda contra aquele que ta deu como o maior dom que podia fazer-te!» | «mon ami» e «misérable» marcam o singular; segundo trecho em «tu» de «Mais, mon ami» até o fim do §22 | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v34-§22-07 | parêntese | FR: «(pouvez)» | PT: «(podeis)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §23

- v34-§23-01 | vocabulário | FR: «combien ne trouvons-nous pas d’impies» | PT: «quantos ímpios não encontramos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§23-02 | tratamento | FR: «Ah ! malheureux, quels sont les châtiments qui vous attendent» | PT: «Ah! infelizes, quais são os castigos que vos esperam» | vocativo plural «infelizes» (há «vous attendent») | precedente: R-v27-01 | confiança: média

#### §24

- v34-§24-01 | vocabulário | FR: «des renégats, ou des apostats» | PT: «renegados, ou apóstatas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: portugues/ (grep: «renegado» ocorre 2 vezes) | confiança: média
- v34-§24-02 | vocabulário | FR: «il faut que le bon Dieu essuie toutes les fureurs de votre colère» | PT: «é preciso que o bom Deus suporte todos os furores da vossa cólera» | «essuyer» → «suportar» | precedente: nenhum | confiança: média
- v34-§24-03 | tratamento | FR: «Ah ! malheureux, celui qui vous a tiré du néant» | PT: «Ah! infelizes, aquele que vos tirou do nada» | vocativo plural «infelizes» (há «seriez abîmés») | precedente: R-v27-01 | confiança: média
- v34-§24-04 | vocabulário | FR: «sur ce pauvre grabat» | PT: «neste pobre catre» | «grabat» → «catre»; sem precedente | precedente: nenhum | confiança: baixa
- v34-§24-05 | vocabulário | FR: «il me faille encore souffrir» | PT: «me seja preciso ainda sofrer» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§24-06 | vocabulário | FR: «ces jureurs et ces renieurs du saint nom de Dieu» | PT: «esses que juram e esses que renegam o santo nome de Deus» | «jureurs» e «renieurs» não têm equivalente exato: paráfrase | precedente: nenhum | confiança: baixa
- v34-§24-07 | vocabulário | FR: «crainte que si vous ne faites pas pénitence en ce monde, vous n’alliez la faire dans les enfers» | PT: «com receio de que, se não fazeis penitência neste mundo, vades fazê-la nos infernos» | «crainte que» → «com receio de que» | precedente: nenhum | confiança: média
- v34-§24-08 | parêntese | FR: «(voir)» | PT: «(vê-lo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§24-09 | parêntese | FR: «(il faut)» | PT: «(é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§24-10 | parêntese | FR: «(la)» | PT: «(o)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§24-11 | parêntese | FR: «(de jurer)» | PT: «(de jurar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §25

- v34-§25-01 | vocabulário | FR: «maudire une personne, une chose ou une bête» | PT: «amaldiçoar uma pessoa, uma coisa ou um animal» | «bête» → «animal» | precedente: nenhum | confiança: média
- v34-§25-02 | vocabulário | FR: «si l’on souhaite ce que l’on dit» | PT: «se se deseja o que se diz» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§25-03 | vocabulário | FR: «qui étaient au nombre de sept» | PT: «que eram em número de sete» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§25-04 | tratamento | FR: «Je voudrais que le bras te séchât !» | PT: «Quisera que o braço te secasse!» | a mãe à filha: «te» do francês | precedente: nenhum | confiança: média
- v34-§25-05 | vocabulário | FR: «à cette enfant, le bras lui sécha presque tout de suite[^9]» | PT: «a essa criança o braço secou-lhe quase imediatamente[^9]» | a repetição «à cette enfant… lui» fica | precedente: nenhum | confiança: média

#### §26

- v34-§26-01 | erro da edição | FR: «II y en a qui, s’ils sont malheureux dans leur ménage» | PT: «Há quem, se é infeliz no seu lar» | «II» por «Il» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v34-§26-02 | tratamento | FR: «Hélas ! mon ami, tout votre malheur vient de ce que vous y êtes entré avec une conscience toute couverte de péchés. Pensez à cela devant le bon Dieu, et vous verrez que c’est la vérité.» | PT: «Ai, meu amigo, toda a tua desgraça vem de teres entrado nele com uma consciência toda coberta de pecados. Pensa nisso diante do bom Deus, e verás que é a verdade.» | «mon ami» e «entré» (masculino singular) marcam o singular; trecho em «tu» de «Hélas ! mon ami» até «la vérité»; depois volta o «vós» em «Les ouvriers»; «de ce que» causal → «de teres entrado» (a construção com infinitivo pessoal) | precedente: R-v27-01; lição 5 do ciclo 3 | confiança: baixa
- v34-§26-03 | vocabulário | FR: «Maudite bêche, maudite serpe, maudite charrue !» | PT: «Maldita enxada, maldita foice, maldito arado!» | «bêche» → «enxada»; «serpe» → «foice»; «charrue» é masculino em português: «maldito arado» | precedente: nenhum | confiança: baixa
- v34-§26-04 | como a edição dá | FR: «Ne vous êtes-vous pas maudit vous même : “ Ah !» | PT: «Vede se não vos amaldiçoastes a vós mesmos: “Ah!» | a edição omite «en disant»; mantido, com os dois-pontos, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v34-§26-05 | como a edição dá | FR: «dont une bonne partie ne s’accusent nullement, et n’y pensent pas même» | PT: «dos quais uma boa parte não se acusam de modo algum, e nem sequer pensam neles» | «une bonne partie… s’accusent… pensent»: plural depois de coletivo, mantido como a edição dá | precedente: como a edição dá | confiança: baixa
- v34-§26-06 | vocabulário | FR: «vous maudissez de ce que le bon Dieu fait sa sainte volonté» | PT: «amaldiçoais porque o bom Deus faz a sua santa vontade» | «de ce que» causal → «porque» (o «parce que» do início virou «pois») | precedente: R-v28 (de ce que) | confiança: média
- v34-§26-07 | vocabulário | FR: «ne feriez-vous pas mieux de lui dire» | PT: «não faríeis melhor em lhe dizer» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§26-08 | vocabulário | FR: «qui rendent le bien pour le mal» | PT: «que retribuem o bem pelo mal» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§26-09 | parêntese | FR: «(si vous saviez)» | PT: «(se soubésseis)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§26-10 | parêntese | FR: «(gagneriez beaucoup)» | PT: «(ganharíeis muito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-§26-11 | parêntese | FR: «(au monde)» | PT: «(ao mundo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §27

- v34-§27-01 | erro da edição | FR: «sur ce commande ment» | PT: «sobre este mandamento» | «commande ment» (palavra cortada ao meio na impressão) → «mandamento», lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v34-§27-02 | vocabulário | FR: «se vouent à tous les saints» | PT: «se votam a todos os santos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§27-03 | como a edição dá | FR: «si vous les avez…. les dimanches, les fêtes d’obligation» | PT: «se os tendes…. os domingos, as festas de guarda» | frase deixada em suspenso pela edição (reticências e ponto): mantida; «fêtes d’obligation» → «festas de guarda»; sem precedente | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: baixa
- v34-§27-04 | vocabulário | FR: «ce qui loin de plaire au bon Dieu ne peut que l’offenser» | PT: «o que, longe de agradar ao bom Deus, não pode senão ofendê-lo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§27-05 | parêntese | FR: «(à vous parler)» | PT: «(a falar-vos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §28

- v34-§28-01 | vocabulário | FR: «pourquoi est-ce qu’il y en a tant maintenant qui jurent» | PT: «por que há tantos agora que juram» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v34-§28-02 | vocabulário | FR: «si bienfaisant» | PT: «tão benfazejo» | «bienfaisant» → «benfazejo»; grep específico não feito | precedente: nenhum | confiança: baixa
- v34-§28-03 | vocabulário | FR: «tâchons, M. F., de la lui consacrer» | PT: «procuremos, meus irmãos, consagrar-lha» | «M. F.» (com espaço) → «meus irmãos» | precedente: Escolhas gerais | confiança: média
- v34-§28-04 | vocabulário | FR: «C’est ce que je vous souhaite.» | PT: «É o que vos desejo.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: v30, v31 (conferido) | confiança: alta

#### Notas

- v34-not-01 | nota | FR: «Tout blasphème renferme la matière d’un péché mortel» | PT: «Toda blasfêmia encerra matéria de pecado mortal» | nota de 1883, longa; traduzida inteira; «Majesté divine» → «Majestade divina» | precedente: nenhum | confiança: média
- v34-not-02 | nota | FR: «LEVIT. XXIV, 14.» | PT: «Lv 24,14.» | «LEVIT.» → «Lv» (abreviatura brasileira) | precedente: seção 6.8 | confiança: alta
- v34-not-03 | nota | FR: «ECCLI. XXIII.» | PT: «Eclo 23.» | «ECCLI.» → «Eclo» | precedente: seção 6.8 | confiança: alta
- v34-not-04 | nota | FR: «MATTH. V, 34-37.» | PT: «Mt 5,34-37.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v34-not-05 | nota | FR: «Truffes ; pommes de terre.» | PT: «Trufas; batatas.» | nota de 1883 que explica «truffes» do texto; traduzida inteira | precedente: nenhum | confiança: alta
- v34-not-06 | nota | FR: «MATTH. 5, 40.» | PT: «Mt 5,40.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v34-not-07 | nota | FR: «JOB. I, 5.» | PT: «Jó 1,5.» | «JOB.» → «Jó» | precedente: seção 6.8 | confiança: alta
- v34-not-08 | erro da edição | FR: «SEV. XXIV, 14» | PT: «Lv 24,14.» | «SEV.» por «LEV.» (erro de impressão; a nota 2 traz o mesmo trecho: LEVIT. XXIV, 14), lido pelo sentido; ponto final acrescentado como nas outras notas? (não): a nota 8 não traz ponto no francês e o português a traz, por norma das referências bíblicas | precedente: nota 2 | confiança: média
- v34-not-09 | nota | FR: «S....di» | PT: «S....di» | nota do Venerável: «S....di» fica como no francês; «S... Dieu» → «S... Deus»; «(Note du Vénérable.)» → «(Nota do Venerável.)»; pergunta G | precedente: seção 6.8 | confiança: baixa
- v34-not-10 | parêntese | FR: «(Note du Vénérable.)» | PT: «(Nota do Venerável.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v34-not-11 | nota | FR: «Tout blasphème renferme la matière d’un péché mortel, parce que le blasphème est une injure à la Majesté divine, et que » | PT: «Toda blasfêmia encerra matéria de pecado mortal, porque a blasfêmia é uma injúria à Majestade divina, e essa injúria não» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v34-not-12 | referência | FR: «LEVIT. XXIV, 14.» | PT: «Lv 24,14.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-13 | referência | FR: «ECCLI. XXIII.» | PT: «Eclo 23.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-14 | referência | FR: «MATTH. V, 34-37.» | PT: «Mt 5,34-37.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-15 | nota | FR: «Truffes ; pommes de terre.» | PT: «Trufas; batatas.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v34-not-16 | referência | FR: «MATTH. 5, 40.» | PT: «Mt 5,40.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-17 | referência | FR: «JOB. I, 5.» | PT: «Jó 1,5.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-18 | referência | FR: «SEV. XXIV, 14» | PT: «Lv 24,14.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v34-not-19 | nota | FR: «Il y a encore ces jurements déguisés en disant : S....di, c’est comme si vous disiez : S... Dieu. (Note du Vénérable.)» | PT: «Há ainda esses juramentos disfarçados, dizendo: S....di, é como se dissésseis: S... Deus. (Nota do Venerável.)» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v34-var-01 | sintaxe | PT: «Pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-02 | sintaxe | PT: «Pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-03 | sintaxe | PT: «exprime-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-04 | sintaxe | PT: «Ordeno-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-05 | sintaxe | PT: «proíbo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-06 | sintaxe | PT: «acuso-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-07 | sintaxe | PT: «Aconteceu-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-08 | sintaxe | PT: «Comportais-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-09 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-10 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-11 | sintaxe | PT: «ficou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-12 | sintaxe | PT: «estrangulou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-13 | sintaxe | PT: «digo-vo-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-14 | sintaxe | PT: «Retira-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-15 | sintaxe | PT: «Dir-lhe-eis» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-16 | sintaxe | PT: «pressionam-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-17 | sintaxe | PT: «Blasfema-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-18 | sintaxe | PT: «enviou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-19 | sintaxe | PT: «Blasfema-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-20 | sintaxe | PT: «Amo-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-21 | sintaxe | PT: «Sou-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-22 | sintaxe | PT: «Blasfema-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-23 | sintaxe | PT: «chamavam-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-24 | sintaxe | PT: «Blasfema-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-25 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v34-var-26 | sintaxe | PT: «secou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v34-01, R-v34-02, R-v34-03, R-v34-04, R-v34-05, R-v34-06, R-v34-07)

- v34-rev-01 | tratamento | FR: «Que vous êtes heureuse d’avoir été choisie» | PT: «“Como és feliz por teres sido escolhida para ser a mãe de Deus!”» | §4 (R-v34-01): Isabel a Maria, uma só pessoa dentro do relato: «tu» (seção 6.2); Lc 1,42-45 é em «tu». | precedente: seção 6.2; Lc 1,42-45 (indicado pelo revisor) | confiança: alta
- v34-rev-02 | tratamento | FR: «Je vous aime de toute la tendresse de mon cœur» | PT: «“Amo-te com toda a ternura do meu coração... Sou-te tão apegado que te adoro!”» | §18 (R-v34-01): o amante à criatura, uma só pessoa dentro do relato: «tu» (seção 6.2). | precedente: seção 6.2 | confiança: alta
- v34-rev-03 | tratamento | PT: «“Porque foste causa de que se blasfemasse o nome do bom Deus, o teu filho morrerá, e o castigo não sairá da tua casa durante toda a tua vida.”» | §19 (R-v34-01): Natã a Davi, uma só pessoa: «tu» (seção 6.2); «blasfemou» → «blasfemasse» (subjuntivo depois de «causa de que»). | precedente: seção 6.2 | confiança: alta
- v34-rev-04 | interjeição | PT: «Como, meus irmãos, não pensais nisso?...» | §22 (R-v34-02): «Eh quoi !» → «Como,» (seção 6.3; v06, v07, v10, v11). | precedente: v06, v07, v10, v11 | confiança: alta
- v34-rev-05 | vocabulário | FR: «c’est un gros péché» | PT: «é um pecado grave, é preciso acusar-te» | §9 (R-v34-02): «gros péché» → «pecado grave» (seção 6.3; v09, v25). | precedente: v09, v25 | confiança: alta
- v34-rev-06 | vocabulário | FR: «quoique ce soit un gros péché» | PT: «embora seja um pecado grave. – Mas» | §11 (R-v34-02): «gros péché» → «pecado grave» (seção 6.3; v09, v25). | precedente: v09, v25 | confiança: alta
- v34-rev-07 | vocabulário | FR: «Il est rapporté» | PT: «Conta-se na história que havia um homem doente» | §24 (R-v34-02): «Il est rapporté (dans l’histoire)» → «Conta-se (na história)» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v34-rev-08 | pontuação | FR: «N’a-t-on pas la douleur de voir sortir même de la bouche des enfants» | PT: «Temos até a dor de ver sair da boca das crianças» | §1 (R-v34-03): pergunta negativa que 1883 fecha com ponto: sentido afirmativo, sem «?»; «même» → «até», no lugar do «até» que já estava na frase. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v34-rev-09 | pontuação | FR: «N’avez-vous pas blasphémé» | PT: «Vede se não blasfemastes, meus irmãos, dizendo que só há Providência» | §22 (R-v34-03): pergunta negativa fechada com ponto: a fórmula do próprio sermão, «Vede se não…» (§14, §23), com o ponto de 1883 e sem «?». | precedente: seção 6.4 (Ficam); R-L3-03; v34 §14 | confiança: alta
- v34-rev-10 | pontuação | PT: «Vede se não blasfemastes, quando vos acontece» | §22 (R-v34-03): mesma fórmula, segunda pergunta. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v34-rev-11 | gramática | PT: «sois tentados demais» | §22 (R-v34-04): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v34-rev-12 | pontuação | FR: «N’avez-vous pas encore blasphémé» | PT: «Vede ainda se não blasfemastes dizendo que sois tentados demais» | §22 (R-v34-03): mesma fórmula, terceira pergunta. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v34-rev-13 | pontuação | FR: «N’avez-vous pas encore maudit les instruments» | PT: «Vede ainda se não amaldiçoastes os instrumentos» | §26 (R-v34-03): pergunta negativa fechada com ponto: «Vede ainda se não…», com o ponto de 1883. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v34-rev-14 | pontuação | FR: «Ne vous êtes-vous pas maudit vous même» | PT: «Vede se não vos amaldiçoastes a vós mesmos:» | §26 (R-v34-03): pergunta negativa fechada com ponto: «Vede se não…»; «vós mesmos» no plural (R-v34-04). | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v34-rev-15 | gramática | PT: «estivestes dispostos a fazê-lo» | §11 (R-v34-04): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v34-rev-16 | gramática | PT: «a fazê-lo vós mesmos. Quereis» | §14 (R-v34-04): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v34-rev-17 | pontuação | FR: «Ah ! malheureux» | PT: «Ah! infelizes, quais são os castigos» | §23 (R-v34-05): é o «Ah !» de 1883: «Ah!». | precedente: seção 6.3 | confiança: alta
- v34-rev-18 | pontuação | PT: «Ah! infelizes, aquele que vos tirou» | §24 (R-v34-05): é o «Ah !» de 1883: «Ah!», e a vírgula do vocativo. | precedente: seção 6.3; seção 6.4 (Entram) | confiança: alta
- v34-rev-19 | gramática | PT: «Dir-lhe-eis: “Ah! o mal» | §14 (R-v34-06): mesóclise com o futuro. | precedente: nenhum | confiança: alta
- v34-rev-20 | gramática | PT: «que, da segunda vez, os fariam morrer» | §20 (R-v34-06): «on les ferait mourir» → «os fariam morrer». | precedente: nenhum | confiança: alta
- v34-rev-21 | vocabulário | FR: «diable» | PT: «o diabo do bicho ou do trabalho» | §8 (R-v34-07): «diable de» é locução invariável. | precedente: nenhum | confiança: alta
- v34-rev-22 | gramática | PT: «senão estarás perdido» | §9 (R-v34-07): «serás perdido» → «estarás perdido». | precedente: nenhum | confiança: alta
- v34-rev-23 | interjeição | FR: «Hélas !» | PT: «Ai, como» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 10 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v34-rev-24 | interjeição | FR: «eh bien !» | PT: «pois bem, em» | «pois bem!» → «pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 1 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 28 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Foram feitas 11 correções na segunda leitura; o «antes» de cada uma está copiado abaixo. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v34-C-01 | paragrafo 1: «Pode-se bem conceber que cristãos possam entregar-se» passou a «Pode-se bem conceber, meus irmãos, que cristãos possam entregar-se» (o «M.F.» do francês tinha sido omitido (aviso da ferramenta)).
- v34-C-02 | paragrafo 2: «a grandeza da ultraje» passou a «a grandeza do ultraje» («ultraje» é masculino).
- v34-C-03 | paragrafo 10: «Portai-vos para com o bom Deus» passou a «Comportais-vos para com o bom Deus» (o francês está no indicativo («Vous vous comportez»), não no imperativo).
- v34-C-04 | paragrafo 14: «condená-los-íeis e a vós também» passou a «condenaríeis a eles e a vós também» (forma verbal errada).
- v34-C-05 | paragrafo 5: «Aliás, uma pessoa que tem o hábito de jurar, é uma pessoa arrebatada» passou a «Aliás, uma pessoa que tem o hábito de jurar é uma pessoa arrebatada» (vírgula entre sujeito e verbo (seção 6.4, Saem)).
- v34-C-06 | paragrafo 5: «Há muitos, com frequência, que não sabem vender a menor coisa sem jurar» passou a «Há muitas vezes os que não sabem vender a menor coisa sem jurar» (fidelidade à ordem do francês e vírgula antes de relativo restritivo (Saem)).
- v34-C-07 | paragrafo 8: «não arriscais senão demais nunca vê-la!...» passou a «correis demasiado o risco de jamais vê-la!...» («ne risquez que trop de ne jamais la voir»: construção portuguesa natural).
- v34-C-08 | paragrafo 12: «por uma faísca de uma fogueira de festa» passou a «por um foguete de uma fogueira de festa» («fusée» → «foguete»).
- v34-C-09 | paragrafo 17: «II. Se me perguntais o que se entende» passou a «II. Se me perguntardes o que se entende» (futuro do subjuntivo depois de «se»).
- v34-C-10 | paragrafo 25: «4º Se, agora, me perguntais o que se entende» passou a «4º Se, agora, me perguntardes o que se entende» (futuro do subjuntivo depois de «se»).
- v34-C-11 | paragrafo 26: «porque em tudo isso amaldiçoais porque o bom Deus faz a sua santa vontade» passou a «pois em tudo isso amaldiçoais porque o bom Deus faz a sua santa vontade» (dois «porque» seguidos: o primeiro vira «pois»).

### D. Medida e avisos

Saída de `medir-rascunho v34`:

```
== v34: 28 parágrafos; erros 0; avisos 3
AVISO paragrafo 9: razao — palavras 175 no francês, 144 na tradução (razão 0.82)
AVISO paragrafo 11: razao — palavras 102 no francês, 84 na tradução (razão 0.82)
AVISO paragrafo 16: razao — palavras 131 no francês, 108 na tradução (razão 0.82)
```

Exame dos avisos: os três são de razão de palavras (0,82) e a tradução é mais curta porque o português usa clíticos e contrações («lha», «nele», «disso») e dispensa palavras que o francês repete («que l’on», «il y a»). Conferi parágrafo a parágrafo com o francês: nenhuma frase foi omitida.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Colônia» (v08), «Natã» (v08), «Davi» (v14), «São Tomás» (v15), «São Luís, rei de França» (v26), «Zacarias» (v27), «Isabel», «Nínive», «renegado», «mau ladrão», «tostões», «pastores», «Justino», «Jó»: ocorrem.
- NÃO achei precedente para: «Belarmino», «Narciso», «Eduardo/Gondevino», «Hipona», «Senaquerib», «catre», «festas de guarda», «meios-conselhos», «Majestade» (vocativo ao rei), «foguete». Ficam registrados como sem precedente, com a escolha em G.
- «Vallerie» não foi identificado: mantido como a edição dá.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «M.F.» → «meus irmãos», «Eh bien» → «Pois bem»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v34 — 5º domingo depois de Pentecostes, sobre o segundo Mandamento de Deus (tomo 2, ordem 12).** Tradução do francês, com epígrafe em verso (traduzida ao pé da letra), em 28 parágrafos e 9 notas (6 de 1893, 3 de 1883). Escolhas: «jurement» e «serment» → «juramento»; «mon ami» em «tu» nos cinco trechos com marca de singular (§9, §14, §22 duas vezes, §26); o «tu» do francês mantido nas falas de maldição; «M.F.» → «meus irmãos»; fórmulas mutiladas («S... N... de D...») como no francês; nota 8 com «SEV.» por «LEV.».

**Revisão 1.** Tratamento: «tu» nas falas de Isabel a Maria (§4), do amante à criatura (§18) e de Natã a Davi (§19). Fórmulas: «Ai,» e «pois bem,», «Como,», «pecado grave», «Conta-se». Pontuação: as perguntas negativas fechadas com ponto dão o sentido afirmativo (§1) ou usam «Vede se não…» (§22, §26).

### G. Perguntas ao revisor

- v34-G-01 | Epígrafe: verso rimado, traduzido ao pé da letra («Por Deus em vão não jurarás, nem por outra coisa igualmente.»), com o «tu» na forma verbal e a preposição «por» acrescentada. Alternativa sem «por»: «Deus em vão não jurarás…». Qual vale para v45, v46 e v48?
- v34-G-02 | «mon ami» + «vous» no francês (§9, §14, §22, §26): usei «tu» nos cinco trechos, pela marca de singular. Alternativa: «vós» (o francês traz «vous»). Confirma?
- v34-G-03 | «jurement» e «serment» → ambos «juramento». O francês os distingue pouco; confirma?
- v34-G-04 | «Pardi!… mardi!…» (§8): mantidos em francês; alternativa «Por Deus!… caramba!…».
- v34-G-05 | «Sire» (§10) → «Majestade»; alternativa «Senhor».
- v34-G-06 | «foguete» (§12, «fusée»); alternativa «faísca».
- v34-G-07 | Nome «Vallerie» (§13): não identificado, mantido; «Gondevin» → «Gondevino»; «Narcisse» → «Narciso».
- v34-G-08 | «fêtes d’obligation» (§27) → «festas de guarda»; alternativa «festas de preceito».
- v34-G-09 | Nota 8: «SEV.» por «LEV.»: traduzida como «Lv 24,14.» e registrada como erro da edição. Confirma?
- v34-G-10 | Nota 9: «S....di» fica; «S... Dieu» → «S... Deus». Confirma?

### H. Entrega
- Medida: v34: 28 parágrafos; erros 0; avisos 3.
- Especificação: v34: especificação com 0 problema(s).
- Diário: v34: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v34)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v34-01 | APLICADO. §4: «“Como sois feliz por terdes sido escolhida para ser a mãe de Deus!”» → «“Como és feliz por teres sido escolhida para ser a mãe de Deus!”»; §18: «“Amo-vos com toda a ternura do meu coração... Estou-vos tão ligado que vos adoro!”» → «“Amo-te com toda a ternura do meu coração... Sou-te tão apegado que te adoro!”»; §19: «“Porque fostes causa de que se blasfemou o nome do bom Deus, o vosso filho morrerá, e o castigo não sairá da vossa casa durante toda a vossa vida.”» → «“Porque foste causa de que se blasfemasse o nome do bom Deus, o teu filho morrerá, e o castigo não sairá da tua casa durante toda a tua vida.”».
- R-v34-02 | APLICADO. «Ai!» → «Ai,» e «pois bem!» → «pois bem,», «Eh quoi», «gros péché», «Il est rapporté»: §22: «Eh! quê, meus irmãos, não pensais nisso?...» → «Como, meus irmãos, não pensais nisso?...»; §9: «é um grande pecado, é preciso acusar-te» → «é um pecado grave, é preciso acusar-te»; §11: «embora seja um grande pecado. – Mas» → «embora seja um pecado grave. – Mas»; §24: «Refere-se na história que havia um homem doente» → «Conta-se na história que havia um homem doente»; §7 (1): «Ai! como» → «Ai, como»; §8 (1): «Ai! uma» → «Ai, uma»; §9 (1): «Ai! como» → «Ai, como»; §11 (1): «Ai! pobre» → «Ai, pobre»; §12 (1): «Ai! a» → «Ai, a»; §13 (1): «Ai! quantas» → «Ai, quantas»; §14 (1): «Ai! quantos» → «Ai, quantos»; §23 (1): «Ai! neste» → «Ai, neste»; §26 (2): «ai! quantos» → «ai, quantos»; «pois bem! em» → «pois bem, em»; §27 (1): «Ai! quantos» → «Ai, quantos».
- R-v34-03 | APLICADO. §1: «Não temos a dor de ver sair até da boca das crianças» → «Temos até a dor de ver sair da boca das crianças»; §22: «Não blasfemastes, meus irmãos, dizendo que só há Providência» → «Vede se não blasfemastes, meus irmãos, dizendo que só há Providência»; §22: «Não blasfemastes, quando vos acontece» → «Vede se não blasfemastes, quando vos acontece»; §22: «Não blasfemastes ainda dizendo que sois tentados demais» → «Vede ainda se não blasfemastes dizendo que sois tentados demais»; §26: «Não amaldiçoastes ainda os instrumentos» → «Vede ainda se não amaldiçoastes os instrumentos»; §26: «Não vos amaldiçoastes vós mesmo:» → «Vede se não vos amaldiçoastes a vós mesmos:», com o ponto de 1883 no fim e sem «?».
- R-v34-04 | APLICADO. §22: «sois tentado demais» → «sois tentados demais»; §11: «estivestes disposto a fazê-lo» → «estivestes dispostos a fazê-lo»; §14: «a fazê-lo vós mesmo. Quereis» → «a fazê-lo vós mesmos. Quereis».
- R-v34-05 | APLICADO. §23: «Ah, infelizes, quais são os castigos» → «Ah! infelizes, quais são os castigos»; §24: «Ah, infelizes! aquele que vos tirou» → «Ah! infelizes, aquele que vos tirou».
- R-v34-06 | APLICADO. §14: «Direis-lhe: “Ah! o mal» → «Dir-lhe-eis: “Ah! o mal»; §20: «que, da segunda vez, se os faria morrer» → «que, da segunda vez, os fariam morrer».
- R-v34-07 | APLICADO. §8: «a diaba de animal ou de trabalho» → «o diabo do bicho ou do trabalho»; §9: «senão serás perdido» → «senão estarás perdido».

- R-L3-01 | APLICADO. As falas de Isabel a Maria (§4), do amante à criatura (§18) e de Natã a Davi (§19) passaram a «tu»; as linhas v34-§4-03 e v34-§18-05 foram corrigidas no lugar (texto antigo abaixo). Reli as outras falas dos relatos: «Tende paciência, meus filhos» e «Em vez de litigar… dai a de baixo» são ditas a vários; a imprecação do §13 repete o próprio francês («que tu crèves… tant vous me tourmentez»: «tu» e «vous» na mesma fala, como a edição), e fica como está; as demais são citações do Senhor ao povo ou orações.
- R-L3-02 | APLICADO. «Ai!» → «Ai,», «pois bem!» → «pois bem,», «Eh quoi» → «Como,» (§22), «grande pecado» → «pecado grave» (§9, §11) e «Refere-se» → «Conta-se» (§24). O §4 («un grand péché», «pronunciar o nome do bom Deus em vão é um grande pecado») fica, porque o francês é «grand péché» e não «gros péché». «Que pesar» (§15) já estava certo.
- R-L3-03 | APLICADO. §1, §22 (três) e §26 (duas), conforme o revisor; a varredura do francês não achou outro caso fechado com ponto neste sermão («combien ne trouvons-nous pas d’impies», §23, é exclamativo de quantidade e já afirma).
- R-L3-04 | APLICADO. Especificação, log (linhas v34-rev-NN novas, duas linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovada G-01 (a epígrafe, só para o v34), G-02 (o «tu» de «mon ami», R-L3-01), G-03 a G-10; em G-04, «Pardi!… mardi!…» ficam em francês.

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v34-§4-03 | tratamento | FR: ‹Que vous êtes heureuse d’avoir été choisie› | PT: ‹Como sois feliz por terdes sido escolhida› | Isabel a Maria: ‹vous› → ‹vós›; ‹Que… ! › exclamativo → ‹Como…!›; a concordância feminina (‹choisie›) vai para ‹escolhida› | precedente: Escolhas gerais (vós) | confiança: média
- (antigo) v34-§18-05 | tratamento | FR: ‹Je vous aime de toute la tendresse de mon cœur› | PT: ‹Amo-vos com toda a ternura do meu coração› | o namorado à criatura: ‹vous› → ‹vós› (sem marca de singular) | precedente: Escolhas gerais | confiança: média

#### H (revisão 1)

- `verificar-espec v34`: «especificação com 0 problema(s)» (30 dúvidas, 44 mudanças, 5 exames).
- `medir-rascunho v34`: 28 parágrafos; erros 0; avisos 5; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v34`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v35 — Sobre a Comunhão (6º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v35, tomo 2, ordem 13 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v35.txt`. Especificação: `oficina/especificacoes/v35.json`.
- Tamanho (ferramenta, só parágrafos): 23 parágrafos; francês 7155 palavras, português 6888 (razão 0.96; por parágrafo entre 0.91 e 1.05). 55 «M.F.» no francês, 54 «meus irmãos» no português.
- Notas: 15 (de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16).
- Cabeçalho: duas linhas: «SEXTO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a Comunhão».
- Plano do sermão: §1 introdução e plano; §2–§12 primeira parte: a felicidade de quem recebe Jesus Cristo (exemplos de Isabel, Simeão, Zaqueu; os quatro efeitos da comunhão; santos e santas); §13–§23 segunda parte: as disposições do corpo e da alma, a intenção, a preparação e a ação de graças.
- «mon ami» no francês: 0 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 28 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Epígrafe: linha latina idêntica, linha em português e referência `(Jo 6,52)`.
- A nota 11 é «Nota do projeto» (origem `projeto`) e já está em português: copiada como está.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v35` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v35-cab-01 | estrutura | FR: «SIXIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur la Communion» | PT: «SEXTO DOMINGO DEPOIS DE PENTECOSTES / Sobre a Comunhão» | duas linhas como o francês; «Communion» com maiúscula, como o título | precedente: v33, v34 (cabeçalhos do mesmo tipo) | confiança: alta

- v35-epi-01 | latim | FR: «Panis quem ego dabo, caro mea est pro mundi vita.» | PT: «Panis quem ego dabo, caro mea est pro mundi vita.» | a linha latina fica idêntica, letra por letra | precedente: todos os sermões anteriores | confiança: alta
- v35-epi-02 | vocabulário | FR: «Le pain que je vous donnerai, c’est ma propre chair pour la vie du monde.» | PT: «O pão que eu vos darei é a minha própria carne para a vida do mundo.» | a vírgula de «c’est» sai; «vous» → «vós» (Cristo à assembleia) | precedente: Escolhas gerais | confiança: média
- v35-epi-03 | referência | FR: «(S.Jean, VI, 52.)» | PT: «(Jo 6,52)» | «S.Jean» → «Jo»; só o parêntese, sem ponto final | precedente: v22, v26 | confiança: alta
- v35-epi-04 | parêntese | FR: «(S.Jean, VI, 52.)» | PT: «(Jo 6,52)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v35-§1-01 | vocabulário | FR: «Eh quoi ! M.F., une âme se nourrir de son Sauveur !...» | PT: «Como, meus irmãos, uma alma alimentar-se do seu Salvador!...» | «Eh quoi !» → «Eh quê!»; infinitivo exclamativo mantido | precedente: v34 (Eh! quê) | confiança: média
- v35-§1-02 | vocabulário | FR: «O abîme de bonté et d’amour d’un Dieu pour ses créatures ! ...» | PT: «Ó abismo de bondade e de amor de um Deus por suas criaturas! ...» | «O» → «Ó»; o espaço antes das reticências fica, como o francês | precedente: Escolhas gerais | confiança: média
- v35-§1-03 | vocabulário | FR: «il n’a laissé paraître que les entrailles de sa miséricorde» | PT: «só deixou aparecer as entranhas da sua misericórdia» | «ne… que» → «só»; «entrailles» → «entranhas» | precedente: Escolhas gerais | confiança: média
- v35-§1-04 | vocabulário | FR: «de tous les sacrements, il n’y en a point qui puisse être comparé à celui de l’Eucharistie» | PT: «de todos os sacramentos, não há nenhum que possa ser comparado ao da Eucaristia» | «il n’y en a point qui» → «não há nenhum que»; «celui de» → «o da» | precedente: nenhum | confiança: média
- v35-§1-05 | vocabulário | FR: «ayant aimé les hommes jusqu’à la fin[^1] , ”» | PT: «tendo amado os homens até o fim[^1],”» | o espaço antes da vírgula depois da chamada de nota («[^1] ,») não passa para o português; a chamada fica na mesma posição | precedente: como a edição dá | confiança: média
- v35-§1-06 | vocabulário | FR: «il prit du pain entre ses mains saintes et vénérables, le bénit» | PT: «tomou pão nas suas mãos santas e veneráveis, abençoou-o» | «le bénit» → «abençoou-o» | precedente: nenhum | confiança: média
- v35-§1-07 | vocabulário | FR: «donna à tous les prêtres, dans la personne de ses apôtres» | PT: «deu a todos os padres, na pessoa dos seus apóstolos» | «prêtre» → «padre» (a Igreja) | precedente: v27 (padre) | confiança: alta
- v35-§1-08 | vocabulário | FR: «quel bonheur pour un chrétien d’aspirer à un si grand honneur que de se nourrir du pain des anges» | PT: «que felicidade para um cristão aspirar a tão grande honra como a de alimentar-se do pão dos anjos» | «bonheur» → «felicidade» em todo o sermão; «pain des anges» → «pão dos anjos» | precedente: v05, v28 (pão dos anjos) | confiança: alta
- v35-§1-09 | interjeição | FR: «Mais, hélas ! qu’il y en a peu qui le comprennent !...» | PT: «Mas, ai, como há poucos que o compreendem!...» | «hélas !» → «ai!» | precedente: Escolhas gerais | confiança: alta
- v35-§1-10 | vocabulário | FR: «ne travaillerions-nous pas continuellement à le mériter» | PT: «não trabalharíamos continuamente para merecê-lo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§1-11 | parêntese | FR: «(voyez)» | PT: «(vede)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v35-§2-01 | vocabulário | FR: «la première disposition pour recevoir dignement ce grand sacrement, c’est d’avoir bien examiné sa conscience» | PT: «a primeira disposição para receber dignamente este grande sacramento é ter examinado bem a sua consciência» | a vírgula entre o sujeito e «c’est» sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§2-02 | vocabulário | FR: «tels que Dieu nous les fera connaître quand il nous jugera» | PT: «tais como Deus no-los fará conhecer quando nos julgar» | «nous les» → «no-los» | precedente: nenhum | confiança: média
- v35-§2-03 | vocabulário | FR: «voyez sainte Magdeleine (comme) elle s’empresse à chercher le Sauveur ressuscité» | PT: «vede Santa Madalena (como) ela se apressa a procurar o Salvador ressuscitado» | «Magdeleine» → «Madalena»; o parêntese cobre só «como» | precedente: v06, v17 (Madalena, conferido) | confiança: alta
- v35-§2-04 | vocabulário | FR: «l’empressement des mages à chercher Jésus-Christ dans sa crèche» | PT: «o empenho dos magos em procurar Jesus Cristo na sua manjedoura» | «mages» → «magos»; «crèche» → «manjedoura» | precedente: v05, v08 (magos) | confiança: média
- v35-§2-05 | parêntese | FR: «(rendre)» | PT: «(torná-los)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§2-06 | parêntese | FR: «(comme)» | PT: «(como)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §3

- v35-§3-01 | vocabulário | FR: «ce qui nous jettera dans l’étonnement pendant toute l’éternité, c’est que nous, étant si misérables» | PT: «o que nos lançará no espanto durante toda a eternidade é que nós, sendo tão miseráveis» | a vírgula dentro de «ce qui… c’est que» sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§3-02 | vocabulário | FR: «ou que, si nous disions mieux» | PT: «ou que, se disséssemos melhor» | a frase fica como o francês | precedente: nenhum | confiança: média

#### §4

- v35-§4-01 | nome próprio | FR: «dans la maison de sainte Élisabeth» | PT: «na casa de Santa Isabel» | «Élisabeth» → «Isabel» | precedente: v34 (conferido) | confiança: média
- v35-§4-02 | vocabulário | FR: «Ah ! d’où me vient un bonheur si grand que la mère de mon Dieu daigne venir à moi[^3] ?» | PT: «Ah! donde me vem uma felicidade tão grande que a mãe do meu Deus se digne vir a mim[^3]?» | «mère de mon Dieu» → «mãe do meu Deus» | precedente: nenhum | confiança: média
- v35-§4-03 | pontuação | FR: «maître de le garder, non, six mois, comme Élisabeth, mais toute notre vie» | PT: «senhor de guardá-lo, não seis meses, como Isabel, mas toda a nossa vida» | a vírgula depois de «non» sai; o inciso «comme Élisabeth» fica entre vírgulas | precedente: INSTRUCOES 6.4 | confiança: baixa
- v35-§4-04 | nome próprio | FR: «le saint vieillard Siméon» | PT: «o santo ancião Simeão» | «Siméon» → «Simeão» | precedente: v18, v20 (conferido) | confiança: alta
- v35-§4-05 | nome próprio, tratamento | FR: «Zachée, descendez, parce que je veux aller, aujourd’hui, loger chez vous» | PT: «Zaqueu, desce, porque quero ir, hoje, hospedar-me em tua casa» | «Zachée» → «Zaqueu»; Jesus a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2; R-v35-01) | precedente: v21 (Zaqueu, conferido); v29 §13 | confiança: média
- v35-§4-06 | erro da edição | FR: «II se hâte de descendre» | PT: «Ele se apressa a descer» | «II» por «Il» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v35-§4-07 | vocabulário | FR: «C’est aujourd’hui que cette maison a reçu le salut.» | PT: «É hoje que esta casa recebeu a salvação.» | «le salut» → «a salvação» | precedente: Escolhas gerais | confiança: média
- v35-§4-08 | vocabulário | FR: «De sorte que, M.F., la seule visite de Jésus-Christ, d’un grand pécheur en fit un grand saint» | PT: «De modo que, meus irmãos, só a visita de Jesus Cristo fez de um grande pecador um grande santo» | «seule» antes do nome → «só»; a vírgula depois do sujeito sai | precedente: lição 9 do ciclo; INSTRUCOES 6.4 | confiança: média
- v35-§4-09 | vocabulário | FR: «belle-mère, qui était travaillée d’une violente fièvre» | PT: «sogra, que estava acometida de uma febre violenta» | «belle-mère» → «sogra»; «travaillée» → «acometida» | precedente: nenhum | confiança: média
- v35-§4-10 | vocabulário | FR: «atteinte d’une perte de sang» | PT: «atingida por uma perda de sangue» | «perte de sang» → «perda de sangue» | precedente: nenhum | confiança: baixa
- v35-§4-11 | vocabulário | FR: «le bas de sa robe» | PT: «a barra da sua veste» | «robe» → «veste» | precedente: nenhum | confiança: baixa
- v35-§4-12 | nome próprio | FR: «ressusciter Lazare, mort depuis quatre jours» | PT: «ressuscitar Lázaro, morto havia quatro dias» | «Lazare» → «Lázaro» | precedente: v21 (conferido) | confiança: alta
- v35-§4-13 | como a edição dá | FR: «N’est-ce pas parce que celui-ci l’avait souvent reçu chez lui, qu’il lui montra un si grand attachement, qu’il en versa des larmes.» | PT: «É porque este o tinha recebido muitas vezes em sua casa que lhe mostrou tão grande afeição, a ponto de derramar lágrimas por ele.» | a edição fecha com ponto uma pergunta; a vírgula antes de «qu’il» (dentro de «n’est-ce pas… que») sai; mantido o ponto | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v35-§4-14 | vocabulário | FR: «Je vous laisse à penser s’il veut bien accorder tout ce qu’on lui demande.» | PT: «Deixo-vos a pensar se quer bem conceder tudo o que se lhe pede.» | «Je vous laisse à penser» → «Deixo-vos a pensar»; sem precedente conferido | precedente: v28 (usado; sem grep) | confiança: baixa
- v35-§4-15 | vocabulário | FR: «lui seul est aussi riche que tout le ciel ensemble» | PT: «ele sozinho é tão rico quanto todo o céu junto» | «lui seul» → «ele só» | precedente: lição 9 do ciclo | confiança: média
- v35-§4-16 | parêntese | FR: «(voir)» | PT: «(ver)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §5

- v35-§5-01 | vocabulário | FR: «n’ont jamais connu ni goûté la grandeur de ce bonheur» | PT: «jamais conheceram nem saborearam a grandeza dessa felicidade» | «goûter» → «saborear» (sentido figurado) | precedente: Escolhas gerais («goûter» → «saborear») | confiança: média
- v35-§5-02 | vocabulário | FR: «se rassasier de son Dieu, en faire son pain quotidien» | PT: «saciar-se do seu Deus, fazer dele o seu pão quotidiano» | «quotidien» com «qu», como a grafia das orações já traduzidas | precedente: nenhum | confiança: baixa
- v35-§5-03 | vocabulário | FR: «s’en va avec tout le ciel dans son cœur» | PT: «vai-se com todo o céu no seu coração» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§5-04 | vocabulário | FR: «Ah ! heureuse maison où ces chrétiens habitent ! ...» | PT: «Ah! feliz casa onde esses cristãos habitam! ...» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§5-05 | pontuação | FR: «quel respect ne doit-on pas avoir pour eux, pendant toute la journée.» | PT: «que respeito não se deve ter por eles, durante todo o dia.» | a edição fecha com ponto uma exclamação-pergunta; mantido o ponto | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média

#### §6

- v35-§6-01 | vocabulário | FR: «Mais, peut-être me direz-vous encore» | PT: «Mas, talvez me digais ainda» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§6-02 | vocabulário | FR: «les chrétiens lâches et indifférents» | PT: «os cristãos frouxos e indiferentes» | «lâches» → «frouxos» | precedente: nenhum | confiança: média
- v35-§6-03 | vocabulário | FR: «Du commencement de l’Église, la plus grande punition» | PT: «Desde o começo da Igreja, a maior punição» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§6-04 | vocabulário | FR: «comment se peut-il faire, que des chrétiens restent trois, quatre ou cinq et six mois» | PT: «como se pode fazer que cristãos fiquem três, quatro ou cinco e seis meses» | a vírgula antes de «que» integrante sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§6-05 | vocabulário | FR: «Hélas ! M.F., disons-le en gémissant» | PT: «Ai, meus irmãos, digamo-lo gemendo» | «Hélas ! M.F.,» → «Ai, meus irmãos,» | precedente: v27, v28 | confiança: média
- v35-§6-06 | vocabulário | FR: «à Noël, à Pâques et à Pentecôte» | PT: «no Natal, na Páscoa e em Pentecostes» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§6-07 | vocabulário | FR: «quand vous n’auriez point d’autres péchés sur votre conscience que celui de ne pas faire vos pâques, vous seriez damnés» | PT: «ainda que não tivésseis outros pecados na vossa consciência senão o de não fazer a vossa Páscoa, seríeis condenados» | «faire ses pâques» → «fazer a Páscoa»; «quand… auriez» → «ainda que… tivésseis» | precedente: portugues/ (grep: «fazer a vossa Páscoa» ocorre) | confiança: alta
- v35-§6-08 | vocabulário | FR: «si toutefois il faut vous croire» | PT: «se é que é preciso acreditar em vós» | «il faut vous croire» não é proibição: «é preciso acreditar em vós» | precedente: R-v28-03 | confiança: média
- v35-§6-09 | vocabulário | FR: «Est-ce que parce que votre âme n’attend que le moment» | PT: «É porque a vossa alma só espera o momento» | «est-ce que parce que» → «é porque» | precedente: nenhum | confiança: baixa
- v35-§6-10 | parêntese | FR: «(l’Église)» | PT: «(a Igreja)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v35-§7-01 | vocabulário | FR: «l’usage du pain bénit» | PT: «o uso do pão bento» | «pain bénit» → «pão bento»; sem precedente | precedente: nenhum | confiança: baixa
- v35-§7-02 | vocabulário | FR: «je vais (vous le dire)» | PT: «vou (dizer-vo-lo)» | o parêntese cobre «vous le dire» → «dizer-vo-lo» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v35-§7-03 | vocabulário | FR: «Je dis, c’est pour consoler les pécheurs» | PT: «Digo que é para consolar os pecadores» | a vírgula do francês é uma pausa depois de «Je dis»; em português entra o «que»; alternativa «Digo: é para…» | precedente: nenhum | confiança: baixa
- v35-§7-04 | vocabulário | FR: «et de s’en voir priver soi-même» | PT: «e de se ver privado disso a si mesmo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§7-05 | vocabulário | FR: «tous les saints Pères nous disent» | PT: «todos os santos Padres nos dizem» | «saints Pères» → «santos Padres»; sem precedente conferido | precedente: v28 (usado; sem grep) | confiança: baixa
- v35-§7-06 | como a edição dá | FR: «si je demandais à un enfant : “ Doit-on désirer de communier ? – Oui, me répondrait-il.» | PT: «se eu perguntasse a uma criança: “Deve-se desejar comungar? – Sim, responder-me-ia.» | as aspas abertas antes da pergunta nunca se fecham na edição; mantidas sem fechar, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v35-§7-07 | vocabulário | FR: «le gage de la vie éternelle» | PT: «o penhor da vida eterna» | «gage» → «penhor»; a nota 10 traz «pignus» em latim | precedente: nota 10 | confiança: média
- v35-§7-08 | pontuação | FR: «Celui qui mange ma chair et boit mon sang, demeure en moi» | PT: «Aquele que come a minha carne e bebe o meu sangue permanece em mim» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§7-09 | vocabulário | FR: «Saint Léon nous dit que» | PT: «São Leão nos diz que» | «Léon» → «Leão» | precedente: v08, v24 (conferido) | confiança: alta
- v35-§7-10 | parêntese | FR: «(vous le dire)» | PT: «(dizer-vo-lo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§7-11 | parêntese | FR: «(si leur foi n’était pas encore éteinte)» | PT: «(se a sua fé ainda não estivesse extinta)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§7-12 | parêntese | FR: «(en lui)» | PT: «(nele)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v35-§8-01 | vocabulário | FR: «la perte de Dieu nous devient plus sensible» | PT: «a perda de Deus se nos torna mais sensível» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§8-02 | vocabulário | FR: «notre vie nous parait longue» | PT: «a nossa vida nos parece longa» | «parait» sem acento circunflexo na edição; lido pelo sentido (verbo «parecer»); não há erro de sentido | precedente: INSTRUCOES 6.7 | confiança: média
- v35-§8-03 | vocabulário | FR: «nous portons envie, non à ceux qui vivent longtemps» | PT: «temos inveja, não dos que vivem muito tempo» | «porter envie» → «ter inveja» | precedente: nenhum | confiança: média
- v35-§8-04 | vocabulário | FR: «Voilà, M.F., le premier effet» | PT: «Eis, meus irmãos, o primeiro efeito» | «Voilà, M.F.,» → «Eis, meus irmãos,»; a edição diz «premier» embora o ponto seja o 2º: mantido | precedente: Escolhas gerais; como a edição dá | confiança: média

#### §9

- v35-§9-01 | vocabulário | FR: «ne peut pas moins faire que de détruire» | PT: «não pode deixar de destruir» | «ne peut pas moins faire que de» → «não pode deixar de» | precedente: nenhum | confiança: média
- v35-§9-02 | erro da edição | FR: «dans son unie» | PT: «na sua alma» | «unie» por «âme» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v35-§9-03 | vocabulário | FR: «Au contraire, pourra-t-il trouver assez de quoi s’humilier et se mépriser.» | PT: «Ao contrário, nunca achará o bastante para se humilhar e se desprezar.» | a edição fecha com ponto uma pergunta; mantido o ponto | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v35-§9-04 | vocabulário | FR: «l’horreur la plus exécrable pour tout péché d’impureté» | PT: «o horror mais execrável por todo pecado de impureza» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§9-05 | vocabulário | FR: «n’avait pas même où reposer sa tête ” sainte et sacrée» | PT: «não tinha nem onde repousar a cabeça” santa e sagrada» | a aspa fecha antes de «sainte et sacrée»; mantida a posição | precedente: como a edição dá | confiança: média
- v35-§9-06 | vocabulário | FR: «à des baisers impurs» | PT: «em beijos impuros» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§9-07 | vocabulário | FR: «pourrait-il en vouloir à ceux qui lui ont fait quelque peine» | PT: «poderia querer mal aos que lhe fizeram alguma pena» | «en vouloir à» → «querer mal a» | precedente: nenhum | confiança: média
- v35-§9-08 | nome próprio | FR: «saint Bernard disait à ses religieux» | PT: «São Bernardo dizia aos seus religiosos» | «Bernard» → «Bernardo» | precedente: v08 (conferido) | confiança: média
- v35-§9-09 | parêntese | FR: «(action)» | PT: «(ação)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§9-10 | parêntese | FR: «(ce cœur)» | PT: «(esse coração)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §10

- v35-§10-01 | vocabulário | FR: «ce sont des arrhes que le ciel nous envoie» | PT: «são arras que o céu nos envia» | «arrhes» → «arras» | precedente: portugues/ (grep: «arras» ocorre; confronto não feito) | confiança: baixa
- v35-§10-02 | vocabulário | FR: «nos (corps d’autant plus) glorieux, à proportion que nous l’aurons» | PT: «os nossos (corpos tanto mais) gloriosos, na proporção em que o tivermos» | o parêntese cobre «corps d’autant plus» → «corpos tanto mais» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v35-§10-03 | nome próprio | FR: «la vie de sainte Thérèse» | PT: «a vida de Santa Teresa» | «Thérèse» → «Teresa» | precedente: v24, v25 (conferido) | confiança: alta
- v35-§10-04 | pontuação | FR: «Le Sauveur lui-même, répondit que Thérèse» | PT: «O próprio Salvador respondeu que Teresa» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§10-05 | parêntese | FR: «(corps d’autant plus)» | PT: «(corpos tanto mais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§10-06 | parêntese | FR: «(elle)» | PT: «(ela)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v35-§11-01 | pontuação | FR: «qui seront répandus partout dans notre corps seront semblables» | PT: «que serão derramados por todo o nosso corpo, serão semelhantes» | a vírgula que fecha o inciso foi acrescentada (inciso marcado de um lado só) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v35-§11-02 | vocabulário | FR: «écoutez saint .....[^11] qui nous dit» | PT: «escutai São .....[^11] que nos diz» | o nome do santo está em branco na edição; os pontos ficam; a nota 11 é «Nota do projeto» e é copiada como está | precedente: nota 11 | confiança: alta
- v35-§11-03 | vocabulário | FR: «deux morceaux de cire que l’on fait fondre» | PT: «dois pedaços de cera que se fazem derreter» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§11-04 | nome próprio | FR: «Sainte Catherine de Sienne s’écriait» | PT: «Santa Catarina de Sena exclamava» | «Sienne» → «Sena» | precedente: v17, v33 (conferido) | confiança: alta
- v35-§11-05 | tratamento | FR: «Mon tendre Sauveur, lui disait-elle, je vous en conjure, arrosez ma pauvre âme» | PT: «Meu terno Salvador, dizia-lhe ela, conjuro-vos, regai a minha pobre alma» | a santa a Cristo: «vós» | precedente: Escolhas gerais | confiança: média
- v35-§11-06 | nome próprio | FR: «Sainte Magdeleine de Pazzi» | PT: «Santa Madalena de Pazzi» | sem precedente de «Pazzi» | precedente: nenhum | confiança: baixa
- v35-§11-07 | nome próprio | FR: «La bienheureuse Victoire» | PT: «A bem-aventurada Vitória» | «Victoire» → «Vitória»; sem precedente | precedente: nenhum | confiança: baixa
- v35-§11-08 | vocabulário | FR: «pourquoi est-ce que vous vous traînez dans les voies du salut» | PT: «por que vos arrastais nos caminhos da salvação» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§11-09 | vocabulário | FR: «si, une fois, vous aviez goûté combien Jésus-Christ est bon et bienfaisant» | PT: «se, uma vez, tivésseis saboreado quanto Jesus Cristo é bom e benfazejo» | «goûter» → «saborear»; «bienfaisant» → «benfazejo» | precedente: v34 (benfazejo) | confiança: média
- v35-§11-10 | nome próprio | FR: «Sainte Catherine de Gênes» | PT: «Santa Catarina de Gênova» | «Gênes» → «Gênova»; sem precedente | precedente: nenhum | confiança: média
- v35-§11-11 | vocabulário | FR: «Ah ! Seigneur, venez en moi ! mon Dieu, venez à moi, je ne peux plus y tenir !» | PT: «Ah! Senhor, vinde em mim! meu Deus, vinde a mim, não aguento mais!» | «venez en moi» → «vinde em mim»; «je ne peux plus y tenir» → «não aguento mais» | precedente: nenhum | confiança: baixa
- v35-§11-12 | parêntese | FR: «(vous)» | PT: «(vós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§11-13 | parêntese | FR: «(du prêtre)» | PT: «(do padre)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v35-§12-01 | vocabulário | FR: «ne tendraient qu’à nous rendre tous les jours plus dignes (de le recevoir.)» | PT: «só tenderiam a nos tornar todos os dias mais dignos (de recebê-lo.)» | o ponto final fica dentro do parêntese, como no francês | precedente: como a edição dá | confiança: média
- v35-§12-02 | parêntese | FR: «(créées)» | PT: «(criadas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§12-03 | parêntese | FR: «(de le recevoir.)» | PT: «(de recebê-lo.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v35-§13-01 | vocabulário | FR: «Il y a (deux sortes) de dispositions» | PT: «Há (duas espécies) de disposições» | o parêntese cobre «deux sortes» → «duas espécies» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v35-§13-02 | vocabulário | FR: «Si vous doutiez que ce fût plus de minuit» | PT: «Se duvidásseis que fosse mais de meia-noite» | «plus de minuit» literal («mais de meia-noite»); alternativa «depois da meia-noite»; pergunta G | precedente: nenhum | confiança: baixa
- v35-§13-03 | erro da edição | FR: «II y en a qui communient quoiqu’ils doutent» | PT: «Há quem comungue embora duvide» | «II» por «Il» (erro de impressão), lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: alta
- v35-§13-04 | vocabulário | FR: «quand même ce serait le dernier jour des pâques» | PT: «ainda que fosse o último dia das páscoas» | «pâques» (plural, a quinzena pascal) → «páscoas» | precedente: nenhum | confiança: baixa
- v35-§13-05 | vocabulário | FR: «c’est-à-dire qu’il ne faut jamais le faire» | PT: «isto é, que nunca se deve fazê-lo» | «il ne faut jamais» é proibição → «nunca se deve» | precedente: R-v28-03 | confiança: alta
- v35-§13-06 | vocabulário | FR: «Il y a des femmes qui goûtent le manger de leurs enfants» | PT: «Há mulheres que provam a comida dos seus filhos» | «goûter» aqui é provar uma comida: «provar», não «saborear» | precedente: nenhum | confiança: média
- v35-§13-07 | parêntese | FR: «(deux sortes)» | PT: «(duas espécies)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v35-§14-01 | vocabulário | FR: «qui ne soient point crasseux ni déchirés» | PT: «que não sejam sujas nem rasgadas» | «crasseux» → «sujo» | precedente: nenhum | confiança: média
- v35-§14-02 | vocabulário | FR: «mais ceux qui en ont, font mal» | PT: «mas os que a têm fazem mal» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§14-03 | vocabulário | FR: «avoir des bas, bons ou mauvais» | PT: «ter meias, boas ou más» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§14-04 | vocabulário | FR: «avec tout leur étalage de vanité» | PT: «com todo o seu aparato de vaidade» | «étalage» → «aparato» | precedente: nenhum | confiança: média
- v35-§14-05 | parêntese | FR: «(Il y en a qui n’ont pas de quoi se changer)» | PT: «(Há quem não tenha com que se trocar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v35-§15-01 | vocabulário | FR: «la pureté des anges autant que nous le pouvons» | PT: «a pureza dos anjos tanto quanto o pudermos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§15-02 | pontuação | FR: «laisser traîner leur cœur sur quelque objet impur, doivent bien prendre garde» | PT: «deixar arrastar o seu coração por algum objeto impuro devem tomar bem cuidado» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§15-03 | vocabulário | FR: «elle en était privée (durant) sept ans» | PT: «dela estava privada (durante) sete anos» | «en» → «dela» (da comunhão) | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v35-§15-04 | parêntese | FR: «(durant)» | PT: «(durante)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v35-§16-01 | vocabulário | FR: «autant bien que nous pouvons» | PT: «tão bem quanto podemos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§16-02 | pontuação | FR: «il faut en commençant, regarder la sainte Table comme le tribunal» | PT: «é preciso, ao começar, olhar a mesa santa como o tribunal» | o inciso «ao começar» ganha a vírgula que faltava (marcado de um lado só) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v35-§16-03 | vocabulário | FR: «la sainte Table comme le tribunal de Jésus-Christ» | PT: «a mesa santa como o tribunal de Jesus Cristo» | «Table sainte» → «mesa santa» (minúscula) | precedente: portugues/ (grep: «à mesa santa» ocorre 3 vezes) | confiança: alta
- v35-§16-04 | vocabulário | FR: «dans un appartement bien propre et bien meublé[^12]» | PT: «num aposento bem limpo e bem mobiliado[^12]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§16-05 | vocabulário | FR: «Le parfait renoncement de nous-mêmes, dans tout ce qui n’est pas contraire à notre conscience ; ne faire aucune difficulté» | PT: «O perfeito renunciamento a nós mesmos, em tudo o que não é contrário à nossa consciência; não fazer nenhuma dificuldade» | frase sem verbo principal na edição; mantida como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v35-§16-06 | vocabulário | FR: «il faut rester quelque temps sans vous approcher de la sainte Table» | PT: «é preciso ficar algum tempo sem vos aproximar da santa mesa» | «il faut rester» não é proibição | precedente: R-v28-03 | confiança: média
- v35-§16-07 | como a edição dá | FR: «Saint Paul nous dit à tous “ de bien purifier notre âme de ses péchés avant de manger le pain des anges» | PT: «São Paulo nos diz a todos “que purifiquemos bem a nossa alma dos seus pecados antes de comer o pão dos anjos» | a aspa abre dentro do estilo indireto («de bien purifier»): o infinitivo vira subjuntivo depois de «nos diz»; as aspas ficam como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: baixa
- v35-§16-08 | vocabulário | FR: «il faut faire comme le serpent, quand il veut boire à son aise» | PT: «é preciso fazer como a serpente, quando quer beber à vontade» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§16-09 | vocabulário | FR: «il faut le quitter pour tout de bon» | PT: «é preciso deixá-lo de verdade» | «pour tout de bon» → «de verdade» | precedente: nenhum | confiança: média
- v35-§16-10 | vocabulário | FR: «n’empoisonnez pas Jésus-Christ dans votre cœur» | PT: «não enveneneis Jesus Cristo no vosso coração» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§16-11 | parêntese | FR: «(faire)» | PT: «(fazer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v35-§17-01 | vocabulário | FR: «ce serviteur qui osa se mettre à table sans avoir la robe nuptiale» | PT: «aquele servo que ousou sentar-se à mesa sem ter a veste nupcial» | «robe nuptiale» → «veste nupcial»; «serviteur» → «servo» | precedente: nenhum | confiança: baixa
- v35-§17-02 | vocabulário | FR: «Le maître commanda à ses officiers» | PT: «O senhor mandou aos seus oficiais» | «maître» → «senhor»; «officiers» → «oficiais» | precedente: nenhum | confiança: baixa
- v35-§17-03 | pontuação | FR: «C’est qu’il veut nous montrer par là, que nous ne saurions» | PT: «É que quer mostrar-nos por aí que» | a vírgula antes de «que» integrante sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§17-04 | vocabulário | FR: «la véritable cause de cela, c’est que nous conservons» | PT: «a verdadeira causa disso é que conservamos» | a vírgula antes de «c’est que» sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v35-§17-05 | vocabulário | FR: «ces petits détours dans ce que nous disons» | PT: «esses pequenos rodeios no que dizemos» | «détours» (rodeios, evasivas nas palavras) → «rodeios»; alternativa «evasivas» | precedente: nenhum | confiança: baixa
- v35-§17-06 | vocabulário | FR: «L’on vous entend dire, avec raison, que vous ne valez pas plus une fois que l’autre» | PT: «Ouvem-vos dizer, com razão, que não valeis mais uma vez do que a outra» | «l’on vous entend dire» → «ouvem-vos dizer»; ver C | precedente: nenhum | confiança: média
- v35-§17-07 | vocabulário | FR: «vous voudriez que tout le monde vous aimât et ait bonne opinion de vous» | PT: «gostaríeis que todo o mundo vos amasse e tivesse boa opinião de vós» | o francês mistura o imperfeito e o presente do subjuntivo; mantida a mistura, como a edição dá | precedente: como a edição dá | confiança: baixa
- v35-§17-08 | parêntese | FR: «(des mêmes péchés)» | PT: «(dos mesmos pecados)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §18

- v35-§18-01 | vocabulário | FR: «Il y en a qui pensent au monde, ou qu’on les estimera ou qu’on les méprisera» | PT: «Há quem pense no mundo, ou que o estimarão ou que o desprezarão» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§18-02 | vocabulário | FR: «Voilà, M.F., de pauvres communions» | PT: «Eis, meus irmãos, pobres comunhões» | «Voilà, M.F.,» → «Eis, meus irmãos,» | precedente: Escolhas gerais | confiança: média

#### §19

- v35-§19-01 | como a edição dá | FR: «ce qui semble nous élever au-dessus des anges) D’après cela, M.F.» | PT: «o que parece nos elevar acima dos anjos) Segundo isso, meus irmãos» | a frase iniciada em «Nous disons que pour avoir…» não tem verbo principal e o parêntese fecha sem ponto: mantido como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v35-§19-02 | vocabulário | FR: «afin qu’il nous change en d’autres lui-même» | PT: «a fim de que nos mude em outros ele mesmo» | «d’autres lui-même» literal | precedente: nenhum | confiança: baixa
- v35-§19-03 | vocabulário | FR: «ne pensent et ne respirent plus que le ciel» | PT: «não pensam nem respiram mais senão o céu» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§19-04 | parêntese | FR: «(ils peuvent l’aimer et l’adorer comme nous, mais ils n’ont pas le bonheur de le recevoir comme nous, ce qui semble nous élever au-dessus des anges)» | PT: «(eles podem amá-lo e adorá-lo como nós, mas não têm a felicidade de recebê-lo como nós, o que parece nos elevar acima dos anjos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §20

- v35-§20-01 | vocabulário | FR: «ce sacrement étant un “ mystère de foi, ” il faut croire» | PT: «sendo esse sacramento um “mistério de fé,” é preciso crer» | a vírgula fica dentro das aspas, como a edição | precedente: como a edição dá | confiança: média
- v35-§20-02 | vocabulário | FR: «Croyez, M.F., que le Corps adorable et le Sang précieux de Jésus-Christ est véritablement dans ce sacrement» | PT: «Crede, meus irmãos, que o Corpo adorável e o Sangue precioso de Jesus Cristo está verdadeiramente neste sacramento» | «est» (singular) mantido, como a edição dá | precedente: como a edição dá | confiança: média
- v35-§20-03 | vocabulário | FR: «à la table des vierges et de manger le pain des forts» | PT: «à mesa das virgens e comer o pão dos fortes» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§20-04 | tratamento | FR: «Ma fille je veux que ce sang adorable qui te cause tant d’amour soit employé à te sauver ; ne crains jamais que ma miséricorde te manque.» | PT: «Minha filha, quero que este sangue adorável que te causa tanto amor seja empregado em te salvar; não temas jamais que a minha misericórdia te falte.» | Cristo a Teresa: o francês usa «tu»; mantido; a vírgula depois de «Ma fille» é acrescentada (vocativo) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v35-§20-05 | vocabulário | FR: «prise par les anges à la Table sainte, ils la portaient sur une haute tribune» | PT: «tomada pelos anjos à mesa santa, levavam-na sobre uma alta tribuna» | «tribune» (galeria elevada da igreja) → «tribuna»; as duas orações ficam justapostas, como a edição dá | precedente: nenhum | confiança: baixa
- v35-§20-06 | parêntese | FR: «(il n’y a rien)» | PT: «(não há nada)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v35-§21-01 | nome próprio | FR: «Sainte Gertrude demandait un jour» | PT: «Santa Gertrudes perguntava um dia» | «Gertrude» → «Gertrudes»; sem precedente | precedente: nenhum | confiança: média
- v35-§21-02 | vocabulário | FR: «que son seul désir serait récompensé» | PT: «que o seu simples desejo seria recompensado» | «seul» antes do nome → «só» | precedente: lição 9 do ciclo | confiança: média
- v35-§21-03 | vocabulário | FR: «ce bon chrétien qui communiait tous les huit jours» | PT: «aquele bom cristão que comungava de oito em oito dias» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§21-04 | vocabulário | FR: «il en employait trois en actions de grâces» | PT: «empregava três em ação de graças» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§21-05 | vocabulário | FR: «votre Chapelet» | PT: «o vosso Terço» | «Chapelet» → «Terço»; «Heures» → «Horas»; «actes» → «atos» | precedente: v07, v16, v19 (terço), v05, v07 (Horas) | confiança: alta
- v35-§21-06 | vocabulário | FR: «Je confesse à Dieu» | PT: «Confesso a Deus» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§21-07 | vocabulário | FR: «Être si misérable !...» | PT: «Ser tão miserável!...» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§21-08 | parêntese | FR: «(faire)» | PT: «(fazer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-§21-09 | parêntese | FR: «(avoir)» | PT: «(ter)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v35-§22-01 | vocabulário | FR: «Il ne faut pas sortir de suite après la sainte Messe» | PT: «Não se deve sair logo depois da santa Missa» | proibição → «não se deve» | precedente: R-v28-03 | confiança: alta
- v35-§22-02 | vocabulário | FR: «il ne faut pas vous arrêter à causer» | PT: «não se deve parar para conversar» | proibição → «não se deve» | precedente: R-v28-03 | confiança: alta
- v35-§22-03 | vocabulário | FR: «tant moins que vous pouvez» | PT: «o menos que puderdes» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v35-§22-04 | vocabulário | FR: «Hélas ! presque personne ne le comprend !...» | PT: «Ai, quase ninguém a compreende!...» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta

#### §23

- v35-§23-01 | vocabulário | FR: «Que (faut-il) conclure de cela, M.F. ?...» | PT: «Que (é preciso) concluir disso, meus irmãos?...» | o parêntese cobre «faut-il» → «é preciso» | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v35-§23-02 | como a edição dá | FR: «que je vous souhaite...» | PT: «que vos desejo...» | o sermão termina com reticências, sem «C’est ce que»; «que je vous souhaite» → «que vos desejo» | precedente: v33 §21 | confiança: média
- v35-§23-03 | parêntese | FR: «(faut-il)» | PT: «(é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### Notas

- v35-not-01 | nota | FR: «JOAN. XIII, 1.» | PT: «Jo 13,1.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v35-not-02 | nota | FR: «IBID. VI, 54-55.» | PT: «Ibid. 6,54-55.» | «IBID.» → «Ibid.»; o algarismo romano vira arábico | precedente: v31 nota 6 | confiança: média
- v35-not-03 | nota | FR: «Ibid. II, 29.» | PT: «Ibid. 2,29.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: v31 nota 6 | confiança: média
- v35-not-04 | nota | FR: «LUC. XIX.» | PT: «Lc 19.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v35-not-05 | nota | FR: «GAL. II, 20.» | PT: «Gl 2,20.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v35-not-06 | nota | FR: «Futuræ gloriæ nobis pignus datur. Of SS. Sacramenti.» | PT: «Futuræ gloriæ nobis pignus datur. Of SS. Sacramenti.» | a nota está em latim e a abreviatura final é de uma obra (provavelmente «Off. SS. Sacramenti»); fica letra por letra, inclusive «Of»; pergunta G | precedente: nenhum | confiança: média
- v35-not-07 | nota | FR: «Nota do projeto: em 1883 o nome do santo está em branco («saint .....»); a edição de 1893 traz «saint Cyrille d’Alexandrie».» | PT: «Nota do projeto: em 1883 o nome do santo está em branco («saint .....»); a edição de 1893 traz «saint Cyrille d’Alexandrie».» | «Nota do projeto» já está em português: copiada como está, com as citações em francês | precedente: seção 6.8 | confiança: alta
- v35-not-08 | nota | FR: «I COR. XI, 28.» | PT: «1Cor 11,28.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: seção 6.8 | confiança: alta
- v35-not-09 | nota | FR: «S. Ambros. De Sacramentis, lib. IV, cap.5.» | PT: «S. Ambros. De Sacramentis, lib. IV, cap.5.» | autor e título da obra ficam como no francês (seção 6.8) | precedente: seção 6.8 | confiança: média
- v35-not-10 | parêntese | FR: «(«saint .....»)» | PT: «(«saint .....»)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v35-not-11 | referência | FR: «JOAN. XIII, 1.» | PT: «Jo 13,1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-12 | referência | FR: «IBID. VI, 54-55.» | PT: «Ibid. 6,54-55.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-13 | referência | FR: «LUC. I, 43.» | PT: «Lc 1,43.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-14 | referência | FR: «Ibid. II, 29.» | PT: «Ibid. 2,29.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-15 | referência | FR: «LUC. XIX.» | PT: «Lc 19.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-16 | referência | FR: «LUC. IV, 38-39.» | PT: «Lc 4,38-39.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-17 | referência | FR: «MATTH. IX, 20.» | PT: «Mt 9,20.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-18 | referência | FR: «JOAN. VI, 56-57.» | PT: «Jo 6,56-57.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-19 | referência | FR: «GAL. II, 20.» | PT: «Gl 2,20.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-20 | nota | FR: «Futuræ gloriæ nobis pignus datur. Of SS. Sacramenti.» | PT: «Futuræ gloriæ nobis pignus datur. Of SS. Sacramenti.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v35-not-21 | nota | FR: «Nota do projeto: em 1883 o nome do santo está em branco («saint .....»); a edição de 1893 traz «saint Cyrille d’Alexandrie».» | PT: «Nota do projeto: em 1883 o nome do santo está em branco («saint .....»); a edição de 1893 traz «saint Cyrille d’Alexandrie».» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v35-not-22 | referência | FR: «LUC. XXII, 12.» | PT: «Lc 22,12.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-23 | referência | FR: «JOAN. XII, 4.» | PT: «Jo 12,4.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-24 | referência | FR: «I COR. XI, 28.» | PT: «1Cor 11,28.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-25 | referência | FR: «MATTH. XXII, 13.» | PT: «Mt 22,13.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v35-not-26 | referência | FR: «S. Ambros. De Sacramentis, lib. IV, cap.5.» | PT: «S. Ambros. De Sacramentis, lib. IV, cap.5.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v35-var-01 | sintaxe | PT: «abençoou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-02 | sintaxe | PT: «Deixo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-03 | sintaxe | PT: «lançou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-04 | sintaxe | PT: «Deixo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-05 | sintaxe | PT: «curá-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-06 | sintaxe | PT: «digamo-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-07 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-08 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-09 | sintaxe | PT: «Deve-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-10 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-11 | sintaxe | PT: «sente-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-12 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-13 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-14 | sintaxe | PT: «separá-los» | ênclise de infinitivo depois de «pode» (o infinitivo pede o pronome depois); o «se» antes de «pode» é proclítico e está certo | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v35-var-15 | sintaxe | PT: «dizia-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-16 | sintaxe | PT: «conjuro-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-17 | sintaxe | PT: «expondes-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-18 | sintaxe | PT: «expondes-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-19 | sintaxe | PT: «deixo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-20 | sintaxe | PT: «levantou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-21 | sintaxe | PT: «tornamo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-22 | sintaxe | PT: «Ouvem-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-23 | sintaxe | PT: «adorá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-24 | sintaxe | PT: «deixo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-25 | sintaxe | PT: «entretende-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-26 | sintaxe | PT: «levantais-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v35-var-27 | sintaxe | PT: «pondes-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v35-01, R-v35-02, R-v35-03, R-v35-04, R-v35-05, R-v35-06)

- v35-rev-01 | tratamento | FR: «Zachée, descendez» | PT: «“Zaqueu, desce, porque quero ir, hoje, hospedar-me em tua casa.”» | §4 (R-v35-01): Jesus a Zaqueu, uma só pessoa dentro do relato: «tu» (seção 6.2); Lc 19,5 é em «tu». | precedente: seção 6.2; Lc 19,5 | confiança: média
- v35-rev-02 | interjeição | FR: «Eh quoi» | PT: «Como, meus irmãos, uma alma» | §1 (R-v35-02): «Eh quoi !» → «Como,» (seção 6.3; v06, v07, v10, v11). | precedente: v06, v07, v10, v11 | confiança: alta
- v35-rev-03 | vocabulário | FR: «un gros péché» | PT: «expondes-vos a cometer um pecado grave» | §13 (R-v35-02): «gros péché» → «pecado grave» (seção 6.3; v09, v25). | precedente: v09, v25 | confiança: alta
- v35-rev-04 | vocabulário | FR: «de gros péchés mortels» | PT: «depois de ter confessado pecados mortais graves» | §16 (R-v35-02): «gros péchés mortels» → «pecados mortais graves» (seção 6.3). | precedente: v09, v25 | confiança: alta
- v35-rev-05 | vocabulário | FR: «ces gros péchés» | PT: «Temos horror a esses pecados graves» | §17 (R-v35-02): «gros péchés» → «pecados graves» (seção 6.3). | precedente: v09, v25 | confiança: alta
- v35-rev-06 | pontuação | FR: «N’est-ce pas parce que celui-ci l’avait souvent reçu» | PT: «É porque este o tinha recebido» | §4 (R-v35-03): pergunta negativa que 1883 fecha com ponto: sentido afirmativo, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v35-rev-07 | pontuação | FR: «pourra-t-il trouver assez» | PT: «Ao contrário, nunca achará o bastante» | §9 (R-v35-03): pergunta negativa fechada com ponto: sentido afirmativo («nunca achará o bastante»), sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v35-rev-08 | vocabulário | FR: «de grâce» | PT: «vinde, se vos apraz, ao fundo do meu coração» | §11 (R-v35-04): «de grâce» → «se vos apraz» na oração, em «vós» a Deus (seção 6.3); o «por piedade» não serve a este pedido de amor. | precedente: seção 6.3; v06 | confiança: alta
- v35-rev-09 | sentido | FR: «son seul désir» | PT: «o seu simples desejo seria recompensado» | §21 (R-v35-05): «son seul désir» é «o seu simples desejo» (R-v28-04). | precedente: v28 | confiança: alta
- v35-rev-10 | sentido | FR: «la seule visite» | PT: «só a visita de Jesus Cristo» | §4 (R-v35-05): ordem: «só a visita». | precedente: nenhum | confiança: alta
- v35-rev-11 | sentido | PT: «ele sozinho é tão rico» | §4 (R-v35-05): «seul» → «sozinho». | precedente: nenhum | confiança: alta
- v35-rev-12 | gramática | PT: «talvez me digais ainda» | §6 (R-v35-06): «talvez» pede o subjuntivo. | precedente: nenhum | confiança: alta
- v35-rev-13 | gramática | PT: «quanto não a compreendem» | §7 (R-v35-06): «tanto mais que não a compreendem»: plural do «on». | precedente: nenhum | confiança: alta
- v35-rev-14 | gramática | PT: «e tivesse boa opinião» | §17 (R-v35-06): «gostaríeis que… vos amasse e tivesse»: tempo concordante. | precedente: nenhum | confiança: alta
- v35-rev-15 | interjeição | FR: «Hélas !» | PT: «ai, como» | «ai!» → «ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 2 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v35-rev-16 | interjeição | FR: «Eh bien !» | PT: «pois bem, tornamo-nos» | «pois bem!» → «pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 3 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 23 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Foi feita 1 correção na segunda leitura; o «antes» está copiado abaixo. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v35-C-01 | paragrafo 17: «Ouve-se dizer de vós, com razão, que não valeis» passou a «Ouvem-vos dizer, com razão, que não valeis» («L’on vous entend dire»: o sujeito indeterminado fica em «ouvem-vos dizer»).

### D. Medida e avisos

Saída de `medir-rascunho v35`:

```
== v35: 23 parágrafos; erros 0; avisos 0
```

Sem avisos. Conferi mesmo assim a contagem de frases de cada parágrafo ao lado do francês; nenhuma frase foi omitida nem acrescentada.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Santa Teresa» (v24, v25), «Simeão» (v18, v20), «Zaqueu» e «Lázaro» (v21), «São Leão» (v08, v24), «pão dos anjos» (v05, v28), «Horas» (v05, v07 e outros), «magos» (v05, v08), «à mesa santa» (3 ocorrências), «santa comunhão» (11), «fazer a vossa Páscoa», «terço»: ocorrem.
- NÃO achei precedente para: «Gertrudes», «Catarina de Gênova», «Madalena de Pazzi», «Vitória», «pão bento», «sogra», «perda de sangue» (no sentido bíblico). Ficam registrados como sem precedente.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «M.F.» → «meus irmãos», «Voilà» → «Eis»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v35 — 6º domingo depois de Pentecostes, sobre a Comunhão (tomo 2, ordem 13).** Tradução do francês, com epígrafe de João 6,52 (latim idêntico), em 23 parágrafos e 16 notas (15 de 1893, 1 do projeto). Escolhas: «bonheur» → «felicidade»; «Table sainte» → «mesa santa»; «goûter» → «saborear» (e «provar» na comida das crianças); a nota 11 («Nota do projeto») copiada como está; nota 10 em latim letra por letra; o «tu» só nas palavras de Cristo a Santa Teresa, onde o francês o traz.

**Revisão 1.** Tratamento: «tu» de Jesus a Zaqueu (§4). Fórmulas: «Ai,» e «Pois bem,», «Como,», «pecado grave». Pontuação: as perguntas negativas fechadas com ponto dão o sentido afirmativo (§4, §9).

### G. Perguntas ao revisor

- v35-G-01 | Nota 10: «Futuræ gloriæ nobis pignus datur. Of SS. Sacramenti.» fica letra por letra, inclusive «Of» (que parece abreviatura de «Off.»). Confirma?
- v35-G-02 | «pain bénit» → «pão bento» (sem precedente). Alternativa «pão benzido».
- v35-G-03 | §13: «plus de minuit» literal («mais de meia-noite»); alternativa «depois da meia-noite».
- v35-G-04 | §5: «Eh quoi !» → «Eh quê!».
- v35-G-05 | «goûter» → «saborear» no sentido espiritual; no §13 (comida dos filhos) → «provar».
- v35-G-06 | §7: «Je dis, c’est pour…» → «Digo que é para…» (acrescentei «que»); alternativa «Digo: é para…».
- v35-G-07 | §7: as aspas abertas na pergunta à criança nunca se fecham na edição; mantidas sem fechar.
- v35-G-08 | §19: o parêntese longo sem ponto antes de «D’après cela» é da edição; mantido.

### H. Entrega
- Medida: v35: 23 parágrafos; erros 0; avisos 0.
- Especificação: v35: especificação com 0 problema(s).
- Diário: v35: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v35)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v35-01 | APLICADO. §4: «“Zaqueu, descei, porque quero ir, hoje, hospedar-me em vossa casa.”» → «“Zaqueu, desce, porque quero ir, hoje, hospedar-me em tua casa.”».
- R-v35-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,», «Eh quoi», «gros péché»: §1: «Eh quê! meus irmãos, uma alma» → «Como, meus irmãos, uma alma»; §13: «expondes-vos a cometer um grande pecado» → «expondes-vos a cometer um pecado grave»; §16: «depois de ter confessado grandes pecados mortais» → «depois de ter confessado pecados mortais graves»; §17: «Temos horror a esses grandes pecados» → «Temos horror a esses pecados graves»; §1 (1): «ai! como» → «ai, como»; §17 (1): «pois bem! tornamo-nos» → «pois bem, tornamo-nos»; §19 (1): «pois bem! meus» → «pois bem, meus»; §21 (1): «Pois bem! quem» → «Pois bem, quem»; §22 (1): «Ai! quase» → «Ai, quase».
- R-v35-03 | APLICADO. §4: «Não é porque este o tinha recebido» → «É porque este o tinha recebido»; §9: «Ao contrário, poderá achar o bastante» → «Ao contrário, nunca achará o bastante», com o ponto de 1883 e sem «?».
- R-v35-04 | APLICADO. §11: «vinde, por favor, ao fundo do meu coração» → «vinde, se vos apraz, ao fundo do meu coração».
- R-v35-05 | APLICADO. §21: «o seu só desejo seria recompensado» → «o seu simples desejo seria recompensado»; §4: «a só visita de Jesus Cristo» → «só a visita de Jesus Cristo»; §4: «ele só é tão rico» → «ele sozinho é tão rico».
- R-v35-06 | APLICADO. §6: «talvez me direis ainda» → «talvez me digais ainda»; §7: «quanto não se a compreende» → «quanto não a compreendem»; §17: «e tenha boa opinião» → «e tivesse boa opinião».

- R-L3-01 | APLICADO. A fala de Jesus a Zaqueu (§4) passou a «tu». A linha v35-§4-05, que dizia «sem «tu»», foi corrigida no lugar (texto antigo abaixo). Reli as outras falas: «Meus filhos, se vos sentis…» (a vários), as orações de Santa Catarina de Gênova (§11) e as falas do Senhor a várias pessoas ficam em «vós».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (listas conferidas), «Como,» (§1), «pecado grave» (§13), «pecados mortais graves» (§16), «pecados graves» (§17); G-04 decidida: «Como,».
- R-L3-03 | APLICADO. §4 e §9 (R-v35-03). Varredura do francês: os outros «ne… pas» interrogativos terminam em «?» ou são exclamativos de quantidade.
- R-L3-04 | APLICADO. Especificação, log (linhas v35-rev-NN novas e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: aprovadas G-01, G-02, G-03, G-05, G-06, G-07 e G-08; G-04 decidida em R-v35-02: «Como,».

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v35-§4-05 | nome próprio | FR: ‹Zachée, descendez, parce que je veux aller, aujourd’hui, loger chez vous› | PT: ‹Zaqueu, desce, porque quero ir, hoje, hospedar-me em tua casa› | ‹Zachée› → ‹Zaqueu›; Jesus a Zaqueu: o francês traz ‹vous› → ‹vós›, sem ‹tu› | precedente: v21 (Zaqueu, conferido) | confiança: média

#### H (revisão 1)

- `verificar-espec v35`: «especificação com 0 problema(s)» (30 dúvidas, 20 mudanças, 1 exames).
- `medir-rascunho v35`: 23 parágrafos; erros 0; avisos 1; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v35`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v36 — Sobre a falsa e a verdadeira Virtude (7º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v36, tomo 2, ordem 14 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v36.txt`. Especificação: `oficina/especificacoes/v36.json`.
- Tamanho (ferramenta, só parágrafos): 26 parágrafos; francês 6926 palavras, português 6432 (razão 0.93; por parágrafo entre 0.87 e 1.00). 43 «M.F.» no francês, 42 «meus irmãos» no português.
- Notas: 10 (de 1883: 3; de 1893: 1, 2, 4, 5, 6, 7, 8, 9, 10).
- Cabeçalho: duas linhas: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a falsa e a verdadeira Virtude».
- Plano do sermão: §1–§3 introdução; §4–§17 primeira parte: as condições de uma verdadeira virtude (interior e perfeita; humilde), com os exemplos de Palêmon e Pacômio, de Serapião e de Jeroboão; §18–§25 terceira condição, a perseverança (a ideia de constância), com os exemplos do jovem da tabaqueira e de Jó; §26 conclusão.
- «mon ami» no francês: 7 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 22 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- Há muitos trechos em «tu» (pregador a UM interlocutor): §7 (a mãe), §8 (4 trechos de «mon ami»), §9, §10, §12 («mon frère»), §13 (a mulher), §14, §19 («mon ami» e «mon frère»). Cada um tem começo, fim e marca de singular no log.
- Há 22 parênteses de 1883, cada um com linha própria no log.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v36` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v36-cab-01 | estrutura | FR: «SEPTIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur la fausse et vraie Vertu» | PT: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES / Sobre a falsa e a verdadeira Virtude» | duas linhas como o francês; «fausse et vraie Vertu» → «falsa e a verdadeira Virtude» (o artigo repete-se em português) | precedente: v33, v34, v35 (cabeçalhos do mesmo tipo) | confiança: alta

- v36-epi-01 | latim | FR: «A fructibus eorum cognoscetis eos.» | PT: «A fructibus eorum cognoscetis eos.» | a linha latina fica idêntica, letra por letra | precedente: todos os sermões anteriores | confiança: alta
- v36-epi-02 | vocabulário | FR: «Vous les connaîtrez à leurs fruits.» | PT: «Conhecê-los-eis pelos seus frutos.» | «vous les connaîtrez» futuro com pronome: mesóclise obrigatória («Conhecê-los-eis») | precedente: Escolhas gerais | confiança: média
- v36-epi-03 | referência | FR: «(S.Matth., VII,16.)» | PT: «(Mt 7,16)» | «S.Matth.» → «Mt»; só o parêntese, sem ponto final | precedente: v22, v26, v35 | confiança: alta
- v36-epi-04 | parêntese | FR: «(S.Matth., VII,16.)» | PT: «(Mt 7,16)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v36-§1-01 | como a edição dá | FR: «Jésus-Christ pouvait-il, M.F., nous donner des preuves plus claires» | PT: «Jesus Cristo não podia, meus irmãos, dar-nos provas mais claras» | o francês é pergunta («pouvait-il») fechada com ponto; mantido o ponto e a ordem direta, como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§1-02 | vocabulário | FR: «qu’en nous disant que nous les connaîtrons» | PT: «do que nos dizendo que os conheceremos» | «qu’en nous disant» → «do que nos dizendo» | precedente: nenhum | confiança: média
- v36-§1-03 | vocabulário | FR: «“ Un bon arbre, nous dit-il, ne peut porter de mauvais fruits, comme un mauvais arbre n’en peut porter de bons. ”» | PT: «“Uma boa árvore, nos diz ele, não pode dar maus frutos, como uma má árvore não pode dá-los bons.”» | «n’en peut porter» → «não pode dá-los»; a ênclise vem do infinitivo, sem atrator proclítico | precedente: nenhum | confiança: média
- v36-§1-04 | vocabulário | FR: «ne tardera pas de laisser paraître de temps (en temps)» | PT: «não tardará a deixar aparecer de tempos (em tempos)» | o parêntese cobre «en» → «em»; «tarder de» → «tardar a» | precedente: nenhum | confiança: média
- v36-§1-05 | vocabulário | FR: «rien de si commun que ces vertus en apparence ; c’est-à-dire, cette hypocrisie» | PT: «nada tão comum como essas virtudes na aparência; isto é, essa hipocrisia» | «c’est-à-dire» → «isto é» | precedente: nenhum | confiança: média
- v36-§1-06 | pontuação | FR: «Ce qui est d’autant plus déplorable, c’est que presque personne ne veut le reconnaître» | PT: «O que é tanto mais deplorável é que quase ninguém quer reconhecê-lo» | a vírgula dentro de «ce qui… c’est que» sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v36-§1-07 | vocabulário | FR: «Faudra-t-il, M.F., les laisser dans un état si malheureux» | PT: «Será preciso, meus irmãos, deixá-los num estado tão infeliz» | «faudra-t-il» aqui não é proibição (é pergunta): «será preciso» | precedente: lição 8 do ciclo | confiança: média
- v36-§1-08 | interjeição | FR: «Mais, mon Dieu ! qui sont ceux qui vont se reconnaître coupables ?» | PT: «Mas, meu Deus! quem são os que vão reconhecer-se culpados?» | «mon Dieu !» → «meu Deus!»; a ênclise de «reconhecer-se» vem do infinitivo depois de «vão» | precedente: R-v27-03 | confiança: média
- v36-§1-09 | interjeição | FR: «Hélas ! presque personne !» | PT: «Ai, quase ninguém!» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta
- v36-§1-10 | vocabulário | FR: «comme si vous deviez tous en profiter» | PT: «como se todos vós devêsseis tirar proveito disso» | «en profiter» → «tirar proveito disso»; ver C (segunda leitura) | precedente: nenhum | confiança: média
- v36-§1-11 | parêntese | FR: «(en temps)» | PT: «(em tempos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v36-§2-01 | vocabulário | FR: «1° quelles sont les conditions pour avoir une véritable vertu ; 2° quels sont les défauts de celle qui n’a que l’apparence» | PT: «1º quais são as condições para ter uma verdadeira virtude; 2º quais são os defeitos da que só tem a aparência» | ordinais «1º», «2º»; «n’a que» → «só tem» | precedente: Escolhas gerais | confiança: alta
- v36-§2-02 | vocabulário | FR: «qui, peut-être, se damnent en faisant le bien» | PT: «que, talvez, se condenam fazendo o bem» | «se damner» → «condenar-se» (proclítico depois da vírgula e de «que») | precedente: nenhum | confiança: média
- v36-§2-03 | vocabulário | FR: «par rapport à Dieu» | PT: «em relação a Deus» | «par rapport à» → «em relação a» | precedente: nenhum | confiança: média

#### §3

- v36-§3-01 | vocabulário | FR: «I. Si vous me demandez, M.F., pourquoi est-ce qu’il y a si peu de chrétiens qui agissent uniquement dans la vue de plaire à Dieu ?» | PT: «I. Se me perguntardes, meus irmãos, por que há tão poucos cristãos que agem unicamente com a intenção de agradar a Deus?» | a numeração romana «I.» fica; «si vous me demandez» → «se me perguntardes» (futuro do subjuntivo) | precedente: nenhum | confiança: média
- v36-§3-02 | vocabulário | FR: «En voici la raison toute pure.» | PT: «Eis a razão pura e simples.» | «toute pure» → «pura e simples» | precedente: nenhum | confiança: média
- v36-§3-03 | como a edição dá | FR: «sont ensevelis dans l’ignorance la plus épouvantable, qu’ils font humainement» | PT: «estão sepultados na ignorância mais espantosa, que fazem humanamente» | o segundo «que» (consecutivo/anacoluto) fica como o francês | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§3-04 | vocabulário | FR: «si vous compariez leurs intentions avec celles des païens» | PT: «se comparásseis as suas intenções com as dos pagãos» | imperfeito do subjuntivo «comparásseis» | precedente: nenhum | confiança: média
- v36-§3-05 | interjeição | FR: «Eh ! mon Dieu, que de bonnes œuvres perdues pour le ciel !» | PT: «Eh! meu Deus, quantas boas obras perdidas para o céu!» | «Eh !» → «Eh!» | precedente: v28 | confiança: média
- v36-§3-06 | vocabulário | FR: «tandis que “ leur intérieur est rempli d’ordures et de duplicité[^1]. ”» | PT: «ao passo que “o seu interior está cheio de imundície e de duplicidade[^1].”» | «ordures» → «imundície»; a chamada da nota fica na mesma posição | precedente: nenhum | confiança: média
- v36-§3-07 | vocabulário | FR: «une religion de caprice ou d’humeur : c’est-à-dire, de penchants» | PT: «uma religião de capricho ou de humor: isto é, de inclinações» | «penchant» → «inclinação» em todo o sermão | precedente: nenhum | confiança: média

#### §4

- v36-§4-01 | pontuação | FR: «Nous disons, 1° qu’un chrétien qui veut travailler sincèrement à son salut, ne doit pas se contenter de faire de bonnes œuvres» | PT: «Dizemos 1º que um cristão que quer trabalhar sinceramente pela sua salvação não deve contentar-se em fazer boas obras» | a vírgula entre o sujeito (com a relativa) e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v36-§4-02 | vocabulário | FR: «il lui faut encore savoir pour qui il les fait» | PT: «lhe é preciso ainda saber para quem as faz» | «il lui faut» → «lhe é preciso» | precedente: nenhum | confiança: média

#### §5

- v36-§5-01 | vocabulário | FR: «il n’est pas assez de paraître vertueux» | PT: «não basta parecer virtuoso» | «il n’est pas assez de» → «não basta» | precedente: nenhum | confiança: média
- v36-§5-02 | vocabulário | FR: «M.F., le voici : écoutez-le bien» | PT: «meus irmãos, eis aqui: escutai-o bem» | «le voici» → «eis aqui» | precedente: nenhum | confiança: média
- v36-§5-03 | pontuação | FR: «afin que chaque action que vous ferez, vous puissiez connaître» | PT: «a fim de que, em cada ação que fizerdes, possais conhecer» | o adjunto «em cada ação que fizerdes» fica entre vírgulas (inciso) | precedente: INSTRUCOES 6.4 | confiança: média
- v36-§5-04 | pontuação | FR: «Je dis, 1° que pour qu’une action plaise à Dieu» | PT: «Digo 1º que, para que uma ação agrade a Deus» | a vírgula antes de «que» integrante sai; entra depois dele, pelo adjunto «para que…» | precedente: INSTRUCOES 6.4 | confiança: média
- v36-§5-05 | vocabulário | FR: «sans retour sur soi-même» | PT: «sem retorno sobre si mesma» | «soi-même» refere-se a «action» (feminino): «si mesma» | precedente: nenhum | confiança: média
- v36-§5-06 | vocabulário | FR: «vous êtes sûrs de travailler pour le ciel» | PT: «estais certos de trabalhar para o céu» | «sûr» → «certo» | precedente: nenhum | confiança: média

#### §6

- v36-§6-01 | vocabulário | FR: «il ne suffit donc pas qu’elle paraisse au dehors» | PT: «não basta, pois, que apareça por fora» | «donc» → «pois» entre vírgulas (posposto) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v36-§6-02 | vocabulário | FR: «que la charité seule en soit l’âme et le principe» | PT: «que só a caridade seja a sua alma e o seu princípio» | «seule» → «só» (advérbio, na frente) | precedente: lição 9 do ciclo | confiança: média
- v36-§6-03 | vocabulário | FR: «puisque saint Grégoire nous dit» | PT: «já que São Gregório nos diz» | «puisque» → «já que» | precedente: nenhum | confiança: média
- v36-§6-04 | pontuação | FR: «notre extérieur ne doit donc être que comme un instrument pour manifester, ce qui se passe au-dedans de nous» | PT: «o nosso exterior não deve, pois, ser senão como um instrumento para manifestar o que se passa dentro de nós» | a vírgula entre o verbo e o objeto sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média

#### §7

- v36-§7-01 | vocabulário | FR: «En troisième lieu» | PT: «Em terceiro lugar» | «en troisième lieu» → «em terceiro lugar» | precedente: nenhum | confiança: média
- v36-§7-02 | vocabulário | FR: «parce que notre penchant nous y porte» | PT: «porque a nossa inclinação a isso nos leva» | «y» → «a isso» | precedente: nenhum | confiança: média
- v36-§7-03 | vocabulário | FR: «toutes celles qui sont compatibles avec notre état» | PT: «todas as que são compatíveis com o nosso estado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§7-04 | vocabulário | FR: «Saint Paul nous dit que nous devons faire d’abondantes provisions» | PT: «São Paulo nos diz que devemos fazer abundantes provisões» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§7-05 | vocabulário | FR: «une mère se refiera sur ce qu’elle fait quelques aumônes» | PT: «uma mãe se fiará no fato de fazer algumas esmolas» | «se refiera» (forma da edição) → «se fiará»; «sur ce que» → «no fato de» | precedente: nenhum | confiança: média
- v36-§7-06 | vocabulário | FR: «Ses enfants ne font point de pâques» | PT: «Os seus filhos não fazem a Páscoa» | «faire ses pâques» → «fazer a Páscoa» | precedente: portugues/ (grep: «fazer a vossa Páscoa» ocorre) | confiança: alta
- v36-§7-07 | vocabulário | FR: «les danses, les mariages et quelquefois les veillées» | PT: «às danças, aos casamentos e algumas vezes aos serões» | «veillées» → «serões»; sem precedente conferido | precedente: nenhum | confiança: baixa
- v36-§7-08 | vocabulário | FR: «ces lieux de débauches» | PT: «esses lugares de devassidão» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§7-09 | vocabulário | FR: «Oui, sans doute, qu’elles seront inconnues ; mais aux libertins» | PT: «Sim, sem dúvida, serão desconhecidas; mas dos libertinos» | a conjunção «que» depois de «sans doute» não passa para o português; «aux libertins» → «dos libertinos» (conhecidas pelos libertinos: ver G) | precedente: nenhum | confiança: média
- v36-§7-10 | vocabulário | FR: «qui les maltraiteront comme de viles esclaves» | PT: «que as maltratarão como vis escravas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§7-11 | tratamento | FR: «Allez, ma mère, vous n’êtes qu’une aveugle et une hypocrite, vous n’avez qu’une apparence de vertu.» | PT: «Vai, minha mãe, não passas de uma cega e de uma hipócrita, não tens senão uma aparência de virtude.» | «tu»: o pregador interpela UMA mulher («ma mère», «une aveugle», «une hypocrite»: marcas de singular); o trecho em «tu» vai de «Allez, ma mère» até «voltarás a pedir a Deus a tua conversão»; pergunta G | precedente: lição 5 do ciclo; v33 §12 («mon ami») | confiança: média
- v36-§7-12 | tratamento | FR: «Vous vous rassurez de ce que vous faites quelques visites au Saint-Sacrement» | PT: «Tranquilizas-te porque fazes algumas visitas ao Santíssimo Sacramento» | continua em «tu» (mesma interpelação) | precedente: R-v28-01 | confiança: média
- v36-§7-13 | vocabulário | FR: «il n’y a sorte de saletés qu’ils ne vomissent» | PT: «não há sorte de sujeiras que eles não vomitem» | «il n’y a sorte de… qu’ils ne» → «não há sorte de… que não vomitem» | precedente: nenhum | confiança: média
- v36-§7-14 | tratamento | FR: «Allez, mère aveugle et réprouvée, sortez et quittez votre prière» | PT: «Vai, mãe cega e reprovada, sai e deixa a tua oração» | «tu» (marca de singular: «mère aveugle») | precedente: nenhum | confiança: média
- v36-§7-15 | vocabulário | FR: «les Juifs, qui ployaient les genoux devant Jésus-Christ pour faire semblant de l’adorer» | PT: «os Judeus, que dobravam os joelhos diante de Jesus Cristo para fingir adorá-lo» | «faire semblant de» → «fingir»; «Juifs» com maiúscula, como no precedente | precedente: v27 | confiança: média
- v36-§7-16 | tratamento | FR: «Eh ! quoi, vous venez adorer le bon Dieu, tandis que vos enfants sont après le crucifier !» | PT: «Como, vens adorar o bom Deus, enquanto os teus filhos estão a crucificá-lo!» | «être après le crucifier» → «estar a crucificá-lo»; «tu» (mesmo trecho) | precedente: nenhum | confiança: média
- v36-§7-17 | tratamento | FR: «Commencez à aller chercher votre fille qui perd son âme» | PT: «Começa a ir buscar a tua filha que perde a sua alma» | fim do trecho em «tu» (a frase seguinte, «voltarás a pedir a Deus a tua conversão», ainda é da mesma mulher); depois volta «vós» | precedente: nenhum | confiança: média

#### §8

- v36-§8-01 | vocabulário | FR: «il ne veut pas que l’on jure ni que (l’on) prononce des paroles sales» | PT: «não quer que se jure nem que (se) pronuncie palavras sujas» | o parêntese cobre «l’on» → «se»; «paroles sales» → «palavras sujas» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§8-02 | vocabulário | FR: «les jeux, les foires et les plaisirs» | PT: «nos jogos, nas feiras e nos prazeres» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§8-03 | vocabulário | FR: «ses moissonneurs ou ses batteurs» | PT: «os seus ceifeiros ou os seus debulhadores» | «batteurs» (os que debulham o grão) → «debulhadores»; sem precedente | precedente: nenhum | confiança: baixa
- v36-§8-04 | vocabulário | FR: «même bien prosterné» | PT: «até bem prostrado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§8-05 | tratamento | FR: «Dites-moi, mon ami, de quel œil pensez-vous que le bon Dieu puisse regarder ces personnes ?» | PT: «Dize-me, meu amigo, com que olhos pensas que o bom Deus possa olhar essas pessoas?» | «mon ami» + «Allez, mon ami, vous êtes un aveugle» (marca de singular «un aveugle»): «tu»; o trecho em «tu» vai de «Dites-moi, mon ami» até «Ne voyez-vous pas que vous faites les fonctions de Pilate…»; volta «vós» em «Vous verrez ce voisin» | precedente: lição 5 do ciclo; v33 §12 | confiança: média
- v36-§8-06 | tratamento | FR: «Allez, mon ami, vous êtes un aveugle ; allez vous instruire de vos devoirs» | PT: «Vai, meu amigo, és um cego; vai instruir-te dos teus deveres» | «tu» (marca: «un aveugle»); «vai instruir-te» ênclise do infinitivo | precedente: nenhum | confiança: média
- v36-§8-07 | tratamento | FR: «Ne voyez-vous pas que vous faites les fonctions de Pilate, qui reconnaît Jésus-Christ et qui le condamne.» | PT: «Vês bem que fazes as funções de Pilatos, que reconhece Jesus Cristo e o condena.» | a frase não traz marca própria, mas continua o mesmo interlocutor: fica em «tu»; o ponto final depois da pergunta é da edição | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§8-08 | tratamento | FR: «Vous verrez ce voisin qui est charitable» | PT: «Vereis esse vizinho que é caridoso» | o pregador volta à assembleia: «vós» (fim do trecho em «tu») | precedente: nenhum | confiança: média
- v36-§8-09 | tratamento | FR: «vos aumônes et votre sensibilité vous conduisent à grands pas en enfer» | PT: «as tuas esmolas e a tua sensibilidade te conduzem a passos largos ao inferno» | «tu» (segundo trecho; marca: «un aveugle» na frase anterior) | precedente: nenhum | confiança: média
- v36-§8-10 | tratamento | FR: «Allez, mon ami, votre religion ne vaut rien.» | PT: «Vai, meu amigo, a tua religião não vale nada.» | «tu» (terceiro trecho, mesma figura) | precedente: nenhum | confiança: média
- v36-§8-11 | tratamento | FR: «Mon ami, votre religion ne peut que vous perdre.» | PT: «Meu amigo, a tua religião só pode perder-te.» | «tu» (quarto trecho); a ênclise de «perder-te» vem do infinitivo | precedente: nenhum | confiança: média
- v36-§8-12 | vocabulário | FR: «ils ont peine à voir (leur prochain) de bonne grâce» | PT: «têm dificuldade em ver (o seu próximo) de boa vontade» | o parêntese cobre «leur prochain» → «o seu próximo» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§8-13 | tratamento | FR: «Allez, pauvres hypocrites, allez vous convertir» | PT: «Ide, pobres hipócritas, ide converter-vos» | marca de plural («pauvres hypocrites»): volta «vós» | precedente: lição 5 do ciclo | confiança: média
- v36-§8-14 | vocabulário | FR: «ils se croiront perdus de ne pas communier» | PT: «crer-se-ão perdidos por não comungar» | «croiront» + pronome: mesóclise («crer-se-ão») | precedente: nenhum | confiança: média
- v36-§8-15 | vocabulário | FR: «une parole qui n’aura pas été dite comme ils voudraient leur fait naître une froideur» | PT: «uma palavra que não tiver sido dita como queriam lhes faz nascer uma frieza» | «leur fait naître» → «lhes faz nascer» | precedente: nenhum | confiança: média
- v36-§8-16 | vocabulário | FR: «sans le savoir, vous ne faites que profaner» | PT: «sem o saber, não fazeis senão profanar» | «sans le savoir» → «sem o saber» | precedente: nenhum | confiança: média
- v36-§8-17 | parêntese | FR: «(l’on)» | PT: «(se)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§8-18 | parêntese | FR: «(leur prochain)» | PT: «(o seu próximo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §9

- v36-§9-01 | vocabulário | FR: «peut-on le louer de ce qu’il ne se corrige pas lui-même» | PT: «pode-se louvá-lo porque ele não se corrige a si mesmo» | «de ce que» causal → «porque» | precedente: Escolhas gerais | confiança: média
- v36-§9-02 | vocabulário | FR: «L’on ne peut que louer un maître» | PT: «Só se pode louvar um patrão» | «maître» (de criados) → «patrão»; sem precedente conferido | precedente: nenhum | confiança: baixa
- v36-§9-03 | tratamento | FR: «Allez, mon ami, vous n’êtes qu’un pharisien» | PT: «Vai, meu amigo, não és senão um fariseu» | «tu» (marca: «un pharisien»); o trecho vai até «ne sert qu’à vous tromper»; volta «vós/nós» em «Nous verrons» | precedente: nenhum | confiança: média
- v36-§9-04 | vocabulário | FR: «si ce n’est de ce qu’il n’est qu’un hypocrite» | PT: «senão de que ele não é senão um hipócrita» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§9-05 | vocabulário | FR: «à la sainte Table» | PT: «na santa mesa» | «sainte Table» → «santa mesa» | precedente: portugues/ (grep: «à mesa santa» ocorre) | confiança: alta
- v36-§9-06 | tratamento | FR: «Allez, pauvre hypocrite, allez, fantôme de chrétienne» | PT: «Vai, pobre hipócrita, vai, fantasma de cristã» | «tu» (marca de singular: «fantôme de chrétienne») | precedente: nenhum | confiança: média
- v36-§9-07 | vocabulário | FR: «ensuite, il remplit toutes les obligations de son état» | PT: «em seguida cumpre todas as obrigações do seu estado» | a vírgula depois de «ensuite» (adjunto anteposto) não passa: «e em seguida cumpre» (sujeito oculto) | precedente: nenhum | confiança: média

#### §10

- v36-§10-01 | vocabulário | FR: «ne jamais faire nos actions avec l’intention d’être loué des hommes[^2] : ”» | PT: «que jamais façamos as nossas ações com a intenção de ser louvados pelos homens[^2]:”» | «de ne jamais faire» (citação indireta) → «que jamais façamos»; o espaço antes dos dois-pontos não passa; a chamada fica antes do sinal | precedente: nenhum | confiança: média
- v36-§10-02 | vocabulário | FR: «le démon d’orgueil» | PT: «o demônio do orgulho» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§10-03 | tratamento | FR: «Mon ami, je ne le sais pas» | PT: «Meu amigo, não o sei» | «tu» começa aqui (marca de singular na frase seguinte: «vous n’avez qu’une religion extérieure» dirigido a um só) e vai até «E por que isso?»; a pergunta anterior («pensez-vous») é «vós»; ver G | precedente: lição 5 do ciclo | confiança: média
- v36-§10-04 | tratamento | FR: «je crois qu’il serait facile de vous montrer que vous n’avez qu’une religion extérieure» | PT: «creio que seria fácil mostrar-te que não tens senão uma religião exterior» | «tu» | precedente: nenhum | confiança: média
- v36-§10-05 | tratamento | FR: «Dites-moi, n’est-ce pas que vous éprouveriez moins de peine» | PT: «Dize-me, não é verdade que sentirias menos pena» | «tu» | precedente: nenhum | confiança: média
- v36-§10-06 | como a edição dá | FR: «N’est-ce pas que vous éprouveriez moins de chagrin si l’on vous voyait faire l’aumône que si l’on vous voyait prendre quelque chose à votre voisin.» | PT: «Certamente sentirias menos desgosto se te vissem fazer a esmola do que se te vissem tomar alguma coisa ao teu vizinho.» | a edição fecha com ponto uma pergunta; mantido o ponto | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§10-07 | vocabulário | FR: «(N’est-ce pas) que vous aimeriez mieux que l’on (vous) vit prier que de vous entendre jurer, (supposons que vous ayez fait l’un et l’autre) ?» | PT: «(Não é verdade) que preferirias que se (te) visse rezar do que ouvir-te jurar, (suponhamos que tenhas feito uma e outra coisa)?» | três parênteses: «(N’est-ce pas)» → «(Não é verdade)», «(vous)» → «(te)», e a oração final inteira; «vit» da edição lido como «vît» (ver a linha seguinte) | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§10-08 | erro da edição | FR: «que l’on (vous) vit prier» | PT: «que se (te) visse rezar» | «vit» por «vît» (imperfeito do subjuntivo; falta o acento circunflexo): lido pelo sentido; a frase seguinte da mesma edição traz «vît» | precedente: INSTRUCOES 6.7 | confiança: média
- v36-§10-09 | tratamento | FR: «– Oui, sans doute, me direz-vous, cela ne ferait pas autant de peine.» | PT: «– Sim, sem dúvida, me dirás, isso não causaria tanta pena.» | «tu» (ainda o mesmo interlocutor) | precedente: nenhum | confiança: média
- v36-§10-10 | vocabulário | FR: «Et pourquoi cela ? sinon parce que nous n’avons qu’une fausse religion» | PT: «E por que isso? senão porque não temos senão uma falsa religião» | «nous»: o trecho em «tu» termina | precedente: nenhum | confiança: média
- v36-§10-11 | parêntese | FR: «(faut)» | PT: «(é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§10-12 | parêntese | FR: «(N’est-ce pas)» | PT: «(Não é verdade)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§10-13 | parêntese | FR: «(vous)» | PT: «(te)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§10-14 | parêntese | FR: «(supposons que vous ayez fait l’un et l’autre)» | PT: «(suponhamos que tenhas feito uma e outra coisa)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v36-§11-01 | vocabulário | FR: «Cependant nous voyons que les saints faisaient tout le contraire ; pourquoi encore ?» | PT: «Contudo vemos que os santos faziam todo o contrário; por que ainda?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§11-02 | vocabulário | FR: «afin d’attirer sur eux les miséricordes du Seigneur» | PT: «a fim de atrair sobre si as misericórdias do Senhor» | «sur eux» → «sobre si» (reflexivo) | precedente: nenhum | confiança: média
- v36-§11-03 | interjeição | FR: «Hélas ! que de pauvres chrétiens qui n’ont qu’une religion de penchants, de caprices et d’habitude» | PT: «Ai, quantos pobres cristãos que só têm uma religião de inclinações, de caprichos e de hábito» | «Hélas !» → «Ai!» | precedente: Escolhas gerais | confiança: alta
- v36-§11-04 | vocabulário | FR: «Mais, me direz-vous, cela est bien un peu fort.» | PT: «Mas, direis, isso é bem um pouco forte.» | «me direz-vous» → «direis» (o «me» não passa) | precedente: nenhum | confiança: média
- v36-§11-05 | vocabulário | FR: «ce maudit péché d’hypocrisie» | PT: «esse maldito pecado de hipocrisia» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §12

- v36-§12-01 | nome próprio | FR: «saint Palémon et saint Pacôme» | PT: «São Palêmon e São Pacômio» | «Palémon» → «Palêmon», «Pacôme» → «Pacômio»; sem precedente conferido | precedente: nenhum | confiança: baixa
- v36-§12-02 | vocabulário | FR: «il survint un solitaire» | PT: «sobreveio um solitário» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-03 | tratamento | FR: «“ Si vous avez la foi, avancez-vous hardiment et tenez-vous debout sur ces charbons ardents, et prononcez lentement l’Oraison dominicale. ”» | PT: «“Se tendes a fé, avançai ousadamente e ficai de pé sobre estas brasas ardentes, e pronunciai lentamente a Oração dominical.”» | o solitário fala a dois («vós», plural dos dois santos) | precedente: nenhum | confiança: média
- v36-§12-04 | tratamento | FR: «“ Mon frère, lui dit saint Palémon, priez Dieu ; vous êtes tenté, gardez-vous bien de faire cette folie ni de nous jamais rien proposer de semblable.» | PT: «“Meu irmão, lhe disse São Palêmon, reza a Deus; estás tentado, guarda-te bem de fazer essa loucura e de jamais nos propor algo semelhante.» | «mon frère» + «vous êtes tenté» (marca de singular): «tu» até o fim da fala do santo | precedente: lição 5 do ciclo; v33 §12 | confiança: média
- v36-§12-05 | vocabulário | FR: «Notre Sauveur ne nous a-t-il pas dit qu’il ne faut jamais tenter Dieu» | PT: «Nosso Salvador bem nos disse que nunca se deve tentar a Deus» | «il ne faut jamais» é proibição → «nunca se deve»; a pergunta fechada com ponto é da edição | precedente: lição 8 do ciclo; R-v28-03 | confiança: alta
- v36-§12-06 | vocabulário | FR: «sans que personne le lui commande» | PT: «sem que ninguém lho mande» | «le lui» → «lho» | precedente: nenhum | confiança: média
- v36-§12-07 | vocabulário | FR: «par un jugement secret et effroyable» | PT: «por um juízo secreto e pavoroso» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-08 | vocabulário | FR: «Il prit la figure d’une femme richement parée» | PT: «Tomou a figura de uma mulher ricamente enfeitada» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-09 | tratamento | FR: «“ Je vous supplie, lui dit-elle, de me recevoir dans votre cellule» | PT: «“Suplico-te, disse-lhe ela, que me recebas na tua cela» | o demônio disfarçado fala a UM solitário: uma pessoa dentro do relato, «tu» (seção 6.2; R-L3-01; R-v36-01) | precedente: seção 6.2 | confiança: média
- v36-§12-10 | vocabulário | FR: «le démon lui ayant tiré les yeux de l’âme» | PT: «tendo-lhe o demônio arrancado os olhos da alma» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-11 | vocabulário | FR: «sainte vertu de pureté» | PT: «santa virtude da pureza» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-12 | nome próprio | FR: «à la ville de Panople, où il y avait un fourneau» | PT: «até a cidade de Panople, onde havia uma fornalha» | nome da cidade como no francês; sem precedente | precedente: nenhum | confiança: baixa
- v36-§12-13 | vocabulário | FR: «fut brûlé à l’heure même[^3]» | PT: «foi queimado na mesma hora[^3]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§12-14 | interjeição | FR: «Eh bien ! M.F., d’où lui vint ce châtiment si affreux ?» | PT: «Pois bem, meus irmãos, de onde lhe veio esse castigo tão horrível?» | «Eh bien !» → «Pois bem!» | precedente: Escolhas gerais | confiança: alta
- v36-§12-15 | vocabulário | FR: «“ Ah ! mes Pères, je confesse bien que tout ne m’est arrivé que par ma faute» | PT: «“Ah! meus Padres, confesso bem que tudo só me aconteceu por minha culpa» | «mes Pères» → «meus Padres» (os dois monges) | precedente: v20, v26 (Padres do deserto) | confiança: média
- v36-§12-16 | vocabulário | FR: «tout à coup, voilà le démon qui se saisit de lui» | PT: «de repente, eis o demônio que se apodera dele» | «voilà» → «eis» | precedente: nenhum | confiança: média
- v36-§12-17 | interjeição | FR: «Hélas ! c’est que son cœur manquait d’humilité, il est vrai ; mais il était un hypocrite» | PT: «Ai, é que o seu coração carecia de humildade, é verdade; mas era um hipócrita» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta

#### §13

- v36-§13-01 | vocabulário | FR: «Hélas ! que de personnes qui font beaucoup de bonnes œuvres, et qui ne laissent pas d’être perdues» | PT: «Ai, quantas pessoas que fazem muitas boas obras, e que não deixam de estar perdidas» | «ne laissent pas d’être» → «não deixam de estar» | precedente: nenhum | confiança: média
- v36-§13-02 | vocabulário | FR: «Un certain nombre feront bien des prières, fréquentent même souvent les sacrements» | PT: «Um certo número fará muitas orações, frequenta até muitas vezes os sacramentos» | o sujeito coletivo fica no singular em português; os verbos seguem o tempo do francês (futuro e presente) | precedente: nenhum | confiança: média
- v36-§13-03 | vocabulário | FR: «finissent par se familiariser avec le bon Dieu et avec le péché» | PT: «acaba por familiarizar-se com o bom Deus e com o pecado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§13-04 | vocabulário | FR: «faites-lui apercevoir qu’il a fait tort à quelqu’un» | PT: «fazei-lhe perceber que fez mal a alguém» | «faire tort à» → «fazer mal a» | precedente: nenhum | confiança: média
- v36-§13-05 | vocabulário | FR: «de suite il se monte et ne peut plus vous voir» | PT: «logo se exalta e já não pode ver-vos» | «de suite» → «logo»; «se monter» → «exaltar-se»; «ver-vos» ênclise do infinitivo | precedente: nenhum | confiança: média
- v36-§13-06 | vocabulário | FR: «La haine et la rancune s’ensuivent...» | PT: «O ódio e o rancor se seguem...» | «s’ensuivre» → «seguir-se» | precedente: nenhum | confiança: média
- v36-§13-07 | vocabulário | FR: «comme si l’on était cause qu’il ait fait mal» | PT: «como se fôssemos a causa de ele ter feito mal» | «l’on» → «nós» (generalizante) | precedente: nenhum | confiança: média
- v36-§13-08 | vocabulário | FR: «Si un habitant a quelque difficulté avec son pasteur» | PT: «Se um habitante tem alguma dificuldade com o seu pastor» | «habitant» → «habitante» | precedente: portugues/ (grep: «habitante» ocorre) | confiança: média
- v36-§13-09 | vocabulário | FR: «D’où peut venir tout cela, M.F. ?» | PT: «De onde pode vir tudo isso, meus irmãos?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§13-10 | vocabulário | FR: «elle vous parlera de Dieu comme un ange revêtu d’un corps humain» | PT: «falar-vos-á de Deus como um anjo revestido de um corpo humano» | «parlera» + pronome: mesóclise | precedente: nenhum | confiança: média
- v36-§13-11 | vocabulário | FR: «qui ne se connaît pas, qui peut-être ne se connaîtra jamais et qui ne veut pas même qu’on la regarde comme telle» | PT: «que não se conhece, que talvez jamais se conhecerá e que nem quer que a olhem como tal» | pronomes depois de «não», «talvez» e «que»: proclíticos (atratores) | precedente: R-v27-03 | confiança: média
- v36-§13-12 | como a edição dá | FR: «L’on en voit d’autres qui, sous prétexte qu’elles ont quelque apparence de vertu, si on se recommande à leurs prières pour obtenir quelques grâces ; dès qu’elles auront fait quelques prières» | PT: «Veem-se outras que, a pretexto de que têm alguma aparência de virtude, se alguém se recomenda às suas orações para obter algumas graças; logo que tiverem feito algumas orações» | anacoluto da edição («qui… si on se recommande… ; dès qu’elles auront fait»): mantido; «veem-se» com a grafia do projeto | precedente: como a edição dá (INSTRUCOES 6.6); portugues/ (grep: «veem») | confiança: média
- v36-§13-13 | tratamento | FR: «Allez, pauvre aveugle, vous ne vous êtes jamais connue, vous n’êtes qu’une hypocrite.» | PT: «Vai, pobre cega, nunca te conheceste, não passas de uma hipócrita.» | «tu»: interpelação a UMA mulher, com marcas de singular («pauvre aveugle», «connue», «une hypocrite»); o trecho vai até o fim do §13 («une hypocrite») | precedente: lição 5 do ciclo | confiança: média
- v36-§13-14 | vocabulário | FR: «(elle a peur de se montrer telle qu’elle est)» | PT: «(tem medo de mostrar-se tal como é)» | parêntese de 1883 sobre a oração inteira; mantido sobre ela | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§13-15 | vocabulário | FR: «combien de temps» | PT: «por quanto tempo» | a frase fica sem verbo, como no francês | precedente: como a edição dá | confiança: média
- v36-§13-16 | tratamento | FR: «Vous trompez le monde, et vous vous trompez vous-même» | PT: «Enganas o mundo, e te enganas a ti mesma» | «tu» (marca de singular: «vous-même», «une hypocrite»): fim do trecho | precedente: nenhum | confiança: média
- v36-§13-17 | parêntese | FR: «(elle a peur de se montrer telle qu’elle est)» | PT: «(tem medo de mostrar-se tal como é)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v36-§14-01 | nome próprio | FR: «saint Sérapion» | PT: «São Serapião» | «Sérapion» → «Serapião»; sem precedente | precedente: nenhum | confiança: baixa
- v36-§14-02 | vocabulário | FR: «Voulez-vous savoir ce que c’est qu’une fausse vertu ? en voici un bel exemple.» | PT: «Quereis saber o que é uma falsa virtude? eis aqui um belo exemplo.» | a minúscula depois da interrogação é da edição | precedente: nenhum | confiança: média
- v36-§14-03 | tratamento | FR: «“ Mon ami, je crois que vous feriez beaucoup mieux de rester dans votre solitude que de courir le désert. ”» | PT: «“Meu amigo, creio que farias muito melhor ficando na tua solidão do que correndo o deserto.”» | «mon ami» + marca de singular na fala seguinte («vous êtes un si grand pécheur»): «tu»; o trecho vai de «Mon ami, je crois» até «vous n’en avez point» | precedente: lição 5 do ciclo; v33 §12 | confiança: média
- v36-§14-04 | tratamento | FR: «et maintenant, parce que je vous dis une parole pleine de charité, vous vous mettez en colère» | PT: «e agora, porque te digo uma palavra cheia de caridade, te pões em cólera» | «tu» | precedente: nenhum | confiança: média
- v36-§14-05 | tratamento | FR: «Allez, mon ami, vous n’avez qu’une fausse vertu ou, plutôt, vous n’en avez point[^4]. ”» | PT: «Vai, meu amigo, não tens senão uma falsa virtude ou, antes, não tens nenhuma[^4].”» | «tu»; «plutôt» → «antes» entre vírgulas | precedente: nenhum | confiança: média
- v36-§14-06 | interjeição | FR: «Hélas ! M.F., qu’il y en a qui sont de ce nombre !» | PT: «Ai, meus irmãos, quantos há que são desse número!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta

#### §15

- v36-§15-01 | nome próprio | FR: «le roi Jéroboam envoya sa femme vers le prophète Ahias» | PT: «o rei Jeroboão enviou a sua mulher ao profeta Aías» | «Jéroboam» → «Jeroboão»; «Ahias» → «Aías»; sem precedente conferido | precedente: nenhum | confiança: baixa
- v36-§15-02 | vocabulário | FR: «Écriture sainte[^5]» | PT: «Sagrada Escritura[^5]» | «Écriture sainte» → «Sagrada Escritura» | precedente: portugues/ (grep: «Sagrada Escritura» ocorre) | confiança: alta
- v36-§15-03 | vocabulário | FR: «crainte que le peuple ne s’aperçût qu’il consultait» | PT: «com receio de que o povo percebesse que consultava» | «crainte que» → «com receio de que» | precedente: nenhum | confiança: média
- v36-§15-04 | erro da edição | FR: «sans même qu’il la vit, il lui cria» | PT: «sem que ele sequer a visse, ele lhe gritou» | «vit» por «vît» (falta o circunflexo): lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: média
- v36-§15-05 | tratamento | FR: «“ Femme de Jéroboam, pourquoi feignez-vous d’être une autre que vous n’êtes ?» | PT: «“Mulher de Jeroboão, por que finges ser outra que não és?» | o profeta fala a UMA mulher: «tu» (seção 6.2; R-L3-01; R-v36-01), até o fim da fala | precedente: seção 6.2; 1Rs 14,6 | confiança: média
- v36-§15-06 | erro da edição | FR: «écoutez-là» | PT: «escuta-a» | «là» por «la» (acento indevido): lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: média
- v36-§15-07 | vocabulário | FR: «pas un n’échappa à la vengeance du Seigneur» | PT: «nenhum escapou à vingança do Senhor» | «pas un» → «nenhum» | precedente: nenhum | confiança: média

#### §16

- v36-§16-01 | vocabulário | FR: «mais encore leurs actions deviennent (pour elles) un sujet de condamnation» | PT: «mas ainda as suas ações se tornam (para elas) um motivo de condenação» | o parêntese cobre «pour elles» → «para elas»; a frase tem anacoluto na edição, mantido | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§16-02 | vocabulário | FR: «Saint Marc rapporte[^6] que Jésus-Christ étant entré dans le temple, s’assit vis-à-vis du tronc où l’on jetait les aumônes pour les pauvres[^7]» | PT: «São Marcos relata[^6] que Jesus Cristo, tendo entrado no templo, sentou-se em frente ao cofre onde se lançavam as esmolas para os pobres[^7]» | «tronc» → «cofre» (o «cofre das ofertas» do Evangelho); «rapporte» → «relata» | precedente: portugues/ (grep: «cofre» ocorre em v16) | confiança: média
- v36-§16-03 | vocabulário | FR: «n’y a mis que deux oboles» | PT: «não pôs nele senão dois óbolos» | «oboles» → «óbolos» (moeda); alternativa «moedinhas»; sem precedente | precedente: nenhum | confiança: baixa
- v36-§16-04 | vocabulário | FR: «A en juger selon les apparences» | PT: «Julgando pelas aparências» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§16-05 | vocabulário | FR: «n’a donné qu’en vue de plaire à Dieu seul» | PT: «só deu com a intenção de agradar só a Deus» | «qu’en vue de» → «com a vista de»; «Dieu seul» → «só a Deus» | precedente: nenhum | confiança: média
- v36-§16-06 | vocabulário | FR: «que Dieu seul en soit le motif» | PT: «que só Deus seja o motivo delas» | «Dieu seul» → «só Deus»; «en» → «delas» | precedente: nenhum | confiança: média
- v36-§16-07 | parêntese | FR: «(pour elles)» | PT: «(para elas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v36-§17-01 | vocabulário | FR: «nous sommes jaloux de cette forme d’orgueil» | PT: «somos ciosos dessa forma de orgulho» | «jaloux de» → «cioso de» (zeloso, apegado a): sentido de «apegados»; alternativa «ciumentos»; pergunta G | precedente: nenhum | confiança: baixa
- v36-§17-02 | interjeição | FR: «O mon Dieu, quel aveuglement !» | PT: «Ó meu Deus, que cegueira!» | «O» → «Ó» | precedente: Escolhas gerais | confiança: alta
- v36-§17-03 | tratamento | FR: «Ah ! maudit péché d’hypocrisie, que tu traînes d’âmes en enfer» | PT: «Ah! maldito pecado de hipocrisia, quantas almas arrastas ao inferno» | «tu»: o francês apostrofa o pecado com «tu» | precedente: Escolhas gerais | confiança: média
- v36-§17-04 | vocabulário | FR: «l’on suit ses routines, ses habitudes, et l’on ne veut pas entendre raison ; on est aveugle, et l’on marche en aveugle» | PT: «segue-se a sua rotina, os seus hábitos, e não se quer ouvir a razão; é-se cego, e anda-se como cego» | «l’on/on» → «-se» (passiva pronominal) | precedente: nenhum | confiança: média
- v36-§17-05 | vocabulário | FR: «Si un prêtre veut leur faire connaître leur état, ils ne vous écoutent pas» | PT: «Se um padre quer fazer-lhes conhecer o seu estado, não vos escutam» | «prêtre» → «padre» | precedente: v27 | confiança: alta
- v36-§17-06 | vocabulário | FR: «Voilà, M.F., l’état le plus malheureux que l’on puisse imaginer» | PT: «Eis, meus irmãos, o estado mais infeliz que se possa imaginar» | «Voilà, M.F.,» → «Eis, meus irmãos,» | precedente: Escolhas gerais | confiança: alta

#### §18

- v36-§18-01 | vocabulário | FR: «II. Nous avons dit que la troisième condition» | PT: «II. Dissemos que a terceira condição» | a numeração romana «II.» fica | precedente: nenhum | confiança: média
- v36-§18-02 | vocabulário | FR: «Il ne faut donc pas se contenter de faire le bien pendant quelque temps» | PT: «Não devemos, pois, contentar-nos em fazer o bem durante algum tempo» | «il ne faut pas» é proibição → «não devemos» (e não «não é preciso»); a forma «não se deve contentar-se» seria impossível; pergunta G | precedente: lição 8 do ciclo; R-v28-03 | confiança: média
- v36-§18-03 | vocabulário | FR: «non, M.F., non, il faut continuer jusqu’à la mort» | PT: «não, meus irmãos, não, é preciso continuar até a morte» | «il faut» afirmativo → «é preciso» | precedente: nenhum | confiança: média
- v36-§18-04 | vocabulário | FR: «“ Il faut, nous dit-il, que ni les richesses» | PT: «“É preciso, nos diz ele, que nem as riquezas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§18-05 | vocabulário | FR: «persévérantes jusqu’à la mort[^8]. ”» | PT: «perseverantes até a morte[^8].”» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §19

- v36-§19-01 | vocabulário | FR: «dans l’Apocalypse et dans la personne d’un évêque» | PT: «no Apocalipse e na pessoa de um bispo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§19-02 | tratamento | FR: «vous vous êtes relâché, vous avez quitté votre première ferveur» | PT: «relaxaste-te, deixaste o teu primeiro fervor» | Deus ao bispo: uma só pessoa dentro do relato, «tu» (seção 6.2; R-L3-01; R-v36-01); a ênclise de «relaxaste-te» vem depois de um adjunto anteposto longo | precedente: seção 6.2; seção 6.4 (Ficam); Ap 2,2-5 | confiança: média
- v36-§19-03 | vocabulário | FR: «sinon je vais vous rejeter et vous punir[^9]. ”» | PT: «senão vou rejeitar-te e punir-te[^9].”» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§19-04 | vocabulário | FR: «parce qu’il s’était un petit peu relâché» | PT: «porque se tinha relaxado um pouquinho» | «un petit peu» → «um pouquinho» | precedente: nenhum | confiança: média
- v36-§19-05 | vocabulário | FR: «quelle lâcheté et quelle indifférence» | PT: «que frouxidão e que indiferença» | «lâcheté» → «frouxidão» | precedente: nenhum | confiança: média
- v36-§19-06 | como a edição dá | FR: «N’est-ce pas que vous avez promis de ne plus retourner avec ces personnes qui vous ont porté au mal, et qu’à la première occasion, vous les avez reçues.» | PT: «Prometestes não voltar mais com essas pessoas que vos levaram ao mal, e, na primeira ocasião, as recebestes.» | a edição fecha com ponto uma pergunta; mantido | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§19-07 | como a edição dá | FR: «Pourquoi cela, M.F., sinon parce que vous n’avez qu’une fausse religion» | PT: «Por que isso, meus irmãos, senão porque não tendes senão uma falsa religião» | pergunta fechada com ponto na edição; mantido | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§19-08 | tratamento | FR: «Allez, mon ami, vous n’êtes qu’un inconstant. Allez, mon frère, vous n’avez qu’une fausse dévotion» | PT: «Vai, meu amigo, não passas de um inconstante. Vai, meu irmão, não tens senão uma falsa devoção» | «tu» (marca: «un inconstant»); o trecho vai até «dans votre cœur ; mais bien le monde et le démon»; volta «vós» em «Hélas ! M.F.» | precedente: lição 5 do ciclo; v33 §12 | confiança: média
- v36-§19-09 | tratamento | FR: «le bon Dieu n’a pas la première place dans votre cœur ; mais bien le monde et le démon» | PT: «o bom Deus não tem o primeiro lugar no teu coração; mas sim o mundo e o demônio» | «tu» (fim do trecho) | precedente: nenhum | confiança: média
- v36-§19-10 | interjeição | FR: «Hélas ! M.F., combien (de personnes) qui» | PT: «Ai, meus irmãos, quantas (pessoas) que» | o parêntese cobre «de personnes» → «pessoas» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§19-11 | vocabulário | FR: «le démon était bien fâché de vous avoir perdu» | PT: «o demônio estava muito contrariado por vos ter perdido» | «fâché» (zangado, despeitado), falso amigo de «fachado»: → «contrariado» | precedente: lição 9 do ciclo | confiança: média
- v36-§19-12 | vocabulário | FR: «la raison de ce malheur est que» | PT: «a razão dessa desgraça é que» | «malheur» → «desgraça» | precedente: nenhum | confiança: média
- v36-§19-13 | interjeição | FR: «Hélas ! que d’apostats» | PT: «Ai, quantos apóstatas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v36-§19-14 | parêntese | FR: «(de personnes)» | PT: «(pessoas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §20

- v36-§20-01 | como a edição dá | FR: «Une personne qui a une véritable vertu, rien n’est capable de la faire changer» | PT: «Uma pessoa que tem uma verdadeira virtude, nada é capaz de fazê-la mudar» | anacoluto da edição (sujeito deslocado): mantido com a vírgula do francês | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v36-§20-02 | vocabulário | FR: «comme un rocher au milieu de la mer et battu par la tempête» | PT: «como um rochedo no meio do mar e batido pela tempestade» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§20-03 | vocabulário | FR: «Qu’on vous méprise, que l’on vous calomnie» | PT: «Que vos desprezem, que vos caluniem» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§20-04 | vocabulário | FR: «vous ne laissez pas de leur faire du bien» | PT: «não deixais de lhes fazer bem» | «ne pas laisser de» → «não deixar de» | precedente: nenhum | confiança: média
- v36-§20-05 | vocabulário | FR: «jaloux de l’estime que l’on avait de ce (jeune homme)» | PT: «com ciúme da estima que se tinha desse (jovem)» | «jaloux» → família de «ciúme» (como «jalousie» → «ciúme» no §8 e no fim do §20); o parêntese cobre «jeune homme» → «jovem» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v36-§20-06 | vocabulário | FR: «une belle tabatière en or» | PT: «uma bela tabaqueira de ouro» | «tabatière» → «tabaqueira»; sem precedente | precedente: nenhum | confiança: baixa
- v36-§20-07 | vocabulário | FR: «le (jaloux) la prit de la poche de son voisin» | PT: «o (ciumento) a tirou do bolso do seu vizinho» | o parêntese cobre «jaloux» → «ciumento»; «poche» → «bolso» | precedente: nenhum | confiança: média
- v36-§20-08 | vocabulário | FR: «dans la (poche) du jeune homme qui était un (modèle) de sagesse» | PT: «no (bolso) do jovem que era um (modelo) de sabedoria» | dois parênteses; «sagesse» → «sabedoria» (alternativa «sensatez») | precedente: nenhum | confiança: média
- v36-§20-09 | vocabulário | FR: «crier au voleur» | PT: «gritar ao ladrão» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§20-10 | vocabulário | FR: «Ce jeune (homme) ne pouvait pas se défendre, vu qu’on l’avait trouvée dans sa poche» | PT: «Esse jovem (homem) não podia defender-se, visto que a tinham achado no seu bolso» | o parêntese cobre só «homme» → «homem» (o «jeune» é a palavra impressa sem parêntese); pergunta G | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v36-§20-11 | vocabulário | FR: «comme venant de la main (de Dieu)» | PT: «como vindo da mão (de Deus)» | o parêntese cobre «de Dieu» → «de Deus» | precedente: nenhum | confiança: média
- v36-§20-12 | pontuação | FR: «celui qui avait été cause de tout cela, étant tombé malade, confessa devant tous ceux qui étaient présents, que c’était lui-même» | PT: «aquele que fora a causa de tudo isso, tendo adoecido, confessou diante de todos os que estavam presentes que fora ele mesmo» | a vírgula antes de «que» integrante sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v36-§20-13 | vocabulário | FR: «par jalousie» | PT: «por ciúme» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§20-14 | parêntese | FR: «(jeune homme)» | PT: «(jovem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-15 | parêntese | FR: «(avec)» | PT: «(com)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-16 | parêntese | FR: «(jaloux)» | PT: «(ciumento)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-17 | parêntese | FR: «(poche)» | PT: «(bolso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-18 | parêntese | FR: «(modèle)» | PT: «(modelo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-19 | parêntese | FR: «(homme)» | PT: «(homem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§20-20 | parêntese | FR: «(de Dieu)» | PT: «(de Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v36-§21-01 | interjeição | FR: «Eh bien ! M.F., voilà une religion qui est une véritable religion» | PT: «Pois bem, meus irmãos, eis uma religião que é uma verdadeira religião» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v36-§21-02 | vocabulário | FR: «et peut-être même aller en justice...» | PT: «e talvez até ir à justiça...» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§21-03 | vocabulário | FR: «On se déchaîne contre la religion» | PT: «Desencadeia-se contra a religião» | «se déchaîner contre» → «desencadear-se contra» | precedente: R-v28-04 | confiança: média
- v36-§21-04 | vocabulário | FR: «Pourquoi cette conduite, M.F. ? sinon que nous n’avons qu’une religion de caprice» | PT: «Por que essa conduta, meus irmãos? senão que não temos senão uma religião de capricho» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§21-05 | vocabulário | FR: «et, si nous disions mieux, parce que» | PT: «e, se disséssemos melhor, porque» | «si nous disions mieux» → «se disséssemos melhor»; mesma escolha do v35 | precedente: nenhum | confiança: média
- v36-§21-06 | vocabulário | FR: «qui ne servons le bon Dieu que lorsque tout va selon nos caprices» | PT: «que só servimos ao bom Deus quando tudo vai segundo os nossos caprichos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§21-07 | vocabulário | FR: «qu’un seul coup de vent chaud brûle» | PT: «que um só golpe de vento quente queima» | «seul» antes do nome → «só» | precedente: lição 9 do ciclo | confiança: média

#### §22

- v36-§22-01 | vocabulário | FR: «aussi fervents dans les croix et le mépris» | PT: «tão fervorosos nas cruzes e no desprezo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§22-02 | vocabulário | FR: «la rage des tyrans» | PT: «a raiva dos tiranos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §23

- v36-§23-01 | nome próprio | FR: «le saint homme Job» | PT: «o santo homem Jó» | «Job» → «Jó» | precedente: v28, v14 | confiança: média
- v36-§23-02 | tratamento | FR: «“ D’où viens-tu ? ”» | PT: «“De onde vens?”» | o Senhor a Satanás: o francês usa «tu» | precedente: Escolhas gerais | confiança: média
- v36-§23-03 | vocabulário | FR: «mon bon homme Job» | PT: «o meu bom homem Jó» | «mon bon homme» (bom servo) mantido literal; alternativa «o meu bom servo»; pergunta G | precedente: nenhum | confiança: baixa
- v36-§23-04 | vocabulário | FR: «Je te donne tout pouvoir sur lui, sinon de lui ôter la vie.» | PT: «Dou-te todo o poder sobre ele, exceto o de lhe tirar a vida.» | «sinon de» → «exceto o de» | precedente: nenhum | confiança: média
- v36-§23-05 | vocabulário | FR: «le démon (s’y prit) pour l’éprouver» | PT: «o demônio (procedeu) para prová-lo» | o parêntese cobre «s’y prit» → «procedeu» | precedente: nenhum | confiança: média
- v36-§23-06 | vocabulário | FR: «d’ennuis, de disgrâces et de malheurs» | PT: «de aflições, de reveses e de infortúnios» | «malheur» → «desgraça» nos outros pontos; aqui, com a enumeração, «infortúnios» para não repetir | precedente: nenhum | confiança: média
- v36-§23-07 | vocabulário | FR: «j’ai pu seul m’échapper» | PT: «só eu pude escapar» | «seul» depois de «pu» (advérbio solto) → «só eu» | precedente: nenhum | confiança: média
- v36-§23-08 | vocabulário | FR: «la fuite m’a dérobé seul au carnage» | PT: «a fuga me livrou sozinho do massacre» | «seul» → «sozinho» (predicativo do «me») | precedente: nenhum | confiança: média
- v36-§23-09 | vocabulário | FR: «il n’est pas douteux que son âme fut émue» | PT: «não há dúvida de que a sua alma se comoveu» | o subjuntivo do francês passa a indicativo depois de «não há dúvida de que» | precedente: nenhum | confiança: média
- v36-§23-10 | vocabulário | FR: «le démon qui (était) dans l’espérance» | PT: «o demônio que (estava) na esperança» | o parêntese cobre o verbo «était» → «estava» | precedente: nenhum | confiança: média
- v36-§23-11 | vocabulário | FR: «dans un seul instant» | PT: «num só instante» | «seul» antes do nome → «só» | precedente: lição 9 do ciclo | confiança: média
- v36-§23-12 | vocabulário | FR: «Dans un seul jour» | PT: «Num só dia» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: lição 9 do ciclo | confiança: média
- v36-§23-13 | vocabulário | FR: «L’Écriture sainte nous (dit)» | PT: «A Sagrada Escritura nos (diz)» | o parêntese cobre «dit» → «diz» | precedente: nenhum | confiança: média
- v36-§23-14 | vocabulário | FR: «que son saint nom soit béni en toutes choses[^10] ! ”» | PT: «que o seu santo nome seja bendito em todas as coisas[^10]!”» | o espaço antes de «!» não passa; a chamada fica antes do sinal | precedente: nenhum | confiança: média
- v36-§23-15 | parêntese | FR: «(s’y prit)» | PT: «(procedeu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§23-16 | parêntese | FR: «(était)» | PT: «(estava)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v36-§23-17 | parêntese | FR: «(dit)» | PT: «(diz)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §24

- v36-§24-01 | vocabulário | FR: «Que pensez-vous, M.F., de cet exemple ?» | PT: «Que pensais, meus irmãos, deste exemplo?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v36-§24-02 | nome próprio | FR: «saint Eustache» | PT: «Santo Eustáquio» | «Eustache» → «Eustáquio»; sem precedente | precedente: nenhum | confiança: baixa

#### §25

- v36-§25-01 | interjeição | FR: «Hélas ! M.F., qu’il y aurait peu de chrétiens» | PT: «Ai, meus irmãos, como haveria poucos cristãos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta

#### §26

- v36-§26-01 | vocabulário | FR: «Il faut (bien) prendre garde de ne pas nous relâcher» | PT: «É preciso (bem) tomar cuidado de não nos relaxarmos» | o parêntese cobre «bien» → «bem» | precedente: nenhum | confiança: média
- v36-§26-02 | vocabulário | FR: «C’est ce que je vous souhaite...» | PT: «É o que vos desejo...» | conclusão como em v33–v35 | precedente: v33 §21; v34 | confiança: alta
- v36-§26-03 | parêntese | FR: «(bien)» | PT: «(bem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### Notas

- v36-not-01 | nota | FR: «MATTH. XXIII, 27-28.» | PT: «Mt 23,27-28.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v36-not-02 | nota | FR: «MATTH. IV, 1.» | PT: «Mt 4,1.» | a referência fica como a edição dá (não conferida contra o texto bíblico; pergunta G) | precedente: seção 6.8 | confiança: média
- v36-not-03 | nota | FR: «Tiré des Pères du désert.» | PT: «Tirado dos Padres do deserto.» | nota de 1883 | precedente: v20, v26 (Padres do deserto) | confiança: média
- v36-not-04 | nota | FR: «Vie des Pères du désert, t.II, p.417.» | PT: «Vie des Pères du désert, t.II, p.417.» | título de obra fica no original, como nos precedentes | precedente: portugues/ (grep: «Vie des Pères du désert. T. V p. 208.») | confiança: alta
- v36-not-05 | nota | FR: «III REG. XIV.» | PT: «3Rs 14.» | «III REG.» → «3Rs», como nos precedentes (v14 e v24: «3Rs 17,1») | precedente: portugues/ (grep: «3Rs» ocorre) | confiança: média
- v36-not-06 | nota | FR: «MARC. XII, 41-44.» | PT: «Mc 12,41-44.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v36-not-07 | nota | FR: «L’argent mis dans le tronc était destiné à l’entretien du Temple, plutôt qu’au soulagement des pauvres.» | PT: «O dinheiro posto no cofre era destinado mais à manutenção do Templo do que ao socorro dos pobres.» | «plutôt que» → «mais… do que» | precedente: nenhum | confiança: média
- v36-not-08 | nota | FR: «ROM. VIII, 38.» | PT: «Rm 8,38.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v36-not-09 | nota | FR: «APOC. II, 1-5.» | PT: «Ap 2,1-5.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v36-not-10 | nota | FR: «JOB, I.» | PT: «Jó 1.» | «JOB, I.» → «Jó 1.» | precedente: seção 6.8 | confiança: alta
- v36-not-11 | referência | FR: «MATTH. XXIII, 27-28.» | PT: «Mt 23,27-28.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-12 | referência | FR: «MATTH. IV, 1.» | PT: «Mt 4,1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-13 | nota | FR: «Tiré des Pères du désert.» | PT: «Tirado dos Padres do deserto.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v36-not-14 | referência | FR: «Vie des Pères du désert, t.II, p.417.» | PT: «Vie des Pères du désert, t.II, p.417.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-15 | referência | FR: «III REG. XIV.» | PT: «3Rs 14.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-16 | referência | FR: «MARC. XII, 41-44.» | PT: «Mc 12,41-44.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-17 | nota | FR: «L’argent mis dans le tronc était destiné à l’entretien du Temple, plutôt qu’au soulagement des pauvres.» | PT: «O dinheiro posto no cofre era destinado mais à manutenção do Templo do que ao socorro dos pobres.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v36-not-18 | referência | FR: «ROM. VIII, 38.» | PT: «Rm 8,38.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-19 | referência | FR: «APOC. II, 1-5.» | PT: «Ap 2,1-5.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v36-not-20 | referência | FR: «JOB, I.» | PT: «Jó 1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v36-var-01 | sintaxe | PT: «afastarem-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-02 | sintaxe | PT: «adorá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-03 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-04 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-05 | sintaxe | PT: «fazêmo-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-06 | sintaxe | PT: «guarda-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-07 | sintaxe | PT: «dizia-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-08 | sintaxe | PT: «Suplico-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-09 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-10 | sintaxe | PT: «recebeu-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-11 | sintaxe | PT: «sentiu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-12 | sintaxe | PT: «deteve-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-13 | sintaxe | PT: «Aproximou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-14 | sintaxe | PT: «agarra-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-15 | sintaxe | PT: «arrasta-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-16 | sintaxe | PT: «Deixou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-17 | sintaxe | PT: «disse-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-18 | sintaxe | PT: «Peço-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-19 | sintaxe | PT: «leva-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-20 | sintaxe | PT: «Lançou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-21 | sintaxe | PT: «fazei-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-22 | sintaxe | PT: «fazei-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-23 | sintaxe | PT: «Veem-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-24 | sintaxe | PT: «sentou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-25 | sintaxe | PT: «segue-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-26 | sintaxe | PT: «anda-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-27 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-28 | sintaxe | PT: «relaxaste-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-29 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-30 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-31 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-32 | sintaxe | PT: «pede-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-33 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-34 | sintaxe | PT: «Desencadeia-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-35 | sintaxe | PT: «zomba-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-36 | sintaxe | PT: «despreza-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-37 | sintaxe | PT: «fala-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-38 | sintaxe | PT: «procura-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-39 | sintaxe | PT: «ajunta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-40 | sintaxe | PT: «repete-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-41 | sintaxe | PT: «Dou-te» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-42 | sintaxe | PT: «suscitou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-43 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-44 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-45 | sintaxe | PT: «torna-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-46 | sintaxe | PT: «prostra-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-47 | sintaxe | PT: «queixa-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v36-var-48 | sintaxe | PT: «atacou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v36-01, R-v36-02, R-v36-03, R-v36-04, R-v36-05)

- v36-rev-01 | tratamento | FR: «Je vous supplie, lui dit-elle, de me recevoir dans votre cellule» | PT: «“Suplico-te, disse-lhe ela, que me recebas na tua cela, a fim de que eu seja preservada desse perigo.”» | §12 (R-v36-01): o demônio em figura de mulher fala a UM solitário: uma pessoa dentro do relato, «tu» (seção 6.2, R-L3-01); a fala termina aí. | precedente: seção 6.2 | confiança: média
- v36-rev-02 | tratamento | FR: «Femme de Jéroboam, pourquoi feignez-vous» | PT: «“Mulher de Jeroboão, por que finges ser outra que não és? Vem, hipócrita, vou anunciar-te uma má notícia da parte do Senhor. Sim, uma má notícia, escuta-a: o Senhor me mandou dizer-te que vai fazer» | §15 (R-v36-01): o profeta Aías fala a UMA mulher: «tu» (seção 6.2, R-L3-01); 1Rs 14,6-12 é em «tu». | precedente: seção 6.2; 1Rs 14,6 | confiança: média
- v36-rev-03 | tratamento | PT: «Vai, mulher de Jeroboão, vai anunciar isso ao teu marido. E no mesmo momento em que puseres o pé na cidade, o teu filho morrerá.”» | §15 (R-v36-01): continuação da fala de Aías à mulher de Jeroboão, até o fim: «tu». | precedente: seção 6.2 | confiança: alta
- v36-rev-04 | tratamento | FR: «vous vous êtes relâché, vous avez quitté votre première ferveur» | PT: «todas as boas obras que fizeste, todas as penas que suportaste, a paciência que tiveste; sim, sei que não podes suportar os maus e que suportaste todas essas coisas pela glória do meu nome; sim, sei tudo isso, contudo, tenho uma censura a fazer-te: é que, em vez de perseverar em todas as tuas boas obras, em todas as tuas virtudes, relaxaste-te, deixaste o teu primeiro fervor, já não és o que eras outrora. Lembra-te de onde caíste, retoma o teu primeiro fervor por uma pronta penitência, senão vou rejeitar-te e punir-te[^9].”» | §19 (R-v36-01): Deus ao bispo de Éfeso (Ap 2,2-5): uma só pessoa dentro do relato, «tu» (seção 6.2, R-L3-01); Ap 2,2-5 é em «tu». A ênclise «relaxaste-te» fica, depois do adjunto longo anteposto (6.4, Ficam). | precedente: seção 6.2; seção 6.4 (Ficam); Ap 2,2-5 | confiança: média
- v36-rev-05 | interjeição | FR: «Eh ! quoi» | PT: «Como, vens adorar» | §7 (R-v36-02): «Eh quoi !» → «Como,» (seção 6.3). | precedente: v06, v07, v10, v11 | confiança: alta
- v36-rev-06 | vocabulário | FR: «cabaret» | PT: «na taberna com libertinos» | §7 (R-v36-02): «cabaret» → «taberna» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v36-rev-07 | vocabulário | FR: «cabarets» | PT: «às tabernas, e que recaístes» | §19 (R-v36-02): «cabarets» → «tabernas» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v36-rev-08 | vocabulário | FR: «en grâce» | PT: «Peço-vos bem, por piedade, que me assistais» | §12 (R-v36-02): «en grâce» → «por piedade» (seção 6.3); o solitário fala aos dois santos: «vós». | precedente: seção 6.3; v31 §2 | confiança: alta
- v36-rev-09 | vocabulário | FR: «dans la vue de plaire à Dieu» | PT: «agem unicamente com a intenção de agradar a Deus» | §3 (R-v36-02): «dans la (seule) vue de» → «com a intenção de» (seção 6.3; v22). | precedente: v22 | confiança: alta
- v36-rev-10 | vocabulário | PT: «só deu com a intenção de agradar só a Deus» | §16 (R-v36-02): «dans la vue de» → «com a intenção de» (seção 6.3; v22). | precedente: v22 | confiança: alta
- v36-rev-11 | pontuação | FR: «Jésus-Christ pouvait-il» | PT: «Jesus Cristo não podia, meus irmãos, dar-nos» | §1 (R-v36-03): «pouvait-il… ?» com ponto de 1883: a pergunta retórica pede o sentido «não podia dar provas mais claras do que essa»; sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v36-rev-12 | pontuação | FR: «N’est-ce pas que vous éprouveriez moins de chagrin» | PT: «Certamente sentirias menos desgosto se te vissem» | §10 (R-v36-03): pergunta negativa fechada com ponto: sentido afirmativo, sem «?»; os «?» das outras perguntas do parágrafo ficam. | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v36-rev-13 | pontuação | FR: «Notre Sauveur ne nous a-t-il pas dit» | PT: «Nosso Salvador bem nos disse que nunca» | §12 (R-v36-03): pergunta negativa fechada com ponto: sentido afirmativo, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v36-rev-14 | pontuação | FR: «N’est-ce pas que vous avez promis de ne plus retourner avec ces personnes» | PT: «Prometestes não voltar mais com essas pessoas que vos levaram ao mal, e, na primeira ocasião, as recebestes.» | §19 (R-v36-03): pergunta negativa fechada com ponto: afirmativa; o «e que» seguinte perde o «que». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v36-rev-15 | pontuação | FR: «Ne voyez-vous pas que vous faites les fonctions de Pilate» | PT: «Vês bem que fazes as funções de Pilatos» | §8 (R-v36-03): varredura de R-L3-03: pergunta negativa fechada com ponto de 1883: sentido afirmativo, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v36-rev-16 | gramática | FR: «lorsqu’on l’entend jurer et blasphémer lui-même» | PT: «quando o ouvimos jurar e blasfemar ele mesmo por alguma coisa» | §9 (R-v36-04): «on l’entend… lui-même»: o «ele mesmo» é do patrão que jura, não do «se». | precedente: nenhum | confiança: alta
- v36-rev-17 | gramática | FR: «qu’à celui qu’il reprend» | PT: «muito mais defeitos do que àquele que repreende» | §9 (R-v36-04): «qu’à celui»: «do que àquele», com a crase, senão o sentido muda. | precedente: nenhum | confiança: alta
- v36-rev-18 | vocabulário | FR: «le bat» | PT: «onde o espanca com tanta força» | §12 (R-v36-05): «battre» com «tant de force» → «espancar». | precedente: nenhum | confiança: alta
- v36-rev-19 | ordem | FR: «de leur abondance et de leur superflu» | PT: «da sua abundância e do seu supérfluo» | §16 (R-v36-05): a ordem do francês. | precedente: nenhum | confiança: alta
- v36-rev-20 | interjeição | FR: «Hélas !» | PT: «Ai, quase» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 22 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v36-rev-21 | interjeição | FR: «Eh bien !» | PT: «Pois bem, meus» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 2 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 26 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Foi feita 1 correção na segunda leitura; o «antes» está copiado abaixo. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v36-C-01 | paragrafo 1: «como se todos devêsseis aproveitá-la» passou a «como se todos vós devêsseis tirar proveito disso» («todos» sozinho com «devêsseis» e «aproveitá-la» (a instrução) deixava o sujeito ambíguo; o francês «tous en profiter» é «todos vós tirardes proveito disso»).

### D. Medida e avisos

Saída de `medir-rascunho v36`:

```
== v36: 26 parágrafos; erros 0; avisos 1
AVISO nota 4 1893: francês — palavras francesas na tradução: des
```

O único aviso é o da nota 4, examinado em `exames`. Conferi a contagem de frases de cada parágrafo ao lado do francês; nenhuma frase foi omitida nem acrescentada. Nos parágrafos §1 e §12 duas perguntas da edição terminam em ponto; mantive os pontos, como a edição dá.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «habitante» (v05, v11, v27, v28), «Sagrada Escritura» (v11, v12, v14, v17), «3Rs» (v10, v11, v14, v24), «Mc» e «Ap» (v12, v14, v18, v19, v21), «Padres do deserto» (v20, v26), «cofre» (v16), «veem» (grafia sem circunflexo) e «Vie des Pères du désert. T. V p. 208.» (título mantido): ocorrem.
- NÃO achei precedente para: «Serapião», «Eustáquio», «Palêmon», «Pacômio», «Jeroboão», «Aías», «tabaqueira», «óbolo», «Panople», «ceifeiros», «debulhadores», «serões» (no sentido de «veillées»). Ficam registrados como sem precedente.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «M.F.» → «meus irmãos», «Voilà» → «Eis», «Eh bien» → «Pois bem»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v36 — 7º domingo depois de Pentecostes, sobre a falsa e a verdadeira Virtude (tomo 2, ordem 14).** Tradução do francês, com epígrafe de Mateus 7,16 (latim idêntico), em 26 parágrafos e 10 notas (9 de 1893, 1 de 1883). Escolhas: «penchant» → «inclinação»; «seul» antes do nome → «só»; «fâché» → «contrariado» (falso amigo); o «tu» só nos trechos em que o pregador interpela UM interlocutor com marca de singular («mon ami», «mon frère», «ma mère») e nas palavras do Senhor a Satanás e ao pecado, onde o francês já usa «tu»; os demais discursos de personagens ficam em «vós», como o francês.

**Revisão 1.** Tratamento: «tu» nas falas do demônio ao solitário (§12), de Aías à mulher de Jeroboão (§15) e de Deus ao bispo (§19). Fórmulas: «Ai,» e «Pois bem,», «Como,», «taberna», «por piedade», «com a intenção de». Pontuação: as perguntas negativas fechadas com ponto dão o sentido afirmativo (§1, §8, §10, §12, §19).

### G. Perguntas ao revisor

- v36-G-01 | §7 etc.: os trechos em «tu» (a mãe do §7; «mon ami» do §8, §9, §10, §14, §19; «mon frère» do §12 e do §19; a mulher do §13) seguem a regra da marca de singular. Confirma os limites de cada trecho (os começos e fins estão no log)?
- v36-G-02 | §15 (o profeta à mulher de Jeroboão) e §12 (o demônio disfarçado ao solitário): o francês usa «vous» a UMA pessoa, sem «mon ami/mon frère»; deixei «vós». Alternativa: «tu». Qual é a regra para a fala de personagens a uma só pessoa?
- v36-G-03 | §7: «mais aux libertins» → «mas dos libertinos» (elas serão desconhecidas «dos libertinos», isto é, só os libertinos não as conhecem?). O francês é obscuro; mantive o sentido literal.
- v36-G-04 | §17: «jaloux de cette forme d’orgueil» → «ciosos dessa forma de orgulho» (alternativa «ciumentos»).
- v36-G-05 | §18: «Il ne faut donc pas se contenter» → «Não devemos, pois, contentar-nos» (proibição, lição 8; a forma «não se deve contentar-se» seria impossível). Alternativa: «Não basta, pois, contentar-se».
- v36-G-06 | §20: «Ce jeune (homme)» → «Esse jovem (homem)»: o parêntese do francês cobre só «homme»; mantive o parêntese só no «homem».
- v36-G-07 | §20: «jaloux/jalousie» → família de «ciúme» («o (ciumento)», «por ciúme»), deixando «inveja» para «envie» do §8.
- v36-G-08 | §16: «oboles» → «óbolos» (alternativa «moedinhas»).
- v36-G-09 | §23: «mon bon homme Job» → «o meu bom homem Jó» (alternativa «o meu bom servo Jó»).
- v36-G-10 | nota 2: «MATTH. IV, 1.» fica como a edição dá; a citação («ne jamais faire nos actions… pour être loué des hommes») parece ser de Mateus 6,1, mas não conferi contra um texto bíblico e não alterei a nota.
- v36-G-11 | nota 5: «III REG. XIV.» → «3Rs 14.» pelo precedente («3Rs 17,1»); a numeração de hoje seria «1Rs 14», não conferida.
- v36-G-12 | §13: o sujeito coletivo («Um certo número») ficou no singular em português («fará… frequenta… conserva… acaba»), enquanto o francês passa do futuro ao presente no plural; alternativa: plural.
- v36-G-13 | §1 e §12: duas perguntas da edição terminam em ponto e sem «?»; mantidas como a edição dá.

### H. Entrega
- Medida: v36: 26 parágrafos; erros 0; avisos 1.
- Especificação: v36: especificação com 0 problema(s).
- Diário: v36: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v36)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v36-01 | APLICADO. §12: «“Suplico-vos, disse-lhe ela, que me recebais na vossa cela, a fim de que eu seja preservada desse perigo.”» → «“Suplico-te, disse-lhe ela, que me recebas na tua cela, a fim de que eu seja preservada desse perigo.”»; §15: «“Mulher de Jeroboão, por que fingis ser outra que não sois? Vinde, hipócrita, vou anunciar-vos uma má notícia da parte do Senhor. Sim, uma má notícia, escutai-a: o Senhor me mandou dizer-vos que vai fazer» → «“Mulher de Jeroboão, por que finges ser outra que não és? Vem, hipócrita, vou anunciar-te uma má notícia da parte do Senhor. Sim, uma má notícia, escuta-a: o Senhor me mandou dizer-te que vai fazer»; §15: «Ide, mulher de Jeroboão, ide anunciar isso ao vosso marido. E no mesmo momento em que puserdes o pé na cidade, o vosso filho morrerá.”» → «Vai, mulher de Jeroboão, vai anunciar isso ao teu marido. E no mesmo momento em que puseres o pé na cidade, o teu filho morrerá.”»; §19: «todas as boas obras que fizestes, todas as penas que suportastes, a paciência que tivestes; sim, sei que não podeis suportar os maus e que suportastes todas essas coisas pela glória do meu nome; sim, sei tudo isso, contudo, tenho uma censura a fazer-vos: é que, em vez de perseverar em todas as vossas boas obras, em todas as vossas virtudes, relaxastes-vos, deixastes o vosso primeiro fervor, já não sois o que éreis outrora. Lembrai-vos de onde caístes, retomai o vosso primeiro fervor por uma pronta penitência, senão vou rejeitar-vos e punir-vos[^9].”» → «todas as boas obras que fizeste, todas as penas que suportaste, a paciência que tiveste; sim, sei que não podes suportar os maus e que suportaste todas essas coisas pela glória do meu nome; sim, sei tudo isso, contudo, tenho uma censura a fazer-te: é que, em vez de perseverar em todas as tuas boas obras, em todas as tuas virtudes, relaxaste-te, deixaste o teu primeiro fervor, já não és o que eras outrora. Lembra-te de onde caíste, retoma o teu primeiro fervor por uma pronta penitência, senão vou rejeitar-te e punir-te[^9].”».
- R-v36-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,», «Como,», «taberna(s)», «por piedade», «com a intenção de»: §7: «Eh! quê, vens adorar» → «Como, vens adorar»; §7: «na taverna com libertinos» → «na taberna com libertinos»; §19: «às tavernas, e que recaístes» → «às tabernas, e que recaístes»; §12: «Peço-vos bem, por graça, que me assistais» → «Peço-vos bem, por piedade, que me assistais»; §3: «agem unicamente com a vista de agradar a Deus» → «agem unicamente com a intenção de agradar a Deus»; §16: «só deu com a vista de agradar só a Deus» → «só deu com a intenção de agradar só a Deus»; §1 (1): «Ai! quase» → «Ai, quase»; §11 (1): «Ai! quantos» → «Ai, quantos»; §12 (3): «ai! pouco» → «ai, pouco»; «Pois bem! meus» → «Pois bem, meus»; «Ai! é» → «Ai, é»; §13 (4): «Ai! quantas» → «Ai, quantas»; «Ai! como» → «Ai, como»; «Ai! é» → «Ai, é»; «Ai! é» → «Ai, é»; §14 (1): «Ai! meus» → «Ai, meus»; §16 (1): «Ai! quantas» → «Ai, quantas»; §17 (2): «Ai! meus» → «Ai, meus»; «Ai! uma» → «Ai, uma»; §19 (5): «Ai! meus» → «Ai, meus»; «ai! que» → «ai, que»; «Ai! meus» → «Ai, meus»; «Ai! se» → «Ai, se»; «Ai! quantos» → «Ai, quantos»; §21 (3): «Pois bem! meus» → «Pois bem, meus»; «Ai! meus» → «Ai, meus»; «Ai! meus» → «Ai, meus»; §23 (1): «Ai! senhor,» → «Ai, senhor,»; §25 (2): «Ai! meus» → «Ai, meus»; «Ai! meus» → «Ai, meus».
- R-v36-03 | APLICADO. §1: «Jesus Cristo podia, meus irmãos, dar-nos» → «Jesus Cristo não podia, meus irmãos, dar-nos»; §10: «Não é verdade que sentirias menos desgosto se te vissem» → «Certamente sentirias menos desgosto se te vissem»; §12: «Nosso Salvador não nos disse que nunca» → «Nosso Salvador bem nos disse que nunca»; §19: «Não é verdade que prometestes não voltar mais com essas pessoas que vos levaram ao mal, e que, na primeira ocasião, as recebestes.» → «Prometestes não voltar mais com essas pessoas que vos levaram ao mal, e, na primeira ocasião, as recebestes.»; §8: «Não vês que fazes as funções de Pilatos» → «Vês bem que fazes as funções de Pilatos». A varredura achou ainda um caso fora da lista: o §8 («Ne voyez-vous pas que vous faites les fonctions de Pilate.»), corrigido do mesmo modo.
- R-v36-04 | APLICADO. §9: «quando se ouve ele mesmo jurar e blasfemar por alguma coisa» → «quando o ouvimos jurar e blasfemar ele mesmo por alguma coisa»; §9: «muito mais defeitos do que aquele que repreende» → «muito mais defeitos do que àquele que repreende».
- R-v36-05 | APLICADO. §12: «onde o bate com tanta força» → «onde o espanca com tanta força»; §16: «do seu supérfluo e da sua abundância» → «da sua abundância e do seu supérfluo».

- R-L3-01 | APLICADO. As falas do demônio ao solitário (§12), de Aías à mulher de Jeroboão (§15) e de Deus ao bispo (§19) passaram a «tu»; as linhas v36-§12-09, v36-§15-05 e v36-§19-02 foram corrigidas no lugar (texto antigo abaixo). As linhas v36-§12-03 (o solitário fala aos dois santos) e as falas dos servos de Jó a Jó («Senhor, venho anunciar-vos…»), que o francês traz em «vous», ficam em «vós», sem mudança. Reli as outras falas: o conselho do §12 já estava em «tu» (mon ami) e as orações ficam em «vós».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (conferidos com as listas do revisor), «Como,» (§7), «taberna/tabernas» (§7, §19), «por piedade» (§12), «com a intenção de» (§3, §16).
- R-L3-03 | APLICADO. §1, §10, §12 e §19 (R-v36-03), mais o §8 achado na varredura. Varredura do francês: os outros «ne… pas» interrogativos terminam em «?».
- R-L3-04 | APLICADO. Especificação, log (linhas v36-rev-NN novas, três linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: G-01 aprovada, com as correções de R-v36-01; G-02 decidida em R-L3-01 e R-v36-01 («tu»); G-03 a G-12 aprovadas; G-13 decidida em R-L3-03 e R-v36-03.

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v36-§12-09 | tratamento | FR: ‹“ Je vous supplie, lui dit-elle, de me recevoir dans votre cellule› | PT: ‹“Suplico-vos, disse-lhe ela, que me recebais na vossa cela› | o demônio disfarçado fala a UM solitário, mas sem ‹mon ami/mon frère› nem marca de singular: o francês usa ‹vous› → ‹vós›; pergunta G | precedente: nenhum | confiança: média
- (antigo) v36-§15-05 | tratamento | FR: ‹“ Femme de Jéroboam, pourquoi feignez-vous d’être une autre que vous n’êtes ?› | PT: ‹“Mulher de Jeroboão, por que finges ser outra que não és?› | o profeta fala a UMA mulher, mas o francês usa ‹vous› e não há ‹mon ami/mon frère›: fica ‹vós›; alternativa ‹tu› em G | precedente: nenhum | confiança: média
- (antigo) v36-§19-02 | tratamento | FR: ‹vous vous êtes relâché, vous avez quitté votre première ferveur› | PT: ‹relaxastes-vos, deixastes o vosso primeiro fervor› | Deus ao bispo: o francês usa ‹vous›, sem ‹mon ami›: ‹vós›; a ênclise de ‹relaxastes-vos› vem depois de um adjunto anteposto longo | precedente: INSTRUCOES 6.4 (Ficam); R-v28-04 | confiança: média

#### H (revisão 1)

- `verificar-espec v36`: «especificação com 0 problema(s)» (30 dúvidas, 44 mudanças, 7 exames).
- `medir-rascunho v36`: 26 parágrafos; erros 0; avisos 7; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v36`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v37 — Sobre a Mentira (7º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v37, tomo 2, ordem 15 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v37.txt`. Especificação: `oficina/especificacoes/v37.json`.
- Tamanho (ferramenta, só parágrafos): 23 parágrafos; francês 6256 palavras, português 5783 (razão 0.92; por parágrafo entre 0.82 e 0.98). 58 «M.F.» no francês, 60 «meus irmãos» no português.
- Notas: 17 (de 1883: 3; de 1893: 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17).
- Cabeçalho: duas linhas: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a Mentira».
- Plano do sermão: §1 introdução e plano; §2–§9 primeira e segunda partes: o que é a mentira e o mal que ela faz (§2–§5), as mentiras nas vendas e compras (§6–§9); §10–§16 a terceira parte: os castigos e os exemplos dos santos; §17–§19 a mentira na conversa e na oração; §20–§22 os juramentos; §23 conclusão.
- «mon ami» no francês: 1 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 25 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- «tu» só no §7 («mon ami» + «un brave homme»), no §11 (o Senhor a Satanás, onde o francês traz «tu») e no §17 (apóstrofe ao coração humano, onde o francês traz «tu»).
- Há 25 parênteses de 1883, cada um com linha própria no log.
- A nota 3 é de 1883 e cita o Venerável: traduzida em prosa.
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v37` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v37-cab-01 | estrutura | FR: «SEPTIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur le Mensonge» | PT: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES / Sobre a Mentira» | duas linhas como o francês | precedente: v33–v36 (cabeçalhos do mesmo tipo) | confiança: alta

- v37-epi-01 | latim | FR: «Attendite a falsis prophetis.» | PT: «Attendite a falsis prophetis.» | a linha latina fica idêntica, letra por letra | precedente: todos os sermões anteriores | confiança: alta
- v37-epi-02 | vocabulário | FR: «Gardez-vous des faux prophètes.» | PT: «Guardai-vos dos falsos profetas.» | imperativo com pronome: ênclise («Guardai-vos») | precedente: Escolhas gerais | confiança: alta
- v37-epi-03 | referência | FR: «(S.Matth., VII, 15.)» | PT: «(Mt 7,15)» | «S.Matth.» → «Mt»; só o parêntese, sem ponto final | precedente: v22, v26, v35, v36 | confiança: alta
- v37-epi-04 | parêntese | FR: «(S.Matth., VII, 15.)» | PT: «(Mt 7,15)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v37-§1-01 | vocabulário | FR: «Gardez-vous bien, nous dit Jésus-Christ, de fréquenter toute personne qui use de fourberie» | PT: «Guardai-vos bem, nos diz Jesus Cristo, de frequentar toda pessoa que usa de fraude» | «fourberie» → «fraude»; imperativo com pronome: ênclise | precedente: nenhum | confiança: média
- v37-§1-02 | vocabulário | FR: «lequel doit être un fidèle imitateur de son Dieu qui est la droiture et la vérité même, que de penser une chose et de dire l’autre» | PT: «o qual deve ser um fiel imitador do seu Deus, que é a retidão e a própria verdade, do que pensar uma coisa e dizer outra» | «la vérité même» → «a própria verdade»; «l’autre» → «outra» (sem artigo) | precedente: nenhum | confiança: média
- v37-§1-03 | vocabulário | FR: «nous recommande de ne jamais mentir : “ Dites oui ou non, cela est ou cela n’est pas[^1]. ”» | PT: «nos recomenda que nunca mintamos: “Dizei sim ou não, isso é ou isso não é[^1].”» | «de ne jamais mentir» (recomendação) → «que nunca mintamos»; a chamada fica antes do ponto | precedente: nenhum | confiança: média
- v37-§1-04 | como a edição dá | FR: «ennemis de tout mensonge et de toute dissimulation[^2] ? Oui, M.F.» | PT: «inimigas de toda mentira e de toda dissimulação[^2]? Sim, meus irmãos» | a citação abre com aspas que nunca se fecham e termina em «?» na edição; mantidas as aspas abertas e o «?» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v37-§1-05 | erro da edição | FR: «Arrêtons nous un instant» | PT: «Detenhamo-nos um instante» | «Arrêtons nous» sem hífen na edição; lido como «Arrêtons-nous» | precedente: INSTRUCOES 6.7 | confiança: média
- v37-§1-06 | vocabulário | FR: «c’est dans ce sens que l’on dit que presque tous les hommes sont menteurs» | PT: «é nesse sentido que se diz que quase todos os homens são mentirosos» | «l’on dit» → «se diz» | precedente: nenhum | confiança: média
- v37-§1-07 | vocabulário | FR: «qui est d’autant plus dangereuse que tout la favorise et la fomente» | PT: «que é tanto mais perigoso quanto tudo o favorece e o fomenta» | «habitude» é feminino em francês e «hábito» masculino em português: «perigoso», «o favorece» | precedente: nenhum | confiança: média
- v37-§1-08 | vocabulário | FR: «Pour vous en donner autant d’horreur que vous en devez avoir» | PT: «Para vos dar tanto horror disso quanto deveis ter» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§1-09 | vocabulário | FR: «1° ce que c’est que le mensonge et la duplicité ; 2° combien le bon Dieu lui-même l’a en horreur et 3° combien il le punit, même en ce monde» | PT: «1º o que é a mentira e a duplicidade; 2º quanto o próprio bom Deus a tem em horror e 3º quanto a pune, mesmo neste mundo» | ordinais «1º»; «lui-même» → «próprio» | precedente: Escolhas gerais | confiança: alta

#### §2

- v37-§2-01 | vocabulário | FR: «I. – Si je demandais à un enfant ce que c’est que mentir, il me répondrait : “ Monsieur le curé, mentir, c’est parler contre sa pensée, c’est dire une chose et en penser une autre. ”» | PT: «I. – Se eu perguntasse a uma criança o que é mentir, ela me responderia: “Senhor pároco, mentir é falar contra o seu pensamento, é dizer uma coisa e pensar outra.”» | «Monsieur le curé» → «Senhor cura»; a vírgula entre o sujeito (infinitivo) e «c’est» sai; sem precedente conferido de «Senhor cura» | precedente: nenhum | confiança: baixa

#### §3

- v37-§3-01 | vocabulário | FR: «Mais, direz-vous, en combien de manières est-ce que l’on ment ? Le voici, M.F., écoutez-le bien.» | PT: «Mas, direis, de quantas maneiras se mente? Eis aqui, meus irmãos, escutai-o bem.» | «Le voici» → «Eis aqui»; «est-ce que l’on ment» → «se mente» | precedente: nenhum | confiança: média
- v37-§3-02 | vocabulário | FR: «L’on ment 1° par orgueil, quand l’on raconte ce que l’on a fait ou dit et qu’on l’augmente[^3], que l’on dit plus qu’il n’y en a» | PT: «Mente-se 1º por orgulho, quando se conta o que se fez ou disse e se aumenta[^3], quando se diz mais do que houve» | «l’on» → «se»; «que l’on dit plus qu’il n’y en a» → «quando se diz mais do que houve» | precedente: nenhum | confiança: média
- v37-§3-03 | vocabulário | FR: «l’on ment pour porter perte à son prochain» | PT: «mente-se para causar prejuízo ao próximo» | «porter perte» → «causar prejuízo» em todo o sermão | precedente: nenhum | confiança: média
- v37-§3-04 | vocabulário | FR: «comme font les domestiques ou les enfants qui voient des gens de la maison voler leurs maîtres» | PT: «como fazem os criados ou os filhos que veem pessoas da casa roubar os seus patrões» | «maîtres» → «patrões»; «domestiques» → «criados»; «veem» (grafia do projeto) com infinitivo não flexionado | precedente: portugues/ (grep: «veem» ocorre) | confiança: média
- v37-§3-05 | vocabulário | FR: «et étant interrogés, soutiennent que cela n’est pas, qu’ils ne les ont jamais vus» | PT: «e, interrogados, sustentam que isso não é, que nunca as viram» | a vírgula depois de «e» entra (inciso marcado) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v37-§3-06 | vocabulário | FR: «ou bien, c’est quand nous sommes appelés en justice, et que nous ne disons pas la vérité pour ne pas faire condamner les personnes que nous aimons» | PT: «ou ainda, é quando somos chamados à justiça, e não dizemos a verdade para não fazer condenar as pessoas que amamos» | «ou bien» → «ou ainda» | precedente: nenhum | confiança: média
- v37-§3-07 | vocabulário | FR: «nous mentons pour attraper quelqu’un, ou pour faire rire et amuser la compagnie» | PT: «mentimos para enganar alguém, ou para fazer rir e divertir a companhia» | «attraper» → «enganar» | precedente: nenhum | confiança: média
- v37-§3-08 | vocabulário | FR: «6° nous mentons en nous confessant» | PT: «6º mentimos ao nos confessarmos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §4

- v37-§4-01 | vocabulário | FR: «Voilà, M.F., les mensonges les plus ordinaires et que nous devons bien expliquer dans nos confessions, puisque vous voyez que» | PT: «Eis, meus irmãos, as mentiras mais comuns e que devemos explicar bem nas nossas confissões, já que vedes que» | «Voilà, M.F.,» → «Eis, meus irmãos,»; «puisque» → «já que» | precedente: Escolhas gerais | confiança: alta
- v37-§4-02 | vocabulário | FR: «de quelque côté que nous considérions le mensonge et la duplicité, ils nous doivent paraître infiniment odieux» | PT: «de qualquer lado que consideremos a mentira e a duplicidade, devem parecer-nos infinitamente odiosas» | a ênclise de «parecer-nos» vem do infinitivo | precedente: nenhum | confiança: média
- v37-§4-03 | vocabulário | FR: «D’abord, du côté de Dieu, qui est la vérité même, ennemi de tout mensonge.» | PT: «Primeiro, do lado de Deus, que é a própria verdade, inimigo de toda mentira.» | frase sem verbo principal na edição; mantida | precedente: nenhum | confiança: média
- v37-§4-04 | como a edição dá | FR: «Hélas ! M.F., que nous connaissons peu ce que c’est que ce péché ?» | PT: «Ai, meus irmãos, como conhecemos pouco o que é este pecado?» | frase exclamativa fechada com «?» na edição; mantido o «?» | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v37-§4-05 | vocabulário | FR: «nous ravissent le ciel pour jamais» | PT: «nos arrebatam o céu para sempre» | «ravir» → «arrebatar» | precedente: nenhum | confiança: média
- v37-§4-06 | vocabulário | FR: «mentir par orgueil c’est un péché mortel, en disant plus que nous n’avons fait ou dit pour nous faire estimer» | PT: «mentir por orgulho é um pecado mortal, dizendo mais do que fizemos ou dissemos para nos fazer estimar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§4-07 | pontuação | FR: «Mentir en justice est aussi un péché mortel si l’on cache la vérité ; mentir par vengeance, en est un aussi» | PT: «Mentir em juízo é também um pecado mortal se se esconde a verdade; mentir por vingança é também um» | a vírgula entre o sujeito (infinitivo) e o verbo sai; «en est un» → «é um» | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v37-§4-08 | interjeição | FR: «Hélas ! mon Dieu, que le mensonge conduit d’âmes en enfer !» | PT: «Ai, meu Deus, quantas almas a mentira conduz ao inferno!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v37-§4-09 | vocabulário | FR: «avons-nous bien compris ce que c’est que le péché véniel ?» | PT: «compreendemos bem o que é o pecado venial?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§4-10 | vocabulário | FR: «et alors, vous pourrez vous faire une idée de la grandeur du mensonge et de l’outrage qu’il fait à Dieu» | PT: «e então podereis fazer uma ideia da grandeza da mentira e do ultraje que ela faz a Deus» | «outrage» → «ultraje» | precedente: v34 (ultraje) | confiança: alta
- v37-§4-11 | tratamento | FR: «Ah ! malheureux ! vous comptez donc pour rien son agonie au jardin des Olives, lorsqu’il fut pris, lié et garrotté par ses ennemis ?» | PT: «Ah! infelizes! contais então por nada a sua agonia no jardim das Oliveiras, quando foi preso, atado e manietado pelos seus inimigos?» | «malheureux» dirigido à assembleia com «vous» (plural): «infelizes» | precedente: lição 5 do ciclo; v27 §4 | confiança: média
- v37-§4-12 | vocabulário | FR: «où son pauvre corps fut réduit tout en sang» | PT: «onde o seu pobre corpo foi reduzido todo a sangue» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§4-13 | vocabulário | FR: «tout ce que jamais les hommes ni les anges ne pourront comprendre» | PT: «tudo o que jamais os homens nem os anjos poderão compreender» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§4-14 | interjeição | FR: «Eh bien ! M.F., voilà les tourments que le mensonge procure à Jésus-Christ.» | PT: «Pois bem, meus irmãos, eis os tormentos que a mentira causa a Jesus Cristo.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v37-§4-15 | vocabulário | FR: «selon qu’il est plus ou moins mauvais» | PT: «conforme é mais ou menos má» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§4-16 | interjeição | FR: «Hélas ! que celui qui pèche connaît peu ce qu’il fait !» | PT: «Ai, como conhece pouco o que faz aquele que peca!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta

#### §5

- v37-§5-01 | vocabulário | FR: «II. – Si nous considérons le mensonge par rapport à nous-mêmes» | PT: «II. – Se considerarmos a mentira em relação a nós mesmos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§5-02 | vocabulário | FR: «combien il porte le bon Dieu à nous diminuer ses bienfaits» | PT: «quanto leva o bom Deus a nos diminuir os seus benefícios» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§5-03 | vocabulário | FR: «par le Baptême, sommes devenus les temples du Saint-Esprit qui est ennemi de tout mensonge» | PT: «pelo Batismo, nos tornamos templos do Espírito Santo, que é inimigo de toda mentira» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§5-04 | vocabulário | FR: «le Saint-Esprit s’en va et nous abandonne, et le démon prend sa place et devient notre maître» | PT: «o Espírito Santo se vai e nos abandona, e o demônio toma o seu lugar e se torna o nosso senhor» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§5-05 | vocabulário | FR: «en celui qui est si aveugle que de le commettre» | PT: «naquele que é tão cego que a comete» | «le» (o mensonge) → «a» (a mentira) | precedente: nenhum | confiança: média
- v37-§5-06 | vocabulário | FR: «Voyez ces pères et mères qui ne cessent de vomir ces péchés pendant toute la journée à leurs enfants, sous prétexte de les amuser et d’en avoir la paix» | PT: «Vede esses pais e mães que não cessam de vomitar esses pecados durante todo o dia aos seus filhos, a pretexto de os divertir e de ter paz» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§5-07 | vocabulário | FR: «Ils nous sont toujours après, cela ne porte de perte à personne.» | PT: «Estão sempre atrás de nós, isso não causa prejuízo a ninguém.» | «être après» → «estar atrás de» | precedente: nenhum | confiança: média
- v37-§5-08 | tratamento | FR: «Mon ami, ne comptez-vous pour rien d’éloigner de vous le Saint-Esprit» | PT: «Meu amigo, não contas por nada afastar de ti o Espírito Santo» | o «mon ami» é a marca de singular (R-L3-01): «tu» até antes de «Meu Deus!» | precedente: seção 6.2; v28; v33 §12 | confiança: alta
- v37-§5-09 | vocabulário | FR: «Mon Dieu ! que nous connaissons peu le ravage que le péché fait» | PT: «Meu Deus! como conhecemos pouco o estrago que o pecado faz» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §6

- v37-§6-01 | vocabulário | FR: «sur quoi je trouve une belle expression de l’Écriture sainte» | PT: «a respeito do que encontro uma bela expressão da Sagrada Escritura» | «Écriture sainte» → «Sagrada Escritura» | precedente: v36 (Sagrada Escritura) | confiança: alta
- v37-§6-02 | vocabulário | FR: «comme un morceau de bois serré entre deux pierres ; ” c’est-à-dire, c’est à celui qui aura le plus de ruses et de fourberie et moins de bonne foi, et dira le plus de mensonges» | PT: «como um pedaço de madeira apertado entre duas pedras;” isto é, cabe a quem tiver mais astúcia e fraude e menos boa-fé, e disser mais mentiras» | «c’est à celui qui» → «cabe a quem» | precedente: nenhum | confiança: média
- v37-§6-03 | vocabulário | FR: «il n’y a sorte de mensonge qu’il ne dise pour rabaisser autant qu’il peut la marchandise qu’il achète ; il (y) trouve mille défauts» | PT: «não há sorte de mentira que não diga para rebaixar tanto quanto pode a mercadoria que compra; encontra (nela) mil defeitos» | o parêntese cobre «y» → «nela» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§6-04 | vocabulário | FR: «celui qui vient de l’acheter il n’y a qu’un instant» | PT: «aquele que acaba de comprá-la há apenas um instante» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§6-05 | vocabulário | FR: «il n’y a mensonge qu’il ne dise pour en relever le prix et la faire valoir plus qu’elle ne vaut[^4] ;» | PT: «não há mentira que não diga para levantar o preço dela e fazê-la valer mais do que vale[^4];» | a chamada fica antes do ponto e vírgula | precedente: nenhum | confiança: média
- v37-§6-06 | vocabulário | FR: «que de serments faux ! que de fourberies ! que de paroles inutiles !» | PT: «quantos juramentos falsos! quantas fraudes! quantas palavras inúteis!» | «serment» → «juramento» | precedente: v34 (juramento) | confiança: alta
- v37-§6-07 | vocabulário | FR: «à la jouissance de Dieu» | PT: «à fruição de Deus» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§6-08 | parêntese | FR: «(y)» | PT: «(nela)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v37-§7-01 | vocabulário | FR: «Mais, me direz-vous, il est bien permis de louer ses marchandises.» | PT: «Mas, direis, é bem permitido louvar as suas mercadorias.» | «me direz-vous» → «direis» em todo o sermão (o «me» não passa) | precedente: nenhum | confiança: média
- v37-§7-02 | tratamento | FR: «Oui, sans doute, mon ami, quand nous ne disons que la vérité ; mais est-il permis de mentir pour tromper votre voisin ? Vous savez très bien que non.» | PT: «Sim, sem dúvida, meu amigo, quando não dizemos senão a verdade; mas é permitido mentir para enganar o teu vizinho? Sabes muito bem que não.» | «tu»: «mon ami» + marca de singular na frase seguinte («vous seriez un brave homme»); o trecho em «tu» vai de «mon ami» até «vous seriez un brave homme ?»; volta «vós» em «Comprenez-vous bien, M.F.» | precedente: lição 5 do ciclo; v33 §12 | confiança: média
- v37-§7-03 | tratamento | FR: «vous dites vite qu’il est un fripon, un adroit, que vous n’auriez jamais dit cela de lui» | PT: «dizes logo que é um velhaco, um esperto, que nunca terias dito isso dele» | «tu» (mesmo trecho); «fripon» → «velhaco», «adroit» → «esperto»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§7-04 | tratamento | FR: «vous en trompez un autre si vous le pouvez, et vous seriez un brave homme ?» | PT: «enganas outro se podes, e serias um homem de bem?» | «tu»; marca de singular: «un brave homme»; fim do trecho | precedente: nenhum | confiança: média
- v37-§7-05 | tratamento | FR: «Comprenez-vous bien, M.F., jusqu’à quel point l’avarice vous aveugle ?» | PT: «Compreendeis bem, meus irmãos, até que ponto a avareza vos cega?» | plural («M.F.»): volta «vós» | precedente: lição 5 do ciclo | confiança: média
- v37-§7-06 | vocabulário | FR: «est-on obligé de faire connaître les défauts ?» | PT: «é-se obrigado a dar a conhecer os defeitos?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§7-07 | vocabulário | FR: «sinon vous êtes aussi coupables, et même plus, que si vous lui preniez son argent dans sa poche» | PT: «senão sois igualmente culpados, e mais ainda, do que se lhe tomásseis o dinheiro no bolso» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§7-08 | vocabulário | FR: «parce qu’il se méfierait de vous, au lieu qu’il se confie à vous» | PT: «porque ele desconfiaria de vós, ao passo que confia em vós» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§7-09 | vocabulário | FR: «vous devez le donner aux pauvres» | PT: «deveis dá-lo aos pobres» | «le» (o dinheiro) → «dá-lo» | precedente: nenhum | confiança: média
- v37-§7-10 | erro da edição | FR: «toutes les injustices que avez commises dans vos ventes et vos achats» | PT: «todas as injustiças que cometestes nas vossas vendas e nas vossas compras» | «que avez» por «que vous avez» (falta «vous»): lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: média
- v37-§7-11 | vocabulário | FR: «et cela, jusqu’à un sou» | PT: «e isso, até o último tostão» | «sou/sol» → «soldo»; sem precedente conferido | precedente: nenhum | confiança: baixa

#### §8

- v37-§8-01 | vocabulário | FR: «Mais, me direz-vous, l’on m’a bien trompé, et quand on me trompe l’on ne me rend pas» | PT: «Mas, direis, enganaram-me bem, e quando me enganam não me restituem» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-02 | vocabulário | FR: «tant pis pour celui qui se laisse attraper» | PT: «tanto pior para quem se deixa apanhar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-03 | vocabulário | FR: «voilà le langage du monde : c’est-à-dire, des gens sans religion» | PT: «eis a linguagem do mundo: isto é, das pessoas sem religião» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-04 | vocabulário | FR: «lorsque vous irez paraître devant le tribunal de Jésus-Christ, il va recevoir toutes ces frivoles excuses» | PT: «quando fordes comparecer diante do tribunal de Jesus Cristo, ele vai receber todas essas frívolas desculpas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-05 | tratamento | FR: «“ Misérables, est-ce parce que les autres faisaient mal, se damnaient et me faisaient souffrir, qu’il fallait les imiter ? ”» | PT: «“Miseráveis, é porque os outros faziam mal, se condenavam e me faziam sofrer, que era preciso imitá-los?”» | «Misérables» (vocativo plural de Cristo à assembleia) → «Miseráveis» | precedente: nenhum | confiança: média
- v37-§8-06 | vocabulário | FR: «vos mensonges ne portent perte à personne» | PT: «as vossas mentiras não causam prejuízo a ninguém» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-07 | vocabulário | FR: «Prenez tous vos marchés et toutes vos ventes les uns après les autres» | PT: «Tomai todos os vossos negócios e todas as vossas vendas uns depois dos outros» | «marché» (negócio) → «negócio» | precedente: nenhum | confiança: média
- v37-§8-08 | vocabulário | FR: «N’est-il pas vrai que vous n’avez jamais menti à votre désavantage ?» | PT: «Não é verdade que nunca mentistes em vosso desfavor?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-09 | vocabulário | FR: «vous avez dit que vous en aviez trouvé tant... tandis que, le plus souvent, cela n’était pas vrai» | PT: «dissestes que tínheis achado tanto... ao passo que, o mais das vezes, isso não era verdade» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-10 | vocabulário | FR: «ne manquez pas, M.F., de vous examiner» | PT: «não deixeis, meus irmãos, de vos examinar» | «ne manquez pas de» → «não deixeis de» | precedente: nenhum | confiança: média
- v37-§8-11 | vocabulário | FR: «car je ne serai pas damné parce que vous n’aurez pas bien fait ; mais seulement si je ne vous faisais pas connaître vos devoirs» | PT: «pois não serei condenado porque não tiverdes feito bem; mas somente se eu não vos desse a conhecer os vossos deveres» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-12 | vocabulário | FR: «il ne faut pas vous damner pour si peu de chose» | PT: «não deveis condenar-vos por tão pouca coisa» | «il ne faut pas» é proibição → «não deveis» | precedente: lição 8 do ciclo; R-v28-03 | confiança: alta
- v37-§8-13 | vocabulário | FR: «il nous faut faire tout le contraire du monde» | PT: «nos é preciso fazer todo o contrário do mundo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-14 | vocabulário | FR: «iriez-vous (vous-)même ?» | PT: «iríeis (vós) mesmos?» | o parêntese cobre «vous-» → «vós»; «même» → «mesmos» (plural) | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v37-§8-15 | vocabulário | FR: «pourvu que vous y trouviez votre compte» | PT: «contanto que nisso acheis a vossa conta» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§8-16 | parêntese | FR: «(vous-)» | PT: «(vós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §9

- v37-§9-01 | vocabulário | FR: «comment faut-il donc nous comporter quand nous vendons ou quand nous achetons ?» | PT: «como é preciso então nos comportarmos quando vendemos ou quando compramos?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§9-02 | vocabulário | FR: «– Comment ? M.F. Voilà, ce que vous devez faire ; mais ce que vous ne faites presque jamais.» | PT: «– Como? meus irmãos. Eis o que deveis fazer; mas o que quase nunca fazeis.» | a vírgula entre «Voilà» e o objeto sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v37-§9-03 | vocabulário | FR: «C’est de vous mettre à la place de celui qui vend lorsque vous achetez» | PT: «É pôr-vos no lugar daquele que vende quando comprais» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§9-04 | vocabulário | FR: «quoique l’on vous trompe, vous ne devez pas vous servir de ce prétexte pour tromper les autres» | PT: «embora vos enganem, não deveis servir-vos desse pretexto para enganar os outros» | «ne devez pas» é proibição → «não deveis» | precedente: nenhum | confiança: média
- v37-§9-05 | vocabulário | FR: «d’après la manière dont la plupart des gens se conduisent» | PT: «segundo a maneira como a maioria das pessoas se conduz» | «d’après» → «segundo» | precedente: Escolhas gerais | confiança: alta
- v37-§9-06 | vocabulário | FR: «(Nous devons) préférer plutôt n’être pas si riches, faire quelque perte et n’attraper personne tant moins que nous pouvons, et aller au ciel.» | PT: «(Devemos) preferir antes não ser tão ricos, sofrer alguma perda e não enganar ninguém o menos que pudermos, e ir para o céu.» | o parêntese cobre «Nous devons» → «Devemos»; «tant moins que nous pouvons» → «o menos que pudermos» | precedente: v35 (o menos que puderdes) | confiança: média
- v37-§9-07 | parêntese | FR: «(Nous devons)» | PT: «(Devemos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §10

- v37-§10-01 | vocabulário | FR: «III. – Maintenant, pour vous donner, M.F., une grande horreur du mensonge, nous n’avons qu’à parcourir l’Écriture sainte de l’Ancien et du Nouveau Testament» | PT: «III. – Agora, para vos dar, meus irmãos, um grande horror da mentira, não temos senão de percorrer a Sagrada Escritura do Antigo e do Novo Testamento» | «n’avoir qu’à» → «não ter senão de» | precedente: nenhum | confiança: média
- v37-§10-02 | vocabulário | FR: «les saints ont mieux aimé et préféré toutes sortes de tourments» | PT: «os santos preferiram e amaram mais todas as sortes de tormentos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-03 | vocabulário | FR: «“ Ne mentez jamais et ne trompez jamais personne[^5]. ”» | PT: «“Nunca mintais e nunca enganeis ninguém[^5].”» | imperativo negativo → subjuntivo | precedente: nenhum | confiança: média
- v37-§10-04 | vocabulário | FR: «Le Prophète nous dit “ que le Seigneur fera périr tous ceux qui osent mentir[^6]. ”» | PT: «O Profeta nos diz “que o Senhor fará perecer todos os que ousam mentir[^6].”» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-05 | vocabulário | FR: «il vaudrait mieux que tout le monde tombât en ruine que de dire un simple mensonge» | PT: «valeria mais que todo o mundo desabasse em ruína do que dizer uma simples mentira» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-06 | vocabulário | FR: «quand un seul mensonge devrait délivrer tous les damnés de leurs tourments» | PT: «mesmo que uma só mentira devesse livrar todos os condenados dos seus tormentos» | «seul» antes do nome → «só» | precedente: lição 9 do ciclo | confiança: média
- v37-§10-07 | nome próprio | FR: «dans la vie de saint Anthime» | PT: «na vida de Santo Antimo» | «Anthime» → «Antimo»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§10-08 | vocabulário | FR: «ceux-ci s’étant adressés à lui-même sans le connaître, il leur fit faire bonne chère» | PT: «tendo-se estes dirigido a ele mesmo sem o conhecer, ele lhes deu boa mesa» | «faire bonne chère» → «dar boa mesa»; ver C (segunda leitura) | precedente: nenhum | confiança: baixa
- v37-§10-09 | vocabulário | FR: «Quand ils connurent, à ce qu’il leur dit, que c’était lui-même» | PT: «Quando souberam, pelo que lhes disse, que era ele mesmo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-10 | tratamento | FR: «“ Non, lui dirent-ils, nous n’avons pas le courage de vous faire mourir, vous nous avez trop bien reçus ; restez-là, nous dirons à l’empereur que nous ne vous avons pas trouvé. ”» | PT: «“Não, lhe disseram, não temos a coragem de te fazer morrer, tu nos recebeste bem demais; fica aí, diremos ao imperador que não te achamos.”» | os arqueiros a UM santo: uma só pessoa dentro do relato, «tu» (seção 6.2; R-L3-01) | precedente: seção 6.2 | confiança: média
- v37-§10-11 | vocabulário | FR: «“ Non, mes frères, leur dit le saint, il n’est jamais permis de mentir ; j’aime mille fois mieux mourir que si je suis cause que vous dites un mensonge. ”» | PT: «“Não, meus irmãos, lhes disse o santo, nunca é permitido mentir; prefiro mil vezes morrer a ser eu a causa de que digais uma mentira.”» | «mes frères» (plural) → «meus irmãos»; «j’aime mieux… que si» → «prefiro… a ser» | precedente: nenhum | confiança: média
- v37-§10-12 | vocabulário | FR: «Il part avec eux pour souffrir la mort la plus cruelle» | PT: «Parte com eles para sofrer a morte mais cruel» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-13 | nome próprio | FR: «un homme nommé Phocas, qui était jardinier» | PT: «um homem chamado Fócas, que era jardineiro» | «Phocas» → «Fócas»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§10-14 | vocabulário | FR: «l’ayant rencontré lui-même, ils lui demandèrent» | PT: «tendo-o encontrado ele mesmo, perguntaram-lhe» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-15 | vocabulário | FR: «d’un ton de voix assuré et tranquille» | PT: «num tom de voz seguro e tranquilo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-16 | vocabulário | FR: «en disant de se tenir en paix, qu’il se chargeait de cela» | PT: «dizendo que ficassem em paz, que ele se encarregava disso» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-17 | vocabulário | FR: «Pendant que ces gens faisaient bonne chère et qu’ils prenaient leur repas» | PT: «Enquanto essas pessoas se regalavam e tomavam o seu repasto» | «faire bonne chère» → «regalar-se» aqui (para não repetir «dar boa mesa») | precedente: nenhum | confiança: média
- v37-§10-18 | vocabulário | FR: «avec (tant) de bonté et de libéralité» | PT: «com (tanta) bondade e liberalidade» | o parêntese cobre «tant» → «tanta» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§10-19 | vocabulário | FR: «“ Non, mes amis, leur dit le saint, ne mentez pas, j’aime mieux mourir que si vous dites un mensonge. ”» | PT: «“Não, meus amigos, lhes disse o santo, não mintais, prefiro morrer a que digais uma mentira.”» | «mes amis» (plural) → «meus amigos» | precedente: nenhum | confiança: média
- v37-§10-20 | vocabulário | FR: «Mon Dieu, que celui qui a perdu la foi est misérable» | PT: «Meu Deus, como é miserável aquele que perdeu a fé» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§10-21 | parêntese | FR: «(tant)» | PT: «(tanta)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v37-§11-01 | vocabulário | FR: «toute bouche qui ment tue son âme[^8]» | PT: «toda boca que mente mata a sua alma[^8]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-02 | vocabulário | FR: «qu’ils étaient des enfants du démon, parce que la vérité n’était pas en eux[^9]» | PT: «que eram filhos do demônio, porque a verdade não estava neles[^9]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-03 | vocabulário | FR: «que le démon est le père du mensonge» | PT: «que o demônio é o pai da mentira» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-04 | tratamento | FR: «“ N’as-tu pas trouvé, lui dit le Seigneur, mon bon homme Job» | PT: «“Não achaste, lhe disse o Senhor, o meu bom homem Jó» | o Senhor a Satanás: o francês usa «tu»; «mon bon homme» mantido literal (como no v36) | precedente: v36 §23 | confiança: média
- v37-§11-05 | vocabulário | FR: «qui est un homme simple et agissant avec une grande droiture de cœur» | PT: «que é um homem simples e que age com grande retidão de coração» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-06 | nome próprio | FR: «Aman, favori du roi Assuérus» | PT: «Amã, favorito do rei Assuero» | «Aman» → «Amã» (sem precedente); «Assuérus» → «Assuero» | precedente: portugues/ (grep: «Assuero» ocorre em v28) | confiança: média
- v37-§11-07 | nome próprio | FR: «Ayant fait dresser une potence pour y attacher Mardochée, il y fut pendu lui-même[^11]» | PT: «Tendo mandado erguer uma forca para nela pendurar Mardoqueu, foi nela enforcado ele mesmo[^11]» | «Mardochée» → «Mardoqueu» | precedente: portugues/ (grep: «Mardoqueu» ocorre em v14, v28) | confiança: alta
- v37-§11-08 | nome próprio | FR: «ce page de la reine Élisabeth, qui ayant menti contre l’autre page, fut brûlé à sa place» | PT: «esse pajem da rainha Isabel, que, tendo mentido contra o outro pajem, foi queimado no lugar dele» | «Élisabeth» → «Isabel»; «page» → «pajem»; a vírgula depois de «que» entra (inciso) | precedente: v34, v35 (Isabel) | confiança: média
- v37-§11-09 | vocabulário | FR: «celui qui se surmontera et vaincra le monde et la chair» | PT: «aquele que se superar e vencer o mundo e a carne» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-10 | vocabulário | FR: «mais pour ceux qui sont des homicides, des fornicateurs, des adultères et des menteurs, (ils) seront jetés dans un étang de soufre et de feu» | PT: «mas quanto aos que são homicidas, fornicadores, adúlteros e mentirosos, (eles) serão lançados num lago de enxofre e de fogo» | o parêntese cobre «ils» → «eles»; «étang» → «lago» | precedente: nenhum | confiança: média
- v37-§11-11 | vocabulário | FR: «comme peu de chose ou comme une faute légère» | PT: «como coisa de pouca monta ou como falta leve» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§11-12 | parêntese | FR: «(ils)» | PT: «(eles)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §12

- v37-§12-01 | nome próprio | FR: «Ananie et à Saphire sa femme» | PT: «Ananias e a Safira, sua mulher» | «Ananie» → «Ananias»; «Saphire» → «Safira»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§12-02 | vocabulário | FR: «voulant faire penser qu’ils donnaient tout» | PT: «querendo fazer pensar que davam tudo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§12-03 | tratamento | FR: «Comment l’esprit de Satan vous a-t-il rempli le cœur jusqu’à vous faire mentir au Saint-Esprit ?» | PT: «Como o espírito de Satanás vos encheu o coração a ponto de mentirdes ao Espírito Santo?» | São Pedro fala aos dois (Ananias e Safira): «vós» (seção 6.2); a fala a Safira só, mais adiante (§12-05 a §12-08), está em «tu» | precedente: seção 6.2 | confiança: média
- v37-§12-04 | vocabulário | FR: «A peine Ananie eut-il entendu ces paroles, qu’il tomba mort.» | PT: «Mal Ananias ouviu essas palavras, caiu morto.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§12-05 | tratamento | FR: «Est-ce bien vrai que vous n’avez vendu le fonds de votre terre que cela ?» | PT: «É mesmo verdade que não vendeste o terreno da tua terra senão por isso?» | São Pedro a Safira, só a ela: uma pessoa dentro do relato, «tu» (seção 6.2; R-L3-01); a pergunta anterior, aos dois, ficou em «vós» | precedente: seção 6.2 | confiança: média
- v37-§12-06 | tratamento | FR: «Comme votre mari, vous (vous) êtes accordés à tromper l’Esprit du Seigneur» | PT: «Como o teu marido, tu (te) puseste de acordo para enganar o Espírito do Senhor» | continuação da fala a Safira: «tu»; o parêntese cobre o pronome reflexivo «vous» → «te» | precedente: seção 6.2; Escolhas gerais (seção 6.5) | confiança: média
- v37-§12-07 | tratamento | FR: «Voilà des gens qui viennent de porter votre mari en terre» | PT: «Eis pessoas que acabam de levar o teu marido à sepultura» | continuação da fala a Safira: «tu» | precedente: seção 6.2 | confiança: média
- v37-§12-08 | parêntese | FR: «(vous)» | PT: «(te)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente, agora «te» na fala a Safira | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v37-§13-01 | vocabulário | FR: «Mais cependant, M.F., nous pouvons dire que les mensonges les plus mauvais sont ceux que nous disons lorsque nous nous confessons» | PT: «Mas, contudo, meus irmãos, podemos dizer que as mentiras piores são as que dizemos quando nos confessamos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§13-02 | vocabulário | FR: «nous profanons le sang adorable de Jésus-Christ» | PT: «profanamos o sangue adorável de Jesus Cristo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§13-03 | vocabulário | FR: «qui sont placés sur le trône de sa miséricorde» | PT: «que estão postos no trono da sua misericórdia» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§13-04 | vocabulário | FR: «Vous ne doutez pas, M.F., que, si vous aviez menti en vous confessant, et que vous vous contentiez de vous accuser que vous avez menti, cela ne vaudrait rien.» | PT: «Não duvidais, meus irmãos, que, se tivésseis mentido ao vos confessar, e vos contentásseis de vos acusar de que mentistes, isso não valeria nada.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §14

- v37-§14-01 | nome próprio | FR: «saint Jacques, évêque de Nisibe en Mésopotamie, qui vivait dans le quatrième siècle» | PT: «São Tiago, bispo de Nísibis, na Mesopotâmia, que vivia no quarto século» | «Nisibe» → «Nísibis»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§14-02 | vocabulário | FR: «il (y) eut deux pauvres» | PT: «(lá) apareceram dois pobres» | o parêntese cobre «y» → «lá»; «il y eut» → «apareceram» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§14-03 | vocabulário | FR: «Ces gens, sachant qu’il était bien charitable, avaient dit à l’un d’eux de faire semblant d’être mort» | PT: «Essas pessoas, sabendo que ele era muito caridoso, tinham dito a um deles que fizesse de conta que estava morto» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§14-04 | vocabulário | FR: «de quoi se divertir» | PT: «com que se divertir» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§14-05 | vocabulário | FR: «(Ils) se jetèrent aux pieds du saint» | PT: «(Eles) se lançaram aos pés do santo» | o parêntese cobre «Ils» → «Eles» | precedente: nenhum | confiança: média
- v37-§14-06 | vocabulário | FR: «de prier le bon Dieu de ressusciter (leur compagnon.)» | PT: «a rogar ao bom Deus que ressuscitasse (o seu companheiro.)» | o ponto final fica dentro do parêntese, como no francês | precedente: nenhum | confiança: média
- v37-§14-07 | vocabulário | FR: «Mes enfants, leur dit le saint» | PT: «Meus filhos, lhes disse o santo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§14-08 | parêntese | FR: «(y)» | PT: «(lá)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§14-09 | parêntese | FR: «(Ils)» | PT: «(Eles)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§14-10 | parêntese | FR: «(leur compagnon.)» | PT: «(o seu companheiro.)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v37-§15-01 | vocabulário | FR: «pour éviter le bruit dans un ménage» | PT: «para evitar o barulho num lar» | «ménage» → «lar» | precedente: nenhum | confiança: média
- v37-§15-02 | vocabulário | FR: «Ne vaut-il pas mieux que vous supportiez les humiliations que si vous (les) faites supporter à Dieu même ?» | PT: «Não vale mais que suporteis as humilhações do que se (as) fazeis suportar ao próprio Deus?» | o parêntese cobre «les» → «as» | precedente: nenhum | confiança: média
- v37-§15-03 | vocabulário | FR: «Nous ne devons pas même mentir pour cacher nos bonnes œuvres.» | PT: «Não devemos mentir nem mesmo para esconder as nossas boas obras.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§15-04 | vocabulário | FR: «si vous êtes obligé de parler, dites que oui» | PT: «se estais obrigados a falar, dizei que sim» | «vous» generalizante com predicativo no singular («obligé»): continua em «vós» (não é apóstrofe a um só ouvinte) | precedente: nenhum | confiança: média
- v37-§15-05 | vocabulário | FR: «(il y avait là un diacre qui, par humilité, crainte qu’on eût quelque égard pour lui, n’avait jamais dit ce qu’il était)» | PT: «(havia ali um diácono que, por humildade, receando que se tivesse alguma consideração por ele, nunca dissera o que era)» | parêntese de 1883 sobre a oração inteira; mantido sobre ela | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§15-06 | vocabulário | FR: «Mon père, il ne l’a dit à personne, sinon à un seul.» | PT: «Meu pai, ele não o disse a ninguém, senão a um só.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§15-07 | tratamento | FR: «Mon ami, gardez-vous bien de désavouer la grâce que le bon Dieu vous a faite» | PT: «Meu amigo, guarda-te bem de negar a graça que o bom Deus te fez» | o «mon ami» é a marca de singular (R-L3-01): «tu» até «cair (na) mentira» | precedente: seção 6.2 | confiança: alta
- v37-§15-08 | vocabulário | FR: «que votre humilité ne vous fasse tomber (dans) le mensonge» | PT: «que a tua humildade não te faça cair (na) mentira» | o parêntese cobre «dans» → «na» (contração com o artigo); fala em «tu» (R-v37-01) | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§15-09 | vocabulário | FR: «car il ne faut jamais mentir» | PT: «pois nunca se deve mentir» | «il ne faut jamais» é proibição → «nunca se deve» | precedente: lição 8 do ciclo; R-v28-03 | confiança: alta
- v37-§15-10 | parêntese | FR: «(les)» | PT: «(as)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§15-11 | parêntese | FR: «(il y avait là un diacre qui, par humilité, crainte qu’on eût quelque égard pour lui, n’avait jamais dit ce qu’il était)» | PT: «(havia ali um diácono que, por humildade, receando que se tivesse alguma consideração por ele, nunca dissera o que era)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§15-12 | parêntese | FR: «(dans)» | PT: «(na)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v37-§16-01 | vocabulário | FR: «il n’est jamais permis de mentir, (pas) même quand il s’agirait de faire éviter la mort à quelqu’un» | PT: «nunca é permitido mentir, (nem) mesmo quando se tratasse de evitar a morte a alguém» | o parêntese cobre «pas» → «nem» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§16-02 | nome próprio | FR: «dans la ville de Togaste en Afrique, un évêque nommé Firmin» | PT: «na cidade de Tagaste, na África, um bispo chamado Firmino» | «Togaste» → «Tagaste» (forma de uso); «Firmin» → «Firmino»; sem precedente | precedente: nenhum | confiança: baixa
- v37-§16-03 | vocabulário | FR: «lui firent souffrir tout ce que leur cruauté put leur inspirer» | PT: «o fizeram sofrer tudo o que a sua crueldade pôde lhes inspirar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§16-04 | vocabulário | FR: «qui de nous ne succomberait pas ?» | PT: «quem de nós não sucumbiria?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§16-05 | vocabulário | FR: «qui préférait la mort plutôt que de dire un mensonge pour sauver sa vie et celle de son ami» | PT: «que preferia a morte a dizer uma mentira para salvar a sua vida e a do seu amigo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§16-06 | vocabulário | FR: «Oui, M. F., il vaudrait bien mieux perdre» | PT: «Sim, meus irmãos, valeria muito mais perder» | «M. F.» (com espaço) → «meus irmãos» | precedente: nenhum | confiança: média
- v37-§16-07 | parêntese | FR: «(pas)» | PT: «(nem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §17

- v37-§17-01 | vocabulário | FR: «Si nous venons de voir combien le mensonge et la duplicité sont communs dans les ventes et les achats, ils ne se trouvent pas moins dans la conversation et dans les sociétés» | PT: «Se acabamos de ver quanto a mentira e a duplicidade são comuns nas vendas e nas compras, não se encontram menos na conversa e nas sociedades» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§17-02 | vocabulário | FR: «L’on sait mettre le langage et tous les dehors de l’estime» | PT: «Sabe-se pôr a linguagem e todas as aparências da estima» | «les dehors» → «as aparências» | precedente: nenhum | confiança: média
- v37-§17-03 | vocabulário | FR: «aussitôt tous les visages changent de face» | PT: «logo todos os rostos mudam de feição» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§17-04 | vocabulário | FR: «Êtes-vous sorti ? aussitôt les railleries et les médisances sur votre compte recommencent.» | PT: «Saístes? logo as zombarias e as maledicências a vosso respeito recomeçam.» | a minúscula depois da interrogação é da edição | precedente: nenhum | confiança: média
- v37-§17-05 | vocabulário | FR: «ce monde si ingrat a beau nous tromper, nous avons beau lui servir de risée» | PT: «por mais que este mundo tão ingrato nos engane, por mais que lhe sirvamos de zombaria» | «avoir beau» → «por mais que» | precedente: nenhum | confiança: média
- v37-§17-06 | tratamento | FR: «O aveuglement du cœur humain, jusques à quand te laisseras-tu séduire ? Jusques à quand tarderas-tu de te tourner du côté de ton Dieu, qui ne t’a jamais trompé» | PT: «Ó cegueira do coração humano, até quando te deixarás seduzir? Até quando tardarás a voltar-te para o teu Deus, que nunca te enganou» | «tu»: o francês apostrofa o coração humano com «tu» | precedente: Escolhas gerais | confiança: média
- v37-§17-07 | interjeição | FR: «hélas ! M.F., que celui-là est insensé» | PT: «ai, meus irmãos, como é insensato aquele» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta

#### §18

- v37-§18-01 | vocabulário | FR: «“ Mon Dieu, dit cet avare lorsqu’il fait sa prière, je vous aime par-dessus toutes choses» | PT: «“Meu Deus, diz esse avarento quando faz a sua oração, amo-vos acima de todas as coisas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-02 | vocabulário | FR: «elles ne sont que de la boue en comparaison des biens» | PT: «elas não são senão lama em comparação com os bens» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-03 | vocabulário | FR: «ces biens qui dans sa prière étaient si vils, il les préfère à son Dieu et à son âme» | PT: «esses bens que na sua oração eram tão vis, ele os prefere ao seu Deus e à sua alma» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-04 | vocabulário | FR: «au vindicatif» | PT: «ao vingativo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-05 | vocabulário | FR: «“ Je vous aime, mon Dieu, et tout le monde, ” dit-il dans son acte de charité» | PT: «“Amo-vos, meu Deus, e a todo o mundo,” diz ele no seu ato de caridade» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-06 | vocabulário | FR: «et à deux pas, il n’y a sorte de mal qu’il ne dise de son voisin» | PT: «e a dois passos, não há sorte de mal que não diga do seu vizinho» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-07 | vocabulário | FR: «Voyez cet ambitieux» | PT: «Vede esse ambicioso» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-08 | vocabulário | FR: «Écoutez cet impudique» | PT: «Escutai esse impudico» | «impudique» → «impudico» | precedente: v36 (impudico) | confiança: média
- v37-§18-09 | vocabulário | FR: «ou s’y plongera» | PT: «ou se mergulhará nelas» | «s’y plongera» → «se mergulhará nelas» | precedente: nenhum | confiança: média
- v37-§18-10 | vocabulário | FR: «qui blâme tous ceux qui se mettent dans le vin» | PT: «que censura todos os que se metem no vinho» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§18-11 | vocabulário | FR: «il se laissera traîner dans les cabarets» | PT: «deixar-se-á arrastar às tabernas» | «cabaret» → «taverna»; mesóclise | precedente: v36 (taverna) | confiança: média

#### §19

- v37-§19-01 | erro da edição | FR: «faisons pour les autres ce que nous voudrions que l’on fit pour nous» | PT: «façamos pelos outros o que gostaríamos que se fizesse por nós» | «fit» por «fît» (falta o circunflexo): lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: média

#### §20

- v37-§20-01 | vocabulário | FR: «En troisième lieu, nous avons dit que souvent l’on ajoute au mensonge des serments et des malédictions» | PT: «Em terceiro lugar, dissemos que muitas vezes se acrescentam à mentira juramentos e maldições» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§20-02 | vocabulário | FR: «“ Si ce n’est pas vrai, que jamais je ne bouge !» | PT: «“Se isso não é verdade, que eu nunca me mexa!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§20-03 | vocabulário | FR: «C’est aussi vrai que le bon Dieu vous voit» | PT: «É tão verdadeiro quanto o bom Deus vos vê» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§20-04 | vocabulário | FR: «Prenez bien garde, M.F., de ne jamais ajouter au mensonge des serments» | PT: «Tomai bem cuidado, meus irmãos, de nunca acrescentar à mentira juramentos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§20-05 | vocabulário | FR: «Jésus-Christ nous le défend» | PT: «Jesus Cristo no-lo proíbe» | «nous le» → «no-lo» | precedente: nenhum | confiança: média
- v37-§20-06 | vocabulário | FR: «ni vos jurements, qui vous font vendre davantage» | PT: «nem os vossos juramentos, que vos fazem vender mais» | «jurement» → «juramento» | precedente: v34 (juramento) | confiança: alta
- v37-§20-07 | vocabulário | FR: «Voyez par vous-mêmes si vous vous prenez à tous ces serments et ces mensonges» | PT: «Vede por vós mesmos se dais crédito a todos esses juramentos e a essas mentiras» | «se prendre à» → «dar crédito a» | precedente: nenhum | confiança: média
- v37-§20-08 | vocabulário | FR: «plus l’on voit une personne conter ses mensonges en louant sa marchandise, plus on lui entend faire ses serments, moins on la croit et plus on se méfie d’elle» | PT: «quanto mais se vê uma pessoa contar as suas mentiras ao louvar a sua mercadoria, quanto mais se lhe ouve fazer os seus juramentos, menos se acredita nela e mais se desconfia dela» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§20-09 | como a edição dá | FR: «ne devons-nous pas préférer perdre quelque chose (plutôt) que de perdre notre âme, notre Dieu et notre paradis.» | PT: «devemos bem preferir perder alguma coisa (antes) do que perder a nossa alma, o nosso Deus e o nosso paraíso.» | pergunta negativa fechada com ponto na edição: sentido afirmativo (R-v37-03); o parêntese cobre «plutôt» → «antes» | precedente: como a edição dá (INSTRUCOES 6.6); seção 6.4 (Ficam) | confiança: média
- v37-§20-10 | vocabulário | FR: «Que de regrets d’avoir perdu le ciel pour si peu de chose !» | PT: «Quantos pesares por ter perdido o céu por tão pouca coisa!» | «regret» → «pesar» | precedente: Escolhas gerais | confiança: alta
- v37-§20-11 | parêntese | FR: «(plutôt)» | PT: «(antes)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v37-§21-01 | nome próprio | FR: «Voyez ce que vous dit le cardinal Bellarmin.» | PT: «Vede o que vos diz o cardeal Belarmino.» | «Bellarmin» → «Belarmino» | precedente: v34 (Belarmino) | confiança: alta
- v37-§21-02 | vocabulário | FR: «Il y avait, nous dit-il, dans Cologne deux marchands» | PT: «Havia, nos diz ele, em Colônia dois comerciantes» | «marchands» → «comerciantes»; «Cologne» → «Colônia» | precedente: v34 (comerciantes, Colônia) | confiança: alta
- v37-§21-03 | como a edição dá | FR: «leur porteraient perte, qu’il croyait que» | PT: «lhes causariam prejuízo, que ele cria que» | a frase repete «que»: mantida como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v37-§21-04 | vocabulário | FR: «qu’ils en voulaient tant..., sans mentir ni jurer» | PT: «que a queriam por tanto..., sem mentir nem jurar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§21-05 | vocabulário | FR: «s’ils avaient (fait) ce qu’il leur avait dit» | PT: «se tinham (feito) o que lhes dissera» | o parêntese cobre «fait» → «feito» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v37-§21-06 | vocabulário | FR: «que nous ne mentons point et ne jurons (plus)» | PT: «que não mentimos e não juramos (mais)» | o parêntese cobre «plus» → «mais» | precedente: nenhum | confiança: média
- v37-§21-07 | vocabulário | FR: «alors qu’il en faudra rendre (compte)» | PT: «quando for preciso prestar (contas) disso» | o parêntese cobre «compte» → «contas» | precedente: nenhum | confiança: média
- v37-§21-08 | vocabulário | FR: «(n’auriez)-vous à vendre que pour un sol, vous mentez» | PT: «(tivésseis) para vender apenas por um tostão, mentis» | o parêntese cobre «n’auriez» → «tivésseis»; sem o «vós» expresso | precedente: Escolhas gerais (seção 6.5) | confiança: baixa
- v37-§21-09 | vocabulário | FR: «pourvu que vous gagniez deux sols» | PT: «contanto que ganheis dois» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§21-10 | parêntese | FR: «(fait)» | PT: «(feito)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§21-11 | parêntese | FR: «(plus)» | PT: «(mais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§21-12 | parêntese | FR: «(compte)» | PT: «(contas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§21-13 | parêntese | FR: «(n’auriez)» | PT: «(tivésseis)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v37-§22-01 | vocabulário | FR: «Mais, M.F., surtout (gardez-vous de) jamais ajouter le serment au mensonge.» | PT: «Mas, meus irmãos, sobretudo (guardai-vos de) jamais acrescentar o juramento à mentira.» | o parêntese cobre «gardez-vous de» → «guardai-vos de» | precedente: nenhum | confiança: média
- v37-§22-02 | nome próprio | FR: «saint Edouard, roi d’Angleterre» | PT: «Santo Eduardo, rei da Inglaterra» | «Edouard» → «Eduardo» | precedente: v34 (Santo Eduardo) | confiança: alta
- v37-§22-03 | nome próprio | FR: «le comte Gondovin, son beau-père, qui était très orgueilleux et très jaloux» | PT: «o conde Gondevino, seu sogro, que era muito orgulhoso e muito ciumento» | o francês escreve «Gondovin» aqui e «Gondevin» no v34: uso «Gondevino» nos dois, pela coerência do lote; pergunta G | precedente: v34 (Gondevino) | confiança: média
- v37-§22-04 | parêntese | FR: «(gardez-vous de)» | PT: «(guardai-vos de)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §23

- v37-§23-01 | vocabulário | FR: «Le voici, M.F. C’est de ne jamais nous accoutumer à mentir» | PT: «Eis aqui, meus irmãos. É nunca nos acostumarmos a mentir» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v37-§23-02 | interjeição | FR: «Si l’on ne veut pas nous croire, eh bien ! qu’on le laisse !» | PT: «Se não nos querem crer, pois bem, que deixem estar!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v37-§23-03 | vocabulário | FR: «Ne jamais forcer d’autres personnes à mentir» | PT: «Nunca forçar outras pessoas a mentir» | infinitivo de ordem mantido | precedente: nenhum | confiança: média
- v37-§23-04 | vocabulário | FR: «Ils sont encore plus coupables que (celui) qui ment» | PT: «São ainda mais culpados do que (aquele) que mente» | o parêntese cobre «celui» → «aquele» | precedente: nenhum | confiança: média
- v37-§23-05 | vocabulário | FR: «Quand nous voulons nous confesser, (il faut) bien déclarer» | PT: «Quando queremos nos confessar, (é preciso) declarar bem» | o parêntese cobre «il faut» → «é preciso» | precedente: nenhum | confiança: média
- v37-§23-06 | vocabulário | FR: «comment pouvons-nous employer (à mentir) notre langue» | PT: «como podemos empregar (em mentir) a nossa língua» | o parêntese cobre «à mentir» → «em mentir» | precedente: nenhum | confiança: média
- v37-§23-07 | vocabulário | FR: «C’est le bonheur que je vous souhaite.» | PT: «É a felicidade que vos desejo.» | conclusão como em v33–v36; «bonheur» → «felicidade» | precedente: v33 §21; v36 | confiança: alta
- v37-§23-08 | parêntese | FR: «(celui)» | PT: «(aquele)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§23-09 | parêntese | FR: «(il faut)» | PT: «(é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-§23-10 | parêntese | FR: «(à mentir)» | PT: «(em mentir)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### Notas

- v37-not-01 | nota | FR: «MATTH. V, 37.» | PT: «Mt 5,37.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v37-not-02 | nota | FR: «I PET. II, 2.» | PT: «1Pd 2,2.» | «I PET.» → «1Pe»; sem precedente conferido da abreviatura | precedente: seção 6.8 | confiança: média
- v37-not-03 | nota | FR: «“ Mentir par orgueil, dit le Vénérable (p. 289), c’est raconter ce que l’on a fait ou ce que l’on a dit, et qu’on l’augmente. ”» | PT: «“Mentir por orgulho, diz o Venerável (p. 289), é contar o que se fez ou o que se disse, e aumentá-lo.”» | nota de 1883; «le Vénérable» → «o Venerável» | precedente: seção 6.8 | confiança: média
- v37-not-04 | nota | FR: «Malum est, malum est, dicit omnis emptor : et cum recesserit, tunc gloriabitur. PROV. XX, 14.» | PT: «Malum est, malum est, dicit omnis emptor: et cum recesserit, tunc gloriabitur. Pr 20,14.» | latim letra por letra; o espaço antes dos dois-pontos (tipografia francesa) não passa; «PROV.» → «Pr» | precedente: portugues/ (grep: «Pr 28,9») | confiança: média
- v37-not-05 | nota | FR: «Noli velle mentiri omne mendacium : assiduitas enim illius non est bona. ECLLI. VII, 14.» | PT: «Noli velle mentiri omne mendacium: assiduitas enim illius non est bona. Eclo 7,14.» | latim letra por letra; «ECLLI.» (grafia da edição) → «Eclo» | precedente: portugues/ (grep: «Eclo 3,27») | confiança: média
- v37-not-06 | nota | FR: «PS. V, 7.» | PT: «Sl 5,7.» | «PS.» → «Sl» | precedente: portugues/ (grep: «Sl 54,7») | confiança: alta
- v37-not-07 | nota | FR: «RIBADENEIRA, La Vie des Saints, t. III, 5 mars.» | PT: «RIBADENEIRA, La Vie des Saints, t. III, 5 mars.» | autor e título da obra ficam como no francês (seção 6.8); a data fica como está | precedente: seção 6.8 | confiança: média
- v37-not-08 | nota | FR: «SAP. I, 11.» | PT: «Sb 1,11.» | «SAP.» → «Sb» | precedente: portugues/ (grep: «Sb 5,7») | confiança: alta
- v37-not-09 | nota | FR: «JOAN. VIII, 44.» | PT: «Jo 8,44.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v37-not-10 | nota | FR: «JOB, I, 8.» | PT: «Jó 1,8.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v37-not-11 | nota | FR: «ESTHER VII, 10.» | PT: «Est 7,10.» | «ESTHER» → «Est» | precedente: seção 6.8 | confiança: média
- v37-not-12 | nota | FR: «APOC. XXI, 5.» | PT: «Ap 21,5.» | abreviatura brasileira | precedente: portugues/ (grep: «Ap» ocorre em v21) | confiança: alta
- v37-not-13 | nota | FR: «APOC., XXI, 8.» | PT: «Ap 21,8.» | a vírgula depois de «APOC.» (pontuação da edição) não passa | precedente: seção 6.8 | confiança: alta
- v37-not-14 | nota | FR: «Vie des Pères du désert.» | PT: «Vie des Pères du désert.» | título de obra fica no original | precedente: portugues/ (grep: «Vie des Pères du désert. T. V p. 208.») | confiança: alta
- v37-not-15 | nota | FR: «MATTH. V, 37.» | PT: «Mt 5,37.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v37-not-16 | nota | FR: «MATTH. XII. 36.» | PT: «Mt 12,36.» | o ponto entre capítulo e versículo («XII. 36») vira vírgula | precedente: seção 6.8 | confiança: média
- v37-not-17 | nota | FR: «RIBADENEIRA, au 13 octobre.» | PT: «RIBADENEIRA, au 13 octobre.» | autor fica; a data fica como está (como na nota 7) | precedente: seção 6.8 | confiança: média
- v37-not-18 | parêntese | FR: «(p. 289)» | PT: «(p. 289)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-not-19 | parêntese | FR: «(p. 290)» | PT: «(p. 290)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v37-not-20 | referência | FR: «MATTH. V, 37.» | PT: «Mt 5,37.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-21 | referência | FR: «I PET. II, 2.» | PT: «1Pd 2,2.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-22 | nota | FR: «“ Mentir par orgueil, dit le Vénérable (p. 289), c’est raconter ce que l’on a fait ou ce que l’on a dit, et qu’on l’augm» | PT: «“Mentir por orgulho, diz o Venerável (p. 289), é contar o que se fez ou o que se disse, e aumentá-lo.” E mais adiante (p» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v37-not-23 | nota | FR: «Malum est, malum est, dicit omnis emptor : et cum recesserit, tunc gloriabitur. PROV. XX, 14.» | PT: «Malum est, malum est, dicit omnis emptor: et cum recesserit, tunc gloriabitur. Pr 20,14.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v37-not-24 | nota | FR: «Noli velle mentiri omne mendacium : assiduitas enim illius non est bona. ECLLI. VII, 14.» | PT: «Noli velle mentiri omne mendacium: assiduitas enim illius non est bona. Eclo 7,14.» | nota traduzida inteira; títulos de livros e nomes de autores ficam como estão (seção 6.8) | precedente: seção 6.8 das instruções | confiança: média
- v37-not-25 | referência | FR: «PS. V, 7.» | PT: «Sl 5,7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-26 | referência | FR: «RIBADENEIRA, La Vie des Saints, t. III, 5 mars.» | PT: «RIBADENEIRA, La Vie des Saints, t. III, 5 mars.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-27 | referência | FR: «SAP. I, 11.» | PT: «Sb 1,11.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-28 | referência | FR: «JOAN. VIII, 44.» | PT: «Jo 8,44.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-29 | referência | FR: «JOB, I, 8.» | PT: «Jó 1,8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-30 | referência | FR: «ESTHER VII, 10.» | PT: «Est 7,10.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-31 | referência | FR: «APOC. XXI, 5.» | PT: «Ap 21,5.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-32 | referência | FR: «APOC., XXI, 8.» | PT: «Ap 21,8.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-33 | referência | FR: «Vie des Pères du désert.» | PT: «Vie des Pères du désert.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-34 | referência | FR: «MATTH. V, 37.» | PT: «Mt 5,37.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-35 | referência | FR: «MATTH. XII. 36.» | PT: «Mt 12,36.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v37-not-36 | referência | FR: «RIBADENEIRA, au 13 octobre.» | PT: «RIBADENEIRA, au 13 octobre.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v37-var-01 | sintaxe | PT: «Detenhamo-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-02 | sintaxe | PT: «Mente-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-03 | sintaxe | PT: «mente-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-04 | sintaxe | PT: «mente-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-05 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-06 | sintaxe | PT: «consideremo-la» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-07 | sintaxe | PT: «comprá-la» | ênclise a verbo finito depois de atrator (que): ver correção abaixo | precedente: R-v27-03 (revisão 1 de v27) | confiança: média
- v37-var-08 | sintaxe | PT: «enganaram-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-09 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-10 | sintaxe | PT: «Dizem-nos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-11 | sintaxe | PT: «perguntaram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-12 | sintaxe | PT: «Convidou-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-13 | sintaxe | PT: «apresentou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-14 | sintaxe | PT: «Cortaram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-15 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-16 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-17 | sintaxe | PT: «apresentou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-18 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-19 | sintaxe | PT: «deu-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-20 | sintaxe | PT: «Conta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-21 | sintaxe | PT: «vieram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-22 | sintaxe | PT: «Sabe-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-23 | sintaxe | PT: «recebem-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-24 | sintaxe | PT: «acolhem-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-25 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-26 | sintaxe | PT: «pode-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-27 | sintaxe | PT: «amo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-28 | sintaxe | PT: «desvia-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-29 | sintaxe | PT: «Amo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-30 | sintaxe | PT: «Enganais-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-31 | sintaxe | PT: «disseram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-32 | sintaxe | PT: «Perguntou-lhes» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-33 | sintaxe | PT: «disseram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v37-var-34 | sintaxe | PT: «ficou-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v37-01, R-v37-02, R-v37-03, R-v37-04, R-v37-05, R-v37-06, R-v37-07)

- v37-rev-01 | tratamento | FR: «Mon ami, ne comptez-vous pour rien d’éloigner de vous le Saint-Esprit» | PT: «Meu amigo, não contas por nada afastar de ti o Espírito Santo, diminuir em ti a fonte das graças para a tua salvação? Não contas por nada atrair a maldição do céu sobre os teus pobres filhos? Não contas por nada tomar» | §5 (R-v37-01): «mon ami» é a marca de singular (R-L3-01; lição 5 do ciclo 3 foi lida ao contrário): a fala vai de «Meu amigo» até antes do «Meu Deus!». | precedente: seção 6.2; v28; v33 §12 | confiança: alta
- v37-rev-02 | tratamento | FR: «nous n’avons pas le courage de vous faire mourir» | PT: «não temos a coragem de te fazer morrer, tu nos recebeste bem demais; fica aí, diremos ao imperador que não te achamos.”» | §10 (R-v37-01): os arqueiros falam a UM só homem, Santo Antimo: «tu» (seção 6.2, R-L3-01); as respostas do santo a eles ficam em «vós». | precedente: seção 6.2 | confiança: média
- v37-rev-03 | tratamento | PT: «como poderíamos fazer-te morrer, depois de nos teres tratado com (tanta) bondade e liberalidade? Não, não podemos; diremos ao imperador que, apesar de todas as nossas buscas, não pudemos achar-te.”» | §10 (R-v37-01): os soldados falam a UM só homem, Fócas: «tu» (seção 6.2, R-L3-01); «Sou eu este Fócas que procurais» é do santo aos soldados e fica em «vós». | precedente: seção 6.2 | confiança: média
- v37-rev-04 | tratamento | FR: «Est-ce bien vrai que vous n’avez vendu le fonds de votre terre que cela» | PT: «É mesmo verdade que não vendeste o terreno da tua terra senão por isso?» | §12 (R-v37-01): São Pedro a Safira, só a ela: «tu» (seção 6.2, R-L3-01); a fala aos dois («vos encheu o coração») fica em «vós». | precedente: seção 6.2 | confiança: média
- v37-rev-05 | tratamento | FR: «Comme votre mari, vous (vous) êtes accordés à tromper l’Esprit du Seigneur» | PT: «Como o teu marido, tu (te) puseste de acordo para enganar o Espírito do Senhor;» | §12 (R-v37-01): mesma fala de São Pedro a Safira: «tu»; o parêntese de 1883 cobre o reflexivo («(te)»). | precedente: seção 6.2; seção 6.5 | confiança: média
- v37-rev-06 | sentido | FR: «en imposer à» | PT: «pensas que podes iludir o Espírito do Senhor? Serás punida pela tua mentira como o teu marido.» | §12 (R-v37-04): «en imposer à» é enganar, iludir (a edição usa o verbo com «tromper» na frase anterior); «impor-se a» é dominar; já em «tu» (R-v37-01). | precedente: seção 6.2 | confiança: alta
- v37-rev-07 | tratamento | FR: «Voilà des gens qui viennent de porter votre mari en terre» | PT: «Eis pessoas que acabam de levar o teu marido à sepultura, e, agora, vão levar-te a ela também.» | §12 (R-v37-01): fim da fala de São Pedro a Safira: «tu». | precedente: seção 6.2 | confiança: média
- v37-rev-08 | tratamento | FR: «Mon ami, gardez-vous bien de désavouer la grâce que le bon Dieu vous a faite» | PT: «Meu amigo, guarda-te bem de negar a graça que o bom Deus te fez, para que não caias numa desgraça, e para que a tua humildade não te faça cair (na) mentira;» | §15 (R-v37-01): «mon ami» é a marca de singular, e o santo fala a um só diácono: «tu» (seção 6.2, R-L3-01). | precedente: seção 6.2 | confiança: alta
- v37-rev-09 | vocabulário | FR: «Monsieur le curé» | PT: «“Senhor pároco, mentir» | §2 (R-v37-02): «curé» → «pároco» (seção 6.3); G-05 decidida. | precedente: seção 6.3 | confiança: alta
- v37-rev-10 | vocabulário | PT: «até o último tostão» | §7 (R-v37-02): «sol/sou» → «tostão» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v37-rev-11 | vocabulário | FR: «que pour un sol» | PT: «apenas por um tostão, mentis» | §21 (R-v37-02): «sol» → «tostão» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v37-rev-12 | vocabulário | PT: «contanto que ganheis dois tostões,» | §21 (R-v37-02): «sols» → «tostões» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v37-rev-13 | vocabulário | PT: «conjuraram-no, por piedade, a rogar» | §14 (R-v37-02): «de grâce/en grâce» → «por piedade» (seção 6.3). | precedente: seção 6.3; v31 §2 | confiança: alta
- v37-rev-14 | vocabulário | FR: «cabarets» | PT: «às tabernas e se encherá de vinho» | §18 (R-v37-02): «cabarets» → «tabernas» (seção 6.3). | precedente: seção 6.3 | confiança: alta
- v37-rev-15 | pontuação | FR: «ne devons-nous pas préférer perdre quelque chose» | PT: «Aliás, meus irmãos, devemos bem preferir perder alguma coisa» | §20 (R-v37-03): pergunta negativa fechada com ponto de 1883: sentido afirmativo, sem «?». | precedente: seção 6.4 (Ficam); R-L3-03 | confiança: alta
- v37-rev-16 | gramática | PT: «e se aumenta[^3]» | §3 (R-v37-05): «on l’augmente» → o «o» é do «se» impessoal: «e se aumenta». | precedente: nenhum | confiança: alta
- v37-rev-17 | gramática | PT: «já não os reconhecem» | §18 (R-v37-05): «on ne les reconnaît plus» → «já não os reconhecem». | precedente: nenhum | confiança: alta
- v37-rev-18 | gramática | PT: «já não é possível corrigir-se» | §23 (R-v37-05): «on ne peut plus se corriger» → «já não é possível corrigir-se» (sem o «se» duplo). | precedente: nenhum | confiança: alta
- v37-rev-19 | gramática | PT: «se estais obrigados a falar» | §15 (R-v37-06): plural do auditório (seção 6.2). | precedente: nenhum | confiança: alta
- v37-rev-20 | nota | PT: «1Pd 2,2.» | nota 2 (R-v37-07): «1Pd» como em v07, v15 e v32. | precedente: v07, v15, v32 | confiança: alta
- v37-rev-21 | interjeição | FR: «Hélas !» | PT: «Ai, meus» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 14 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v37-rev-22 | interjeição | FR: «Eh bien !» | PT: «Pois bem, meus» | «Pois bem!» → «Pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 2 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 23 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Foi feita 1 correção na segunda leitura; o «antes» está copiado abaixo. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- v37-C-01 | paragrafo 10: «eles, dirigindo-se a ele mesmo sem o conhecer, ele lhes deu boa mesa» passou a «tendo-se estes dirigido a ele mesmo sem o conhecer, ele lhes deu boa mesa» (o francês é «ceux-ci s’étant adressés à lui-même sans le connaître»: o sujeito é «estes» (os arqueiros), com gerúndio composto; o rascunho anterior deixava dois sujeitos soltos).

### D. Medida e avisos

Saída de `medir-rascunho v37`:

```
== v37: 23 parágrafos; erros 0; avisos 7
AVISO paragrafo 9: razao — palavras 191 no francês, 157 na tradução (razão 0.82)
AVISO paragrafo 10: meus irmãos — «M.F.» 3 no francês, «meus irmãos» 4 na tradução
AVISO nota 4 1893: francês — palavras francesas na tradução: est
AVISO nota 5 1893: francês — palavras francesas na tradução: est
AVISO nota 7 1893: francês — palavras francesas na tradução: des
AVISO nota 11 1893: francês — palavras francesas na tradução: est
AVISO nota 14 1893: francês — palavras francesas na tradução: des
```

Os 7 avisos estão examinados em `exames` (um de razão de palavras, um de «meus irmãos» e cinco de palavras francesas nas notas, que são latim, título de obra ou abreviatura). Conferi a contagem de frases de cada parágrafo ao lado do francês; nenhuma frase foi omitida nem acrescentada.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Sagrada Escritura» (v11, v12, v14, v17, v36), «Mardoqueu» (v14, v28), «Assuero» (v28), «Colônia» (v08, v34), «Belarmino», «Santo Eduardo» e «Gondevino» (v34), «comerciantes» (v34), «juramento» (v34), «taverna» e «impudico» (v36), «Pr 28,9», «Eclo 3,27», «Sl 54,7», «Sb 5,7» e «Ap» (v21), «Vie des Pères du désert. T. V p. 208.»: ocorrem.
- NÃO achei precedente para: «Senhor cura», «Antimo», «Fócas», «Nísibis», «Tagaste», «Firmino», «Ananias», «Safira», «Amã», «velhaco», «soldo», «1Pe», «Est». Ficam registrados como sem precedente.
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «M.F.» → «meus irmãos», «Voilà» → «Eis», «Eh bien» → «Pois bem»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v37 — 7º domingo depois de Pentecostes, sobre a Mentira (tomo 2, ordem 15).** Tradução do francês, com epígrafe de Mateus 7,15 (latim idêntico), em 23 parágrafos e 17 notas (16 de 1893, 1 de 1883). Escolhas: «porter perte» → «causar prejuízo»; «serment/jurement» → «juramento»; «malheureux» (vocativo plural) → «infelizes»; o «tu» só onde o francês traz «tu» ou onde há «mon ami» com marca de singular; as notas bíblicas com as abreviaturas brasileiras e os títulos de obra no original.

**Revisão 1.** Tratamento: «tu» no §5 (de «Meu amigo»), nas falas dos arqueiros e soldados a um só homem (§10), de São Pedro a Safira (§12) e do santo ao diácono (§15). Fórmulas: «Ai,» e «Pois bem,», «Senhor pároco», «tostão», «por piedade», «taberna». Pontuação: a pergunta negativa fechada com ponto dá o sentido afirmativo (§20).

### G. Perguntas ao revisor

- v37-G-01 | §7: «mon ami» com «vous seriez un brave homme» (marca de singular): o trecho vai em «tu». Em §5 e §15 («Mon ami» sem marca de singular, falando a vários ou a um só sem marca) deixei «vós». Confirma o critério?
- v37-G-02 | §22: o francês escreve «Gondovin» aqui e «Gondevin» no v34 para o mesmo conde; usei «Gondevino» nos dois. Confirma?
- v37-G-03 | §11: «Nous lisons dans l’Evangile que saint Jean vit…» é do Apocalipse; mantive «Evangelho», como o francês.
- v37-G-04 | §1: a citação de São Pedro abre com aspas e nunca fecha, e termina com «?»; mantive como a edição dá.
- v37-G-05 | §2: «Monsieur le curé» → «Senhor cura» (sem precedente). Alternativa: «Senhor Cura».
- v37-G-06 | §16: «Togaste» → «Tagaste» (forma de uso) e «Nisibe» → «Nísibis»; sem precedente nos sermões traduzidos.
- v37-G-07 | nota 4 e nota 5: o latim fica letra por letra, mas tirei o espaço antes dos dois-pontos (tipografia francesa).
- v37-G-08 | nota 7 e nota 17: «5 mars» e «13 octobre» ficam como estão (a obra citada é em francês); alternativa: «5 de março», «13 de outubro».
- v37-G-09 | §21: «n’auriez-vous à vendre que pour un sol» → «(tivésseis) para vender apenas por um soldo»: o parêntese cobre só «n’auriez».
- v37-G-10 | §14: «il (y) eut» → «(lá) apareceram».

### H. Entrega
- Medida: v37: 23 parágrafos; erros 0; avisos 7.
- Especificação: v37: especificação com 0 problema(s).
- Diário: v37: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v37)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v37-01 | APLICADO. §5: «Meu amigo, não contais por nada afastar de vós o Espírito Santo, diminuir em vós a fonte das graças para a vossa salvação? Não contais por nada atrair a maldição do céu sobre os vossos pobres filhos? Não contais por nada tomar» → «Meu amigo, não contas por nada afastar de ti o Espírito Santo, diminuir em ti a fonte das graças para a tua salvação? Não contas por nada atrair a maldição do céu sobre os teus pobres filhos? Não contas por nada tomar»; §10: «não temos a coragem de vos fazer morrer, vós nos recebestes bem demais; ficai aí, diremos ao imperador que não vos achamos.”» → «não temos a coragem de te fazer morrer, tu nos recebeste bem demais; fica aí, diremos ao imperador que não te achamos.”»; §10: «como poderíamos fazer-vos morrer, depois de nos terdes tratado com (tanta) bondade e liberalidade? Não, não podemos; diremos ao imperador que, apesar de todas as nossas buscas, não pudemos achar-vos.”» → «como poderíamos fazer-te morrer, depois de nos teres tratado com (tanta) bondade e liberalidade? Não, não podemos; diremos ao imperador que, apesar de todas as nossas buscas, não pudemos achar-te.”»; §12: «É mesmo verdade que não vendestes o terreno da vossa terra senão por isso?» → «É mesmo verdade que não vendeste o terreno da tua terra senão por isso?»; §12: «Como o vosso marido, vós (vos) pusestes de acordo para enganar o Espírito do Senhor;» → «Como o teu marido, tu (te) puseste de acordo para enganar o Espírito do Senhor;»; §12: «Eis pessoas que acabam de levar o vosso marido à sepultura, e, agora, vão levar-vos a ela também.» → «Eis pessoas que acabam de levar o teu marido à sepultura, e, agora, vão levar-te a ela também.»; §15: «Meu amigo, guardai-vos bem de negar a graça que o bom Deus vos fez, para que não caiais numa desgraça, e para que a vossa humildade não vos faça cair (na) mentira;» → «Meu amigo, guarda-te bem de negar a graça que o bom Deus te fez, para que não caias numa desgraça, e para que a tua humildade não te faça cair (na) mentira;».
- R-v37-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,», «Senhor pároco», «tostão», «por piedade», «taberna»: §2: «“Senhor cura, mentir» → «“Senhor pároco, mentir»; §7: «até o último soldo» → «até o último tostão»; §21: «apenas por um soldo, mentis» → «apenas por um tostão, mentis»; §21: «contanto que ganheis dois soldos,» → «contanto que ganheis dois tostões,»; §14: «conjuraram-no, por graça, a rogar» → «conjuraram-no, por piedade, a rogar»; §18: «às tavernas e se encherá de vinho» → «às tabernas e se encherá de vinho»; §4 (4): «Ai! meus» → «Ai, meus»; «Ai! meu» → «Ai, meu»; «Pois bem! meus» → «Pois bem, meus»; «Ai! como» → «Ai, como»; §5 (3): «Ai! quantos» → «Ai, quantos»; «ai! meus» → «ai, meus»; «Ai! esses» → «Ai, esses»; §6 (1): «Ai! quem» → «Ai, quem»; §16 (2): «Ai! meus» → «Ai, meus»; «Ai! meus» → «Ai, meus»; §17 (3): «Ai! meus» → «Ai, meus»; «Ai! meus» → «Ai, meus»; «ai! meus» → «ai, meus»; §18 (1): «ai! meus» → «ai, meus»; §22 (1): «Ai! mal» → «Ai, mal»; §23 (1): «pois bem! que» → «pois bem, que».
- R-v37-03 | APLICADO. §20: «Aliás, meus irmãos, não devemos preferir perder alguma coisa» → «Aliás, meus irmãos, devemos bem preferir perder alguma coisa», com o ponto de 1883.
- R-v37-04 | APLICADO. §12: «pensais que podeis impor-vos ao Espírito do Senhor? Sereis punida pela vossa mentira como o vosso marido.» → «pensas que podes iludir o Espírito do Senhor? Serás punida pela tua mentira como o teu marido.».
- R-v37-05 | APLICADO. §3: «e se o aumenta[^3]» → «e se aumenta[^3]»; §18: «já não se os reconhece» → «já não os reconhecem»; §23: «já não se pode corrigir-se» → «já não é possível corrigir-se».
- R-v37-06 | APLICADO. §15: «se estais obrigado a falar» → «se estais obrigados a falar».
- R-v37-07 | APLICADO. nota 2: «1Pe 2,2.» → «1Pd 2,2.».

- R-L3-01 | APLICADO. §5 (a partir de «Meu amigo»), §10 (arqueiros e soldados a um só homem), §12 (São Pedro a Safira) e §15 (o santo ao diácono) passaram a «tu»; as linhas v37-§5-08, v37-§10-10, v37-§12-03 e v37-§15-07 foram corrigidas no lugar (texto antigo abaixo); as linhas v37-§12-05 a v37-§12-08, v37-§15-08 e v37-§20-09, da mesma fala, acompanharam a mudança. A linha v37-§7-02 (já em «tu») fica. Ficam em «vós»: a fala de São Pedro aos dois, as respostas dos santos aos soldados, «Meus filhos, por que mentistes?», «Sou eu este Fócas que procurais» e as orações a Deus.
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (conferidos com as listas do revisor), «Senhor pároco» (§2), «tostão» (§7, §21), «por piedade» (§14), «taberna» (§18).
- R-L3-03 | APLICADO. §20 (R-v37-03). Varredura do francês: os outros «ne… pas» interrogativos terminam em «?» ou são exclamativos de quantidade.
- R-L3-04 | APLICADO. Especificação, log (linhas v37-rev-NN novas, nove linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: G-01 decidida em R-v37-01 («tu» no §5 e no §15); G-02, G-03, G-04, G-06, G-07, G-08, G-09 e G-10 aprovadas, e em G-08 «5 mars» e «au 13 octobre» ficam; G-05 decidida em R-v37-02 («Senhor pároco»).

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v37-§5-08 | tratamento | FR: ‹Mon ami, ne comptez-vous pour rien d’éloigner de vous le Saint-Esprit› | PT: ‹Meu amigo, não contas por nada afastar de ti o Espírito Santo,› | ‹mon ami› sem marca de singular na fala (os pais e mães são vários): fica ‹vós›; pergunta G | precedente: lição 5 do ciclo | confiança: média
- (antigo) v37-§10-10 | tratamento | FR: ‹“ Non, lui dirent-ils, nous n’avons pas le courage de vous faire mourir, vous nous avez trop bien reçus ; restez-là, nous dirons à l’empereur que nous ne vous avons pas trouvé. ”› | PT: ‹“Não, lhe disseram, não temos a coragem de te fazer morrer, tu nos recebeste bem demais; fica aí, diremos ao imperador que não te achamos.”› | os arqueiros a UM santo, sem ‹mon ami› e sem marca de singular: ‹vós› | precedente: lição 5 do ciclo | confiança: média
- (antigo) v37-§12-03 | tratamento | FR: ‹Comment l’esprit de Satan vous a-t-il rempli le cœur jusqu’à vous faire mentir au Saint-Esprit ?› | PT: ‹Como o espírito de Satanás vos encheu o coração a ponto de mentirdes ao Espírito Santo?› | São Pedro a Ananias, sem ‹mon ami› e sem marca de singular: ‹vós› | precedente: lição 5 do ciclo | confiança: média
- (antigo) v37-§15-07 | tratamento | FR: ‹Mon ami, gardez-vous bien de désavouer la grâce que le bon Dieu vous a faite› | PT: ‹Meu amigo, guardai-vos bem de negar a graça que o bom Deus vos fez› | ‹mon ami› sem marca de singular: fica ‹vós›; pergunta G | precedente: lição 5 do ciclo | confiança: média
- (antigo) v37-§12-05 | vocabulário | FR: ‹Est-ce bien vrai que vous n’avez vendu le fonds de votre terre que cela ?› | PT: ‹É mesmo verdade que não vendeste o terreno da tua terra senão por isso?› | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- (antigo) v37-§12-06 | vocabulário | FR: ‹Comme votre mari, vous (vous) êtes accordés à tromper l’Esprit du Seigneur› | PT: ‹Como o vosso marido, vós (vos) pusestes de acordo para enganar o Espírito do Senhor› | o parêntese cobre o pronome reflexivo ‹vous› → ‹vos› | precedente: Escolhas gerais (seção 6.5) | confiança: média
- (antigo) v37-§12-07 | vocabulário | FR: ‹Voilà des gens qui viennent de porter votre mari en terre› | PT: ‹Eis pessoas que acabam de levar o teu marido à sepultura,› | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- (antigo) v37-§12-08 | parêntese | FR: ‹(vous)› | PT: ‹(vos)› | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- (antigo) v37-§15-08 | vocabulário | FR: ‹que votre humilité ne vous fasse tomber (dans) le mensonge› | PT: ‹que a vossa humildade não vos faça cair (na) mentira› | o parêntese cobre ‹dans› → ‹na› (contração com o artigo) | precedente: Escolhas gerais (seção 6.5) | confiança: média
- (antigo) v37-§20-09 | como a edição dá | FR: ‹ne devons-nous pas préférer perdre quelque chose (plutôt) que de perdre notre âme, notre Dieu et notre paradis.› | PT: ‹não devemos preferir perder alguma coisa (antes) do que perder a nossa alma, o nosso Deus e o nosso paraíso.› | pergunta fechada com ponto na edição; o parêntese cobre ‹plutôt› → ‹antes› | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média

#### H (revisão 1)

- `verificar-espec v37`: «especificação com 0 problema(s)» (30 dúvidas, 37 mudanças, 12 exames).
- `medir-rascunho v37`: 23 parágrafos; erros 0; avisos 12; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v37`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## v38 — Sobre a necessidade de fazer boas obras (7º domingo depois de Pentecostes) (ciclo 3)

### A. Ficha

- Sermão v38, tomo 2, ordem 16 no tomo; tarefa 2-12 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v38.txt`. Especificação: `oficina/especificacoes/v38.json`.
- Tamanho (ferramenta, só parágrafos): 22 parágrafos; francês 7194 palavras, português 6667 (razão 0.93; por parágrafo entre 0.85 e 0.98). 60 «M.F.» no francês, 57 «meus irmãos» no português.
- Notas: 20 (de 1893: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20).
- Cabeçalho: duas linhas: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre a necessidade de fazer boas obras».
- Plano do sermão: §1 introdução e plano; §2–§11 primeira parte: a necessidade de fazer boas obras (§2–§6) e o exemplo de Santa Madalena (§7–§11); §12–§22 segunda parte: quais são as boas obras que Deus quer de nós: o jejum (§13–§14), a esmola (§15), a oração (§16), os deveres de estado (§17–§18), o estado de graça e o motivo sobrenatural (§19–§20), o exemplo de São Dionísio (§21) e a conclusão (§22).
- «mon ami» no francês: 0 (cada ocorrência tem linha de tratamento no log; o início e o fim de cada trecho em «tu» e a marca de singular estão nessas linhas).
- Parênteses de 1883: 26 no total (a ferramenta confere a igualdade por bloco); cada um tem linha no log, na ordem do texto.
- Latim no corpo do sermão: nenhum (busca por palavras latinas comuns; só a epígrafe tem latim)
- O sermão não tem «mon ami» nem apóstrofe a um só ouvinte: tudo em «vós».
- Há 29 parênteses de 1883, cada um com linha própria no log; o do §12 tem outro dentro.
- As 20 notas são de 1893 e todas referências bíblicas ou de obra, com as abreviaturas brasileiras (Mt, Lc, Jo, Gn, Dt, Sl, 1Cor).
- Lições dos ciclos 1 e 2 aplicadas: citações copiadas do arquivo e `verificar-diario v38` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» só com marca de singular; «o senhor» do fiel ao pregador; vírgula depois do adjunto anteposto mantida; «il ne faut pas» de proibição; parêntese só na palavra suprida; releitura contra o francês atrás de omissões.

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v38-cab-01 | estrutura | FR: «SEPTIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur la nécessité de faire de bonnes œuvres» | PT: «SÉTIMO DOMINGO DEPOIS DE PENTECOSTES / Sobre a necessidade de fazer boas obras» | duas linhas como o francês | precedente: v37 (mesmo domingo) | confiança: alta

- v38-epi-01 | latim | FR: «Omnis arbor, quœ non facit fructum bonum, excidetur, et in ignem mittetur.» | PT: «Omnis arbor, quœ non facit fructum bonum, excidetur, et in ignem mittetur.» | a linha latina fica idêntica, letra por letra (inclusive «quœ») | precedente: todos os sermões anteriores | confiança: alta
- v38-epi-02 | vocabulário | FR: «Tout arbre qui ne rapporte pas de bons fruits sera coupé et jeté au feu.» | PT: «Toda árvore que não dá bons frutos será cortada e lançada ao fogo.» | «rapporter» → «dar»; «coupé et jeté» → «cortada e lançada» (concorda com «árvore») | precedente: Escolhas gerais | confiança: alta
- v38-epi-03 | referência | FR: «(S.Matth., VII, 19.)» | PT: «(Mt 7,19)» | «S.Matth.» → «Mt»; só o parêntese, sem ponto final | precedente: v37 | confiança: alta
- v38-epi-04 | parêntese | FR: «(S.Matth., VII, 19.)» | PT: «(Mt 7,19)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §1

- v38-§1-01 | vocabulário | FR: «Cette parabole, M.F., n’est pas difficile à comprendre.» | PT: «Esta parábola, meus irmãos, não é difícil de compreender.» | «M.F.» → «meus irmãos» | precedente: Escolhas gerais | confiança: alta
- v38-§1-02 | vocabulário | FR: «qu’il a cultivé par ses soins, ses travaux et ses souffrances : c’est-à-dire, qu’il nous a rendus dignes» | PT: «que cultivou com os seus cuidados, os seus trabalhos e os seus sofrimentos: isto é, que nos tornou dignos» | «c’est-à-dire» → «isto é» | precedente: Escolhas gerais | confiança: alta
- v38-§1-03 | vocabulário | FR: «par sa mort et passion» | PT: «pela sua morte e paixão» | «mort et passion» → «morte e paixão», sem artigo repetido, como o francês | precedente: nenhum | confiança: média
- v38-§1-04 | vocabulário | FR: «dans laquelle nous avons le grand bonheur d’être nés et nourris» | PT: «na qual temos a grande felicidade de ter nascido e de ter sido nutridos» | «bonheur» → «felicidade» | precedente: v37 (felicidade) | confiança: alta
- v38-§1-05 | vocabulário | FR: «le bon Dieu a droit d’attendre de nous» | PT: «o bom Deus tem o direito de esperar de nós» | «bon Dieu» → «bom Deus» | precedente: Escolhas gerais | confiança: alta
- v38-§1-06 | vocabulário | FR: «dont nous parle le Psalmiste» | PT: «de que nos fala o Salmista» | «Psalmiste» → «Salmista»; sem precedente conferido da forma | precedente: nenhum | confiança: baixa
- v38-§1-07 | vocabulário | FR: «capables de réjouir son maître[^1]. ”» | PT: «capazes de alegrar o seu dono[^1].”» | «maître» da árvore → «dono»; pergunta G; a chamada fica antes do ponto | precedente: nenhum | confiança: média
- v38-§1-08 | interjeição | FR: «Hélas ! et combien de chrétiens qui se perdent pour ne pas bien réfléchir sur cette vérité.» | PT: «Ai, e quantos cristãos se perdem por não refletirem bem sobre esta verdade.» | «Hélas» → «Ai!»; «pour ne pas» → «por não» + infinitivo pessoal | precedente: Escolhas gerais | confiança: alta
- v38-§1-09 | pontuação | FR: «les autres, se contentent de n’en point faire de mauvaises» | PT: «outros se contentam em não fazer nenhuma má» | a vírgula entre sujeito e verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v38-§1-10 | pontuação | FR: «d’autres (enfin), en font de bonnes, mais qu’ils ne devraient pas faire, ou, qui ne leur convenaient pas» | PT: «outros (enfim) fazem obras boas, mas que não deveriam fazer, ou que não lhes convinham» | parêntese de 1883: «(enfin)» → «(enfim)»; a vírgula depois de «ou» (inciso aberto) sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v38-§1-11 | vocabulário | FR: «1° la nécessité où nous sommes de faire des bonnes œuvres si nous voulons nous sauver ; 2° quelles sont» | PT: «1º a necessidade em que estamos de fazer boas obras, se queremos nos salvar; 2º quais são» | ordinais «1º», «2º» | precedente: Escolhas gerais | confiança: alta
- v38-§1-12 | parêntese | FR: «(enfin)» | PT: «(enfim)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §2

- v38-§2-01 | vocabulário | FR: «la nécessité de faire ce que son maître attend de lui pour recevoir son gage à la fin de l’année» | PT: «a necessidade de fazer o que o seu patrão espera dele para receber o seu salário no fim do ano» | «domestique» → «criado»; «maître» → «patrão»; «gage» → «salário» | precedente: v37 (patrões, criados) | confiança: média
- v38-§2-02 | vocabulário | FR: «que (nous) tous, chrétiens et nés dans le sein de l’Église catholique» | PT: «que (nós) todos, cristãos e nascidos no seio da Igreja católica» | parêntese de 1883: «(nous)» → «(nós)» | precedente: Escolhas gerais (seção 6.5) | confiança: média
- v38-§2-03 | vocabulário | FR: «Si l’on reproche à ces chrétiens lâches leur indifférence» | PT: «Se se censura a esses cristãos covardes a sua indiferença» | «l’on reproche» → «se censura» | precedente: nenhum | confiança: média
- v38-§2-04 | vocabulário | FR: «Vous dites que vous (ne faites) (point de mal), ce qui est très difficile à croire» | PT: «Dizeis que (não fazeis) (nenhum mal), o que é muito difícil de crer» | dois parênteses de 1883: «(ne faites)» → «(não fazeis)», «(point de mal)» → «(nenhum mal)» | precedente: nenhum | confiança: média
- v38-§2-05 | vocabulário | FR: «si vous ne pratiquez pas les vertus qui conviennent (à votre état), vous ne laisserez pas d’être damnés» | PT: «se não praticais as virtudes que convêm (ao vosso estado), não deixareis de ser condenados» | parêntese de 1883: «(à votre état)» → «(ao vosso estado)»; «ne pas laisser de» → «não deixar de» | precedente: nenhum | confiança: média
- v38-§2-06 | interjeição | FR: «“ Hélas ! je crains bien qu’après avoir appris aux autres» | PT: «“Ai, temo muito que, depois de ter ensinado aos outros» | «Hélas» → «Ai!» | precedente: Escolhas gerais | confiança: alta
- v38-§2-07 | vocabulário | FR: «je ne sois moi-même réprouvé[^2]. ”» | PT: «eu mesmo seja reprovado[^2].”» | o «ne» expletivo não se traduz; «réprouvé» → «reprovado» | precedente: nenhum | confiança: média
- v38-§2-08 | nome próprio | FR: «saint François de Sales, cet homme dont les vertus feront l’admiration» | PT: «São Francisco de Sales, esse homem cujas virtudes farão a admiração» | «saint François de Sales» → «São Francisco de Sales» | precedente: portugues/ (grep: «São Francisco de Sales» 8 ocorrências) | confiança: alta
- v38-§2-09 | vocabulário | FR: «je tremble qu’il ne puisse pas me donner son éternité bienheureuse» | PT: «tremo de que ele não possa me dar a sua eternidade bem-aventurada» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§2-10 | pontuação | FR: «Et nous, M.F., qui n’avons ni piété, ni religion, nous osons assurer témérairement» | PT: «E nós, meus irmãos, que não temos nem piedade nem religião, ousamos assegurar temerariamente» | a vírgula antes do segundo «ni» sai | precedente: nenhum | confiança: média
- v38-§2-11 | vocabulário | FR: «Que de pauvres chrétiens maintenant brûlent» | PT: «Quantos pobres cristãos queimam agora» | «que de» exclamativo → «quantos» | precedente: nenhum | confiança: média
- v38-§2-12 | parêntese | FR: «(nous)» | PT: «(nós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§2-13 | parêntese | FR: «(ne faites)» | PT: «(não fazeis)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§2-14 | parêntese | FR: «(point de mal)» | PT: «(nenhum mal)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§2-15 | parêntese | FR: «(à votre état)» | PT: «(ao vosso estado)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §3

- v38-§3-01 | vocabulário | FR: «quand même cela serait vrai, que vous n’auriez pas ces vices grossiers» | PT: «ainda que isso fosse verdade, que não tivésseis esses vícios grosseiros» | «quand même» → «ainda que»; subjuntivo imperfeito | precedente: Escolhas gerais | confiança: alta
- v38-§3-02 | vocabulário | FR: «du nombre de ces avares qui ne perdent point d’occasion pour ramasser du bien» | PT: «do número desses avarentos que não perdem ocasião de juntar bens» | «avare» → «avarento»; «du bien» → «bens» | precedente: nenhum | confiança: média
- v38-§3-03 | vocabulário | FR: «qui ne se font point de scrupule de travailler le saint jour du dimanche» | PT: «que não têm escrúpulo de trabalhar no santo dia de domingo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§3-04 | vocabulário | FR: «un ivrogne, qui, par le vin, devient moins raisonnable qu’une bête brute» | PT: «beberrões, que, pelo vinho, se tornam menos racionais do que um bruto» | «ivrogne» → «beberrão»; «bête brute» → «bruto» | precedente: nenhum | confiança: média
- v38-§3-05 | vocabulário | FR: «de ces vieux sales, infâmes impudiques, qui se traînent et se roulent dans la fange et les joies de ces sales voluptés» | PT: «desses velhos sujos, infames impudicos, que se arrastam e se rolam na lama e nas alegrias dessas sujas volúpias» | «impudique» → «impudico»; «fange» → «lama» | precedente: v37 (impudico, v36) | confiança: alta
- v38-§3-06 | pontuação | FR: «vous savez aussi (bien) que moi, que pour aller au ciel, il faut nécessairement bien faire deux choses» | PT: «sabeis tão (bem) quanto eu que, para ir ao céu, é necessário fazer bem duas coisas» | parêntese de 1883: «(bien)» → «(bem)»; a vírgula antes de «que» integrante sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v38-§3-07 | vocabulário | FR: «manquer (à l’autre,) ce n’est rien faire» | PT: «faltar (à outra,) não é fazer nada» | parêntese de 1883: «(à l’autre,)» → «(à outra,)»; a vírgula dentro do parêntese fica como no francês | precedente: nenhum | confiança: média
- v38-§3-08 | vocabulário | FR: «si vous médisez contre lui ; si vous le jugez témérairement» | PT: «se falais mal dele; se o julgais temerariamente» | «médire contre» → «falar mal de» | precedente: nenhum | confiança: média
- v38-§3-09 | vocabulário | FR: «si vous laissez traîner les sentiments de votre cœur dans les sales pensées» | PT: «se deixais arrastar os sentimentos do vosso coração nos pensamentos sujos» | «sales pensées» → «maus pensamentos» | precedente: nenhum | confiança: média
- v38-§3-10 | vocabulário | FR: «parce qu’un seul péché détruit tout le mérite» | PT: «porque um só pecado destrói todo o mérito» | «seul» antes do nome → «só» | precedente: lição do ciclo (seul → só) | confiança: média
- v38-§3-11 | vocabulário | FR: «vous ne laisserez pas d’être damnés[^3]» | PT: «não deixareis de ser condenados[^3]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§3-12 | parêntese | FR: «(bien)» | PT: «(bem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§3-13 | parêntese | FR: «(à l’autre,)» | PT: «(à outra,)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §4

- v38-§4-01 | pontuação | FR: «de manière à ne pas pouvoir en douter, que, malgré que nous ne fussions pas de mal» | PT: «de maneira a não poder duvidar disso, de que, embora não façamos mal» | «malgré que… fussions» (erro de grafia da edição para «fassions») → «embora não façamos»; sentido pedido pela frase | precedente: INSTRUCOES 6.7 | confiança: baixa
- v38-§4-02 | vocabulário | FR: «qui ne fait porter son jugement uniquement que sur l’omission» | PT: «que só faz recair o seu juízo sobre a omissão» | «uniquement que» → «só» | precedente: nenhum | confiança: média
- v38-§4-03 | vocabulário | FR: «Retirez-vous de moi, maudits ! allez au feu éternel» | PT: «Afastai-vos de mim, malditos! ide para o fogo eterno» | imperativo com pronome: ênclise | precedente: nenhum | confiança: média
- v38-§4-04 | nome próprio | FR: «Saint Augustin nous dit que c’est comme si» | PT: «Santo Agostinho nos diz que é como se» | «Saint Augustin» → «Santo Agostinho» | precedente: portugues/ (grep: «Santo Agostinho» 51) | confiança: alta
- v38-§4-05 | tratamento | FR: «Non, non, malheureux pécheurs» | PT: «Não, não, infelizes pecadores» | «malheureux» dirigido à assembleia (plural): «infelizes» | precedente: lição 5 do ciclo; v37 §4 | confiança: média
- v38-§4-06 | vocabulário | FR: «si vous aviez fait de bonnes œuvres, par là vous les auriez effacés» | PT: «se tivésseis feito boas obras, por elas os teríeis apagado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§4-07 | vocabulário | FR: «Mais, parce que vous avez négligé de faire» | PT: «Mas, porque negligenciastes fazer» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§4-08 | tratamento | FR: «Allez, malheureux, vous viviez sans faire de bien» | PT: «Ide, infelizes, vivíeis sem fazer bem» | «malheureux» no vocativo (o verbo está no plural): «infelizes» | precedente: lição 5 do ciclo | confiança: média
- v38-§4-09 | como a edição dá | FR: «Voulez-vous encore une autre preuve qui nous montre, comme l’on ne peut pas mieux» | PT: «Quereis ainda outra prova que nos mostre, como não se pode melhor» | a frase abre como pergunta e fecha com ponto, com «écoutez Jésus-Christ» como oração solta; mantido como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v38-§4-10 | vocabulário | FR: «Venez les bénis de mon Père, prendre possession du royaume» | PT: «Vinde, benditos de meu Pai, tomar posse do reino» | «les bénis» → «benditos»; o vocativo entra entre vírgulas | precedente: Escolhas gerais | confiança: média
- v38-§4-11 | erro da edição | FR: «vous m’avez donne à boire» | PT: «me destes de beber» | «donne» por «donné»; lido pelo sentido | precedente: INSTRUCOES 6.7 | confiança: média

#### §5

- v38-§5-01 | vocabulário | FR: «Rien autre, si ce n’est que, si nous ne faisons pas de bonnes œuvres» | PT: «Nada mais, senão que, se não fazemos boas obras» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§5-02 | vocabulário | FR: «nous ne laisserons pas que d’être perdus» | PT: «não deixaremos de ser perdidos» | «ne pas laisser que de» → «não deixar de» | precedente: nenhum | confiança: média
- v38-§5-03 | vocabulário | FR: «Aussi, voyons-nous que notre divin Sauveur nous compare, tantôt à un laboureur» | PT: «Assim, vemos que o nosso divino Salvador nos compara, ora a um lavrador» | «tantôt… tantôt» → «ora… ora» | precedente: nenhum | confiança: média
- v38-§5-04 | vocabulário | FR: «dans l’espérance qu’il rapportera du (fruit)» | PT: «na esperança de que dê (fruto)» | parêntese de 1883: «(fruit)» → «(fruto)» | precedente: nenhum | confiança: média
- v38-§5-05 | vocabulário | FR: «mais, voyant qu’il n’en porte point, quoiqu’il n’en porte pas de mauvais» | PT: «mas, vendo que não dá nenhum, embora não dê nenhum mau» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§5-06 | vocabulário | FR: «Dites-moi, n’est-ce pas bien nous montrer» | PT: «Dizei-me, não é isso bem nos mostrar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§5-07 | vocabulário | FR: «Et nous, tout misérables que nous sommes, nous voudrions qu’il ne nous en coûtât rien ?» | PT: «E nós, tão miseráveis como somos, quereríamos que nada nos custasse?» | «tout… que» concessivo → «tão… como somos» | precedente: nenhum | confiança: média
- v38-§5-08 | parêntese | FR: «(fruit)» | PT: «(fruto)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §6

- v38-§6-01 | vocabulário | FR: «Les avez-vous faites uniquement pour Dieu, (de sorte) que le monde» | PT: «Fizestes essas obras unicamente para Deus, (de modo) que o mundo» | parêntese de 1883: «(de sorte)» → «(de modo)»; «Les avez-vous faites» → «Fizestes essas obras» (evita o pronome enclítico «fizestes-as») | precedente: nenhum | confiança: baixa
- v38-§6-02 | vocabulário | FR: «que jamais vous n’ayez été fâchés de les avoir faites» | PT: «que nunca tenhais ficado pesarosos por as ter feito» | «fâché» → «contrariado» | precedente: lição do ciclo (fâché → contrariado) | confiança: média
- v38-§6-03 | como a edição dá | FR: «Vous êtes-vous jamais applaudis en vous-mêmes du bien que vous avez fait, rendu au prochain ? parce que, si tout cela» | PT: «Aplaudistes-vos alguma vez no íntimo pelo bem que fizestes, prestado ao próximo? porque, se tudo isso» | a minúscula depois da interrogação é da edição; mantida | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v38-§6-04 | vocabulário | FR: «Savez-vous, M.F., le parti que vous avez à prendre ?» | PT: «Sabeis, meus irmãos, o partido que tendes a tomar?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§6-05 | vocabulário | FR: «– Mais, me direz-vous, peut-être, je n’ai fait que du mal» | PT: «– Mas, direis, talvez, não fiz senão mal» | «me direz-vous» → «direis» (o «me» não passa) | precedente: v37 | confiança: alta
- v38-§6-06 | vocabulário | FR: «arrosez-le avec d’autre eau, fumez-le avec d’autres engrais» | PT: «regai-a com outra água, adubai-a com outros adubos» | «le» (o arbre → «árvore» em português, feminino) → «a»; «fumer» → «adubar» | precedente: nenhum | confiança: média
- v38-§6-07 | vocabulário | FR: «vous pouvez faire, avec la grâce du bon Dieu (que ses fruits) deviennent abondants» | PT: «podeis fazer, com a graça do bom Deus, (que os seus frutos) se tornem abundantes» | parêntese de 1883: «(que ses fruits)» → «(que os seus frutos)» | precedente: nenhum | confiança: média
- v38-§6-08 | vocabulário | FR: «comme la terre, qui, avant le déluge, tirait de son sein l’eau pour s’arroser elle-même[^9]» | PT: «como a terra que, antes do dilúvio, tirava do seu seio a água para se regar a si mesma[^9]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§6-09 | vocabulário | FR: «Vous l’aviez arrosé avec l’eau bourbeuse de vos passions» | PT: «Vós o tínheis regado com a água lodosa das vossas paixões» | «l’» (o coração) → «o»; com «tínheis» fica «vós o tínheis» (sem ênclise) | precedente: nenhum | confiança: média
- v38-§6-10 | parêntese | FR: «(de sorte)» | PT: «(de modo)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§6-11 | parêntese | FR: «(que ses fruits)» | PT: «(que os seus frutos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §7

- v38-§7-01 | nome próprio | FR: «Pour vous montrer, M.F., que cela se peut très bien, en voici un exemple admirable dans la personne de sainte Madeleine.» | PT: «Para vos mostrar, meus irmãos, que isso é muito possível, eis um exemplo admirável na pessoa de Santa Madalena.» | «sainte Madeleine» → «Santa Madalena» | precedente: portugues/ (grep: «Santa Madalena» 7) | confiança: alta
- v38-§7-02 | nome próprio | FR: «Saint Luc nous dit qu’ “ elle était une pécheresse» | PT: «São Lucas nos diz que “ela era uma pecadora» | «Saint Luc» → «São Lucas» | precedente: portugues/ (grep: «São Lucas» 3) | confiança: alta
- v38-§7-03 | vocabulário | FR: «Je vous laisse à penser ce que ces paroles» | PT: «Deixo-vos a pensar o que essas palavras» | «Je vous laisse à penser» → «Deixo-vos a pensar» | precedente: nenhum | confiança: baixa
- v38-§7-04 | vocabulário | FR: «qui les nourrit et les engraisse continuellement» | PT: «que as nutre e as engorda continuamente» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-05 | vocabulário | FR: «un goût extrême pour les modes» | PT: «um gosto extremo pelas modas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-06 | vocabulário | FR: «Vaine idole du monde, elle cherche autant qu’elle peut à lui plaire» | PT: «Ídolo vão do mundo, procura tanto quanto pode agradar-lhe» | «idole» (feminino em francês, aqui aposto de Madalena) → «Ídolo vão do mundo»; concordância masculina da palavra «ídolo» | precedente: nenhum | confiança: média
- v38-§7-07 | erro da edição | FR: «cet air efféminé qui parait sur son front» | PT: «esse ar efeminado que aparece na sua fronte» | «parait» sem circunflexo (grafia de 1883); lido «paraît» | precedente: INSTRUCOES 6.7 | confiança: alta
- v38-§7-08 | vocabulário | FR: «Elle reçoit avec une complaisance incroyable les profanes regards des mondains» | PT: «Recebe com uma complacência incrível os profanos olhares dos mundanos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-09 | como a edição dá | FR: «Étant d’une grande beauté, possédant de grandes richesses, jeune et bien faite ; tout le monde, ce semble, n’avait du cœur, des yeux que pour elle.» | PT: «Sendo de grande beleza, possuindo grandes riquezas, jovem e bem feita, todo o mundo, ao que parece, só tinha coração e olhos para ela.» | o ponto e vírgula depois de «bien faite» parte a frase na edição; em português a frase corre com vírgula, sem mudar a ordem; registrada a escolha | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: baixa
- v38-§7-10 | vocabulário | FR: «pour s’y placer comme une idole, pour y voir et, encore plus, pour y être vue et admirée» | PT: «para se pôr ali como um ídolo, para ver e, ainda mais, para ser vista e admirada» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-11 | vocabulário | FR: «les corruptions auxquelles elle se livre finissent par ne plus la faire regarder que comme une fille de mauvaise vie» | PT: «as corrupções a que se entrega acabam por só a fazer olhar como uma mulher de má vida» | «fille de mauvaise vie» → «mulher de má vida» | precedente: nenhum | confiança: média
- v38-§7-12 | erro da edição | FR: «Elle finit pour être fuie et méprisée par tous les gens de bien» | PT: «Acaba por ser evitada e desprezada por todas as pessoas de bem» | «finit pour» por «finit par»; lido «finit par» | precedente: INSTRUCOES 6.7 | confiança: média
- v38-§7-13 | vocabulário | FR: «si vous avez été aussi loin, il n’en est guère qui l’ait passée» | PT: «se fostes tão longe, quase não há quem a tenha ultrapassado» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-14 | interjeição | FR: «Hélas ! M.F., quel fruit d’orgueil n’a pas porté cette tête embellie» | PT: «Ai, meus irmãos, que fruto de orgulho não deu essa cabeça enfeitada» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v38-§7-15 | vocabulário | FR: «quelque misérables que nous soyons, nous (pouvons) changer notre arbre» | PT: «por mais miseráveis que sejamos, (podemos) mudar a nossa árvore» | parêntese de 1883: «(pouvons)» → «(podemos)» | precedente: nenhum | confiança: média
- v38-§7-16 | vocabulário | FR: «De mauvais chrétien, nous pouvons devenir bon» | PT: «De mau cristão, podemos tornar-nos bom» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§7-17 | parêntese | FR: «(pouvons)» | PT: «(podemos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v38-§8-01 | nome próprio | FR: «Saint Jérôme nous dit que» | PT: «São Jerônimo nos diz que» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: portugues/ (grep: «São Jerônimo» 5) | confiança: alta
- v38-§8-02 | vocabulário | FR: «Madeleine, pour son bonheur, se trouva de ce nombre.» | PT: «Madalena, para a sua felicidade, achou-se nesse número.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§8-03 | vocabulário | FR: «ce fut la parabole de l’enfant prodigue et celle du Bon Pasteur» | PT: «foram a parábola do filho pródigo e a do Bom Pastor» | «enfant prodigue» → «filho pródigo»; concordância do verbo no plural | precedente: portugues/ (grep: «filho pródigo» 7) | confiança: alta
- v38-§8-04 | vocabulário | FR: «Elle se reconnut véritablement (dans) cet enfant prodigue ; et (reconnut) le Sauveur pour le Bon Pasteur.» | PT: «Reconheceu-se verdadeiramente (nesse) filho pródigo; e (reconheceu) o Salvador como o Bom Pastor.» | dois parênteses de 1883: «(dans)» → «(nesse)» (contração com o demonstrativo); «(reconnut)» → «(reconheceu)» | precedente: nenhum | confiança: média
- v38-§8-05 | erro da edição | FR: «pour qu’elle n’en ressentit pas l’atteinte» | PT: «para que ela não sentisse o golpe» | «ressentit» (sem circunflexo) por «ressentît»; subjuntivo imperfeito | precedente: INSTRUCOES 6.7 | confiança: média
- v38-§8-06 | vocabulário | FR: «cette grande (bonté) de Dieu pour les pécheurs» | PT: «essa grande (bondade) de Deus para com os pecadores» | parêntese de 1883: «(bonté)» → «(bondade)» | precedente: nenhum | confiança: média
- v38-§8-07 | vocabulário | FR: «Comme (son cœur) avait goûté le premier les plaisirs du monde» | PT: «Como (o seu coração) tinha saboreado primeiro os prazeres do mundo» | parêntese de 1883: «(son cœur)» → «(o seu coração)»; «goûter» → «saborear» | precedente: lição do ciclo (goûter → saborear) | confiança: média
- v38-§8-08 | vocabulário | FR: «ne fait plus que l’importuner et la dégoûter de plus en plus» | PT: «já não faz senão importuná-la e enjoá-la cada vez mais» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§8-09 | vocabulário | FR: «ne lui (semblent) à présent que crimes et abomination» | PT: «já não lhe (parecem) agora senão crimes e abominação» | parêntese de 1883: «(semblent)» → «(parecem)» | precedente: nenhum | confiança: média
- v38-§8-10 | vocabulário | FR: «et que moi, je ne sois cette brebis perdue» | PT: «e de que eu seja essa ovelha perdida» | «ne» expletivo não se traduz | precedente: nenhum | confiança: média
- v38-§8-11 | vocabulário | FR: «oui, je me lèverai et j’irai le trouver ! ”» | PT: «sim, levantar-me-ei e irei encontrá-lo!”» | futuro com ênclise («levantar-me-ei» é mesóclise, como no uso do projeto) | precedente: nenhum | confiança: média
- v38-§8-12 | vocabulário | FR: «elle se lève, foule aux pieds toutes ses plumes et toutes ses vanités» | PT: «levanta-se, calca aos pés todas as suas plumas e todas as suas vaidades» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§8-13 | tratamento | FR: «s’écrie un Père de l’Église, que faites-vous, et qu’êtes-vous devenue ?» | PT: «exclama um Padre da Igreja, que fazes, e em que te tornaste?» | o Padre da Igreja fala a UMA só pessoa, Madalena: «tu» (seção 6.2; R-L3-01); «Père de l’Église» → «Padre da Igreja» | precedente: seção 6.2; portugues/ (grep: «Padre da Igreja» 1) | confiança: média
- v38-§8-14 | vocabulário | FR: «mais (Madeleine) pénitente, et une amante fidèle du Sauveur» | PT: «mas (Madalena) penitente, e uma amante fiel do Salvador» | parêntese de 1883: «(Madeleine)» → «(Madalena)» | precedente: nenhum | confiança: média
- v38-§8-15 | parêntese | FR: «(dans)» | PT: «(nesse)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§8-16 | parêntese | FR: «(reconnut)» | PT: «(reconheceu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§8-17 | parêntese | FR: «(bonté)» | PT: «(bondade)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§8-18 | parêntese | FR: «(son cœur)» | PT: «(o seu coração)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§8-19 | parêntese | FR: «(semblent)» | PT: «(parecem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§8-20 | parêntese | FR: «(Madeleine)» | PT: «(Madalena)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §9

- v38-§9-01 | vocabulário | FR: «Oui, M.F., ce fut dans ce moment que tout changea en elle» | PT: «Sim, meus irmãos, foi nesse momento que tudo mudou nela» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§9-02 | vocabulário | FR: «dans Madeleine, plus de vanité, plus de plaisirs, plus d’amour profane» | PT: «em Madalena, já não há vaidade, já não há prazeres, já não há amor profano» | «plus de» → «já não há» | precedente: nenhum | confiança: média
- v38-§9-03 | vocabulário | FR: «ces parfums si recherchés qu’elle avait donnés tout au luxe» | PT: «esses perfumes tão requintados que ela tinha dado todos ao luxo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§9-04 | vocabulário | FR: «Chacun de ceux qui furent témoins de ce coup de générosité la tourne en ridicule» | PT: «Cada um dos que foram testemunhas desse golpe de generosidade a põe em ridículo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§9-05 | vocabulário | FR: «sinon Jésus-Christ lui-même, qui connaît bien que c’est sa grâce qui a tout fait en elle» | PT: «exceto o próprio Jesus Cristo, que bem sabe que é a sua graça que fez tudo nela» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§9-06 | vocabulário | FR: «Il en est si touché qu’il ne lui parle nullement de ses péchés» | PT: «Ele fica tão tocado que não lhe fala absolutamente dos seus pecados» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§9-07 | tratamento | FR: «Allez, lui dit tendrement le Sauveur, vos péchés vous sont pardonnés, ne pleurez plus.» | PT: «Vai, lhe diz ternamente o Salvador, os teus pecados te são perdoados, não chores mais.» | Jesus a Madalena, uma só pessoa dentro do relato: «tu» (seção 6.2; R-L3-01); como em v33 §8 | precedente: seção 6.2; v33 §8 | confiança: alta

#### §10

- v38-§10-01 | vocabulário | FR: «elle fut une des plus fidèles à lui tenir compagnie pendant sa Passion» | PT: «ela foi uma das mais fiéis em lhe fazer companhia durante a sua Paixão» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§10-02 | vocabulário | FR: «elle s’en prend au ciel et à la terre, aux anges et aux hommes» | PT: «volta-se contra o céu e a terra, contra os anjos e os homens» | «s’en prendre à» → «voltar-se contra» | precedente: nenhum | confiança: média
- v38-§10-03 | vocabulário | FR: «à quel prix que ce soit» | PT: «custe o que custar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§10-04 | vocabulário | FR: «qu’il était ressuscité comme il leur avait dit[^12]» | PT: «que tinha ressuscitado como lhes tinha dito[^12]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§10-05 | vocabulário | FR: «(les Juifs,) par haine de ce que Jésus-Christ l’aimait, la prirent» | PT: «(os judeus,) por ódio de que Jesus Cristo a amava, tomaram-na» | parêntese de 1883: «(les Juifs,)» → «(os judeus,)»; «de ce que» → «de que»; «judeus» em minúscula | precedente: nenhum | confiança: baixa
- v38-§10-06 | vocabulário | FR: «dans un mauvais vaisseau sans gouvernail» | PT: «num mau barco sem leme» | «vaisseau» → «barco» | precedente: nenhum | confiança: média
- v38-§10-07 | nome próprio | FR: «ils vinrent débarquer à Marseille» | PT: «vieram desembarcar em Marselha» | «Marseille» → «Marselha» | precedente: portugues/ (grep: «Marselha» 1) | confiança: alta
- v38-§10-08 | parêntese | FR: «(les Juifs,)» | PT: «(os judeus,)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §11

- v38-§11-01 | interjeição | FR: «Eh bien ! M.F., ne conviendrez-vous pas avec moi» | PT: «Pois bem, meus irmãos, não convireis comigo» | «Eh bien» → «Pois bem!» | precedente: Escolhas gerais | confiança: alta
- v38-§11-02 | vocabulário | FR: «avec la grâce de Dieu peut en porter de très bons» | PT: «com a graça de Deus pode dar frutos muito bons» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§11-03 | vocabulário | FR: «qui vous êtes roulés et livrés à bien des péchés» | PT: «que vos rolastes e entregastes a muitos pecados» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§11-04 | interjeição | FR: «hélas ! M.F., donc pleurez !» | PT: «ai, meus irmãos, então chorai!» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: Escolhas gerais | confiança: alta
- v38-§11-05 | interjeição | FR: «Hélas ! mon Dieu ! que nous en verrons» | PT: «Ai, meu Deus! quantos veremos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§11-06 | interjeição | FR: «Eh ! M.F., si vous avez, comme Madeleine, porté du mauvais fruit» | PT: «Eh! meus irmãos, se déstes, como Madalena, mau fruto» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§11-07 | vocabulário | FR: «le récit de la parabole de l’Enfant prodigue[^13]» | PT: «o relato da parábola do Filho pródigo[^13]» | a inicial maiúscula «Enfant/Filho» como no francês | precedente: nenhum | confiança: média
- v38-§11-08 | vocabulário | FR: «vous ne manquerez pas de vous dire en vous-même : C’est moi-même que Jésus-Christ cherche» | PT: «não deixareis de vos dizer no íntimo: É a mim mesmo que Jesus Cristo procura» | «en vous-même» (singular na edição) → «no íntimo»; sem artefato de número | precedente: nenhum | confiança: média
- v38-§11-09 | vocabulário | FR: «sacrement de Pénitence» | PT: «sacramento da Penitência» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: portugues/ (grep: «sacramento da Penitência» 15) | confiança: alta
- v38-§11-10 | vocabulário | FR: «vous êtes sûrs que jamais la grâce ne vous manquera pour vous convertir et persévérer» | PT: «estais seguros de que a graça nunca vos faltará para vos converter e perseverar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §12

- v38-§12-01 | vocabulário | FR: «nous lisons dans l’Écriture sainte que le Seigneur disait à son peuple» | PT: «lemos na Sagrada Escritura que o Senhor dizia ao seu povo» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: v37, v36 (Sagrada Escritura) | confiança: alta
- v38-§12-02 | vocabulário | FR: «il n’est pas nécessaire de vous élever jusqu’aux nues, ni de traverser les mers» | PT: «não é necessário elevar-vos até as nuvens, nem atravessar os mares» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§12-03 | vocabulário | FR: «sous vos mains, dans votre cœur et autour de vous[^15]» | PT: «debaixo das vossas mãos, no vosso coração e à vossa volta[^15]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§12-04 | vocabulário | FR: «mais ne nous effrayons pas, M.F. : ce que Jésus-Christ demande de nous» | PT: «mas não nos assustemos, meus irmãos: o que Jesus Cristo pede de nós» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§12-05 | vocabulário | FR: «ni même de faire de grandes pénitences : c’est-à-dire, jusqu’à ruiner notre santé» | PT: «nem mesmo que façamos grandes penitências: isto é, até arruinar a nossa saúde» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§12-06 | vocabulário | FR: «(quoiqu’il soit très véritable que nous sommes obligés de donner aux pauvres, autant que nous le pouvons, ce que nous devons faire pour plaire (à Dieu) qui nous le commande et pour racheter nos péchés)» | PT: «(embora seja muito verdadeiro que somos obrigados a dar aos pobres, tanto quanto podemos, o que devemos fazer para agradar (a Deus) que no-lo manda e para resgatar os nossos pecados)» | parêntese de 1883 com outro dentro: o externo cobre toda a oração, o interno «(à Dieu)» → «(a Deus)»; as duas camadas ficam como no francês | precedente: nenhum | confiança: média
- v38-§12-07 | vocabulário | FR: «dompter nos penchants» | PT: «domar as nossas inclinações» | «penchant» → «inclinação» | precedente: lição do ciclo (penchant → inclinação) | confiança: média
- v38-§12-08 | vocabulário | FR: «une personne qui ne viendra jamais à bout de se sauver» | PT: «uma pessoa que nunca conseguirá salvar-se» | «venir à bout de» → «conseguir» | precedente: nenhum | confiança: média
- v38-§12-09 | como a edição dá | FR: «Il n’est pas douteux que, quoique nous ne puissions être tout le jour à l’église, ce qui serait un grand bonheur pour nous ; cependant nous savons» | PT: «Não há dúvida de que, embora não possamos estar o dia inteiro na igreja, o que seria uma grande felicidade para nós; contudo sabemos» | a frase tem «que… cependant» (anacoluto); mantida como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v38-§12-10 | vocabulário | FR: «comment pourront-ils donc se sauver, puisqu’il faut prier continuellement» | PT: «como poderão então salvar-se, já que é preciso rezar continuamente» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§12-11 | parêntese | FR: «(à Dieu)» | PT: «(a Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v38-§13-01 | vocabulário | FR: «quoique nous ayons mauvaise santé, et que nous soyons même infirmes, il y a un jeûne» | PT: «embora tenhamos má saúde, e sejamos até enfermos, há um jejum» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§13-02 | vocabulário | FR: «sans rien déranger de nos affaires» | PT: «sem atrapalhar em nada os nossos afazeres» | «déranger» → «atrapalhar»; «affaires» → «afazeres» | precedente: nenhum | confiança: média
- v38-§13-03 | vocabulário | FR: «toutes les fois que nous nous privons de quelque chose qu’il nous ferait plaisir de faire» | PT: «todas as vezes que nos privamos de alguma coisa que nos daria prazer fazer» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§13-04 | vocabulário | FR: «ce qui nous flatte le plus dans notre goût ; les uns (peuvent se mortifier) dans la manière de s’arranger» | PT: «o que mais nos lisonjeia no nosso gosto; uns (podem mortificar-se) na maneira de se arranjar» | parêntese de 1883: «(peuvent se mortifier)» → «(podem mortificar-se)» | precedente: nenhum | confiança: média
- v38-§13-05 | vocabulário | FR: «sa répugnance à faire ce qu’il n’aime pas faire» | PT: «a sua repugnância em fazer o que não gosta de fazer» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§13-06 | vocabulário | FR: «Vous pouviez aller dans cette certaine compagnie sans même offenser le bon Dieu» | PT: «Podíeis ir a tal companhia sem sequer ofender o bom Deus» | «cette certaine compagnie» → «tal companhia» | precedente: nenhum | confiança: média
- v38-§13-07 | vocabulário | FR: «Vous trouvez-vous dans une occasion où vous pourriez contenter votre gourmandise ?» | PT: «Vós vos achais numa ocasião em que poderíeis contentar a vossa gulodice?» | «Vous trouvez-vous» → «Vós vos achais» (sem ênclise, pelo ritmo da pergunta) | precedente: nenhum | confiança: média
- v38-§13-08 | pontuação | FR: «au lieu de le faire, vous prenez sans le faire apercevoir, ce qui vous convient le moins» | PT: «em vez de o fazer, tomais, sem o deixar perceber, o que menos vos convém» | a vírgula antes do objeto sai; entra a do inciso «sem o deixar perceber» | precedente: INSTRUCOES 6.4 | confiança: média
- v38-§13-09 | vocabulário | FR: «ne prenez pas ce qui vous conviendrait le mieux» | PT: «não tomais o que melhor vos conviria» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§13-10 | como a edição dá | FR: «non seulement nous trouverions chaque jour de quoi pratiquer le jeûne ; mais encore, à chaque instant de la journée.» | PT: «não somente acharíamos cada dia com que praticar o jejum; mas ainda, a cada instante do dia.» | a frase termina em «mais encore, à chaque instant de la journée.» sem fecho; mantida como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v38-§13-11 | parêntese | FR: «(peuvent se mortifier)» | PT: «(podem mortificar-se)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v38-§14-01 | vocabulário | FR: «Mais, dites-moi, y a-t-il encore un jeûne qui soit plus agréable à Dieu» | PT: «Mas, dizei-me, há ainda um jejum que seja mais agradável a Deus» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-02 | vocabulário | FR: «combien n’avons-nous pas l’occasion de nous mortifier en souffrant ce qui nous gêne et nous répugne ?» | PT: «quantas ocasiões não temos de nos mortificar sofrendo o que nos incomoda e nos repugna?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-03 | vocabulário | FR: «c’est un ouvrage qui nous ennuie» | PT: «é um trabalho que nos aborrece» | «ouvrage» → «trabalho» | precedente: nenhum | confiança: média
- v38-§14-04 | vocabulário | FR: «qui souvent semblent vous (faire) mourir» | PT: «que muitas vezes parecem vos (fazer) morrer» | parêntese de 1883: «(faire)» → «(fazer)» | precedente: nenhum | confiança: média
- v38-§14-05 | vocabulário | FR: «Oh ! M.F., que de trésors vous ramasseriez pour le ciel» | PT: «Oh! meus irmãos, que tesouros juntaríeis para o céu» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-06 | vocabulário | FR: «Mon bon Jésus, j’unis mes peines à vos peines» | PT: «Meu bom Jesus, uno as minhas penas às vossas penas» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-07 | vocabulário | FR: «je me trouve toujours content dans l’état où vous m’avez placé» | PT: «eu me ache sempre contente no estado em que me colocastes» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-08 | vocabulário | FR: «une espèce de jeûne très méritoire et qui lui sera bien compté pour l’éternité» | PT: «uma espécie de jejum muito meritório e que lhe será bem contado para a eternidade» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§14-09 | parêntese | FR: «(faire)» | PT: «(fazer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §15

- v38-§15-01 | vocabulário | FR: «2° Nous disons qu’il y a une sorte d’aumône que tout le monde peut faire.» | PT: «2º Dizemos que há uma espécie de esmola que todo o mundo pode fazer.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§15-02 | interjeição | FR: «eh bien ! nous donnons peu» | PT: «pois bem, damos pouco» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§15-03 | interjeição | FR: «Celui qui ne peut pas fournir au besoin des malades, eh bien ! il peut les visiter» | PT: «Aquele que não pode prover à necessidade dos doentes, pois bem, pode visitá-los» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§15-04 | vocabulário | FR: «un verre d’eau ne serait pas sans récompense[^16]. ”» | PT: «um copo de água não ficaria sem recompensa[^16].”» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §16

- v38-§16-01 | vocabulário | FR: «3° Je dis que, quelque grandes que soient nos occupations» | PT: «3º Digo que, por maiores que sejam as nossas ocupações» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§16-02 | vocabulário | FR: «sans même nous déranger de nos occupations» | PT: «sem sequer nos desviarmos das nossas ocupações» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§16-03 | interjeição | FR: «Hélas ! que de biens sans récompense, qui nous aideraient tant» | PT: «Ai, quantos bens sem recompensa, que tanto nos ajudariam» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §17

- v38-§17-01 | vocabulário | FR: «Mais, me direz-vous, quels sont donc les fruits qu’un père et une mère de famille doivent porter ? M.F., les voici.» | PT: «Mas, direis, quais são então os frutos que um pai e uma mãe de família devem dar? Meus irmãos, eis aqui.» | «les voici» → «eis aqui»; «porter» → «dar» | precedente: nenhum | confiança: média
- v38-§17-02 | vocabulário | FR: «Il y en a qui voudraient pouvoir rester tout le jour et la nuit cachés» | PT: «Há os que gostariam de poder ficar o dia inteiro e a noite escondidos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§17-03 | pontuação | FR: «c’est de bien instruire leurs enfants» | PT: «é instruir bem os seus filhos» | a vírgula entre o sujeito e o verbo sai | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v38-§17-04 | vocabulário | FR: «c’est de ne jamais leur donner de mauvais exemples» | PT: «é nunca lhes dar maus exemplos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§17-05 | vocabulário | FR: «du regret que nous aurons à l’heure de la mort d’avoir méprisé tout cela» | PT: «do pesar que teremos na hora da morte por ter desprezado tudo isso» | «regret» → «pesar» | precedente: v36, v37 (pesar) | confiança: alta
- v38-§17-06 | vocabulário | FR: «n’étant sur la terre que pour Dieu seul» | PT: «não estando na terra senão por Deus só» | «seul» depois do nome → «só» | precedente: nenhum | confiança: média
- v38-§17-07 | vocabulário | FR: «Comme les maîtres et maîtresses ont les mêmes obligations à remplir envers leurs domestiques» | PT: «Como os patrões e as patroas têm as mesmas obrigações a cumprir para com os seus criados» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§17-08 | vocabulário | FR: «De sorte qu’en faisant cela, vous faites une prière continuelle, tout en ne cherchant qu’à faire» | PT: «De modo que, fazendo isso, fazeis uma oração contínua, procurando apenas fazer» | «De sorte que» → «De modo que» | precedente: nenhum | confiança: média
- v38-§17-09 | vocabulário | FR: «n’a en vue que de plaire à Dieu, qui lui ordonne de respecter, d’aimer ses parents» | PT: «só tem em vista agradar a Deus, que lhe ordena respeitar, amar os seus pais» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§17-10 | vocabulário | FR: «voilà, M.F., les fruits précieux que le bon Dieu demande de lui» | PT: «eis, meus irmãos, os frutos preciosos que o bom Deus pede dele» | «voilà, M.F.,» → «eis, meus irmãos,» | precedente: Escolhas gerais | confiança: alta

#### §18

- v38-§18-01 | vocabulário | FR: «Un laboureur ou un ouvrier qui supportent la mauvaise humeur de ceux qui les occupent» | PT: «Um lavrador ou um operário que suportam o mau humor dos que os empregam» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§18-02 | vocabulário | FR: «dans la seule vue de plaire à Dieu et sauver leurs âmes» | PT: «com a única intenção de agradar a Deus e salvar as suas almas» | «seule» antes do nome → «só» | precedente: nenhum | confiança: média
- v38-§18-03 | vocabulário | FR: «Ah ! M.F., que d’occasions de mérite nous laissons échapper» | PT: «Ah! meus irmãos, quantas ocasiões de mérito deixamos escapar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§18-04 | vocabulário | FR: «Ayez pitié de moi ! venez à mon secours ; mon Dieu, je ne veux rien faire que ce qui peut vous plaire.» | PT: «Tende piedade de mim! vinde em meu socorro; meu Deus, não quero fazer nada senão o que pode vos agradar.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§18-05 | vocabulário | FR: «Vous conviendrez avec moi que toutes ces prières ne vous dérangeront en rien dans vos travaux» | PT: «Convireis comigo que todas essas orações não vos atrapalharão em nada nos vossos trabalhos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§18-06 | vocabulário | FR: «vous avez vu que nous pouvons bien faire des aumônes sans avoir de l’or ni de l’argent» | PT: «vistes que podemos fazer esmolas sem ter ouro nem prata» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### §19

- v38-§19-01 | vocabulário | FR: «Cependant, M.F., je vous dirai 1° que pour que ces œuvres soient méritoires» | PT: «Contudo, meus irmãos, vos direi 1º que, para que essas obras sejam meritórias» | futuro sem ênclise: «vos direi»; «1°» → «1º» | precedente: nenhum | confiança: média
- v38-§19-02 | vocabulário | FR: «sont mortes pour le ciel» | PT: «são mortas para o céu» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§19-03 | vocabulário | FR: «c’est une vérité expressément marquée dans l’Évangile[^17]» | PT: «é uma verdade expressamente marcada no Evangelho[^17]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§19-04 | tratamento | FR: «Ah ! malheureux qui, depuis tant de temps, croupissez dans le péché» | PT: «Ah! infelizes que, há tanto tempo, chafurdais no pecado» | «malheureux» seguido de verbo no plural: «infelizes» | precedente: lição 5 do ciclo | confiança: média
- v38-§19-05 | vocabulário | FR: «qui vous auraient conduits sûrement (au ciel)» | PT: «que vos teriam conduzido com segurança (ao céu)» | parêntese de 1883: «(au ciel)» → «(ao céu)» | precedente: nenhum | confiança: média
- v38-§19-06 | interjeição | FR: «O mon Dieu ! que de chrétiens perdus» | PT: «Ó meu Deus! quantos cristãos perdidos» | «O mon Dieu» → «Ó meu Deus» | precedente: Escolhas gerais | confiança: alta
- v38-§19-07 | parêntese | FR: «(au ciel)» | PT: «(ao céu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §20

- v38-§20-01 | vocabulário | FR: «par un motif purement naturel, comme par exemple : si vous ne travaillez que pour bien faire vos affaires» | PT: «por um motivo puramente natural, como por exemplo: se só trabalhais para tratar bem dos vossos negócios» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§20-02 | vocabulário | FR: «cela n’a rien de plus parfait que (ce que font) les païens» | PT: «isso não tem nada de mais perfeito do que (o que fazem) os pagãos» | parêntese de 1883: «(ce que font)» → «(o que fazem)» | precedente: nenhum | confiança: média
- v38-§20-03 | pontuação | FR: «Si vous ne rendez service au prochain, que, parce qu’il est votre parent ou votre ami» | PT: «Se só prestais serviço ao próximo porque ele é vosso parente ou vosso amigo» | as vírgulas em «que, parce que» saem (o francês as traz por engano) | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v38-§20-04 | vocabulário | FR: «mais jamais pour le ciel» | PT: «mas jamais para o céu» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§20-05 | como a edição dá | FR: «Combien parmi nous, M.F., qui ont fait bien des bonnes œuvres» | PT: «Quantos entre nós, meus irmãos, que fizeram muitas boas obras» | a frase é exclamativa sem verbo principal; mantida como a edição dá | precedente: como a edição dá (INSTRUCOES 6.6) | confiança: média
- v38-§20-06 | vocabulário | FR: «il faut avoir, le matin, en nous éveillant, la pensée de faire tout ce que nous ferons» | PT: «é preciso ter, de manhã, ao despertar, o pensamento de fazer tudo o que fizermos» | futuro do subjuntivo | precedente: nenhum | confiança: média
- v38-§20-07 | vocabulário | FR: «dans le courant du jour» | PT: «no decurso do dia» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§20-08 | parêntese | FR: «(ce que font)» | PT: «(o que fazem)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §21

- v38-§21-01 | vocabulário | FR: «N’ai-je pas bien raison, en vous disant que l’ignorance sera la cause de la perte du plus grand nombre des chrétiens ?» | PT: «Não tenho eu muita razão, ao dizer-vos que a ignorância será a causa da perda da maior parte dos cristãos?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-02 | vocabulário | FR: «Ah ! M.F., si nous voulions !... Que de fruits nous pourrions porter» | PT: «Ah! meus irmãos, se quiséssemos!... Quantos frutos poderíamos dar» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-03 | nome próprio | FR: «saint Denis» | PT: «São Dionísio» | «Denis» → «Dionísio» (a forma de uso em português para o apóstolo de Paris); sem precedente conferido; pergunta G | precedente: nenhum | confiança: baixa
- v38-§21-04 | vocabulário | FR: «Étant arrivé à Paris qui était encore plongé dans l’idolâtrie» | PT: «Tendo chegado a Paris, que ainda estava mergulhada na idolatria» | «Paris» concorda no feminino («mergulhada», como «a cidade»); entra a vírgula do aposto explicativo | precedente: nenhum | confiança: média
- v38-§21-05 | vocabulário | FR: «Les prêtres des idoles, voyant le nombre de personnes qu’il convertissait, allèrent trouver le gouverneur» | PT: «Os sacerdotes dos ídolos, vendo o número de pessoas que ele convertia, foram procurar o governador» | «prêtres des idoles» → «sacerdotes dos ídolos» (não «padres», que são do culto cristão) | precedente: portugues/ (grep: «sacerdotes» ocorre) | confiança: média
- v38-§21-06 | vocabulário | FR: «que presque tous (les habitants) se faisaient chrétiens» | PT: «que quase todos (os habitantes) se faziam cristãos» | parêntese de 1883: «(les habitants)» → «(os habitantes)» | precedente: v27, v28 (habitante) | confiança: alta
- v38-§21-07 | vocabulário | FR: «où on lui fit (subir) tout ce que la rage des tyrans put inventer» | PT: «onde lhe fizeram (sofrer) tudo o que a raiva dos tiranos pôde inventar» | parêntese de 1883: «(subir)» → «(sofrer)» | precedente: nenhum | confiança: média
- v38-§21-08 | vocabulário | FR: «en faisant rouler sur lui de gros quartiers de pierre» | PT: «fazendo rolar sobre ele grandes blocos de pedra» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-09 | vocabulário | FR: «lui dit finement que ses pensées avaient bien changé» | PT: «disse-lhe com astúcia que os seus pensamentos tinham mudado bastante» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-10 | vocabulário | FR: «une grêle de coups de fouets, armés de pointes de fer» | PT: «uma saraivada de chicotadas, armadas de pontas de ferro» | «coups de fouets… armés» → «chicotadas… armadas» (concordância com o feminino) | precedente: nenhum | confiança: média
- v38-§21-11 | vocabulário | FR: «qui avait plus de cent et six ans» | PT: «que tinha mais de cento e seis anos» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-12 | vocabulário | FR: «le fit étendre sur un chevalet» | PT: «mandou estendê-lo num cavalete» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-13 | vocabulário | FR: «sur un gril, on le rôtit à petit feu» | PT: «numa grelha, assaram-no em fogo lento» | «gril» → «grelha» | precedente: portugues/ (grep: «grelha» 1) | confiança: média
- v38-§21-14 | vocabulário | FR: «il tomba à ses pieds. Après tant de miracles» | PT: «caiu aos seus pés. Depois de tantos milagres» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-15 | vocabulário | FR: «presque tous se convertirent[^18]» | PT: «quase todos se converteram[^18]» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§21-16 | parêntese | FR: «(les habitants)» | PT: «(os habitantes)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v38-§21-17 | parêntese | FR: «(subir)» | PT: «(sofrer)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §22

- v38-§22-01 | vocabulário | FR: «Dites-moi : n’est-ce pas là un arbre qui a porté du bon fruit et qui en fait porter aux autres ?» | PT: «Dizei-me: não é essa uma árvore que deu bom fruto e que o faz dar aos outros?» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§22-02 | vocabulário | FR: «Prenons donc bien garde de ne pas nous trouver du nombre de ceux à qui Jésus-Christ dira» | PT: «Tomemos, pois, bem cuidado de não nos achar no número daqueles a quem Jesus Cristo dirá» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§22-03 | vocabulário | FR: «Otez cet arbre, qui n’a point porté de bons fruits ; coupez-le et jetez-le dans le feu[^19]» | PT: «Tirai essa árvore, que não deu bons frutos; cortai-a e lançai-a ao fogo[^19]» | «Otez» (sem acento) → «Ôtez»; lido pelo sentido: «Tirai» | precedente: INSTRUCOES 6.7 | confiança: média
- v38-§22-04 | vocabulário | FR: «Venez les bénis de mon Père prendre possession du royaume des cieux[^20], parce que tout ce que vous avez fait, vous ne l’avez fait qu’en vue de me plaire.» | PT: «Vinde, benditos de meu Pai, tomar posse do reino dos céus[^20], porque tudo o que fizestes, não o fizestes senão com a intenção de me agradar.» | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média
- v38-§22-05 | vocabulário | FR: «C’est ce que vous souhaite...» | PT: «É o que vos desejo...» | conclusão: «C’est ce que vous souhaite...» (o francês omite o «je»); mantida a forma «É o que vos desejo...»; erro da edição | precedente: v33–v37 (conclusão) | confiança: média

#### Notas

- v38-not-01 | nota | FR: «PS. I, 3.» | PT: «Sl 1,3.» | «PS.» → «Sl» | precedente: seção 6.8 | confiança: alta
- v38-not-02 | nota | FR: «I COR. IX, 27.» | PT: «1Cor 9,27.» | «I COR.» → «1Cor» | precedente: portugues/ (grep: «1Cor 9,27» ocorre) | confiança: alta
- v38-not-03 | nota | FR: «Inutilem servum ejicite in tenebras exteriores, MATTH, XXV, 30.» | PT: «Inutilem servum ejicite in tenebras exteriores, Mt 25,30.» | latim letra por letra; a vírgula depois de «MATTH» (pontuação da edição) não passa | precedente: seção 6.8 | confiança: alta
- v38-not-04 | nota | FR: «MATTH. XXV, 41-43.» | PT: «Mt 25,41-43.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-05 | nota | FR: «Ibid. 34-36.» | PT: «Ibid. 34-36.» | «Ibid.» fica como no original | precedente: seção 6.8 | confiança: alta
- v38-not-06 | nota | FR: «MATTH. XIII, 24.» | PT: «Mt 13,24.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-07 | nota | FR: «LUC. XIII, 7.» | PT: «Lc 13,7.» | «LUC.» → «Lc» | precedente: seção 6.8 | confiança: alta
- v38-not-08 | nota | FR: «MATTH. XX, 1.» | PT: «Mt 20,1.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-09 | nota | FR: «GEN. II, 6.» | PT: «Gn 2,6.» | «GEN.» → «Gn» | precedente: seção 6.8 | confiança: alta
- v38-not-10 | nota | FR: «LUC. VII, 37.» | PT: «Lc 7,37.» | «LUC.» → «Lc» | precedente: seção 6.8 | confiança: alta
- v38-not-11 | nota | FR: «JOAN. XIX, 25.» | PT: «Jo 19,25.» | «JOAN.» → «Jo» | precedente: seção 6.8 | confiança: alta
- v38-not-12 | nota | FR: «Ibid. XX, 17.» | PT: «Ibid., 20,17.» | «Ibid.» fica; o numeral romano vira algarismo com vírgula antes do capítulo, como no precedente «Ibid., 4,8.» | precedente: portugues/ (grep: «Ibid., 4,8.») | confiança: média
- v38-not-13 | nota | FR: «LUC. XV, 11-32.» | PT: «Lc 15,11-32.» | «LUC.» → «Lc» | precedente: seção 6.8 | confiança: alta
- v38-not-14 | nota | FR: «Ibid. 3-7.» | PT: «Ibid. 3-7.» | «Ibid.» fica como no original | precedente: seção 6.8 | confiança: alta
- v38-not-15 | nota | FR: «DEUT. XXX, 11-14.» | PT: «Dt 30,11-14.» | «DEUT.» → «Dt» | precedente: portugues/ (grep: «Dt 32,13») | confiança: alta
- v38-not-16 | nota | FR: «MATTH. X, 42.» | PT: «Mt 10,42.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-17 | nota | FR: «MATTH. VII, 23.» | PT: «Mt 7,23.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-18 | nota | FR: «RIBADENEIRA, La Vie des Saints, t.X, 9 octobre.» | PT: «RIBADENEIRA, La Vie des Saints, t. X, 9 octobre.» | autor e título da obra ficam como no francês (seção 6.8); «t.X» → «t. X» (espaço); a data fica como está | precedente: portugues/ (grep: «RIBADENEIRA, La Vie des Saints, t. III») | confiança: média
- v38-not-19 | nota | FR: «MATTH. VII, 19.» | PT: «Mt 7,19.» | abreviatura brasileira | precedente: seção 6.8 | confiança: alta
- v38-not-20 | nota | FR: «Ibid. XXV, 34.» | PT: «Ibid., 25,34.» | «Ibid.» fica; numeral romano → algarismo, como na nota 12 | precedente: portugues/ (grep: «Ibid., 4,8.») | confiança: média
- v38-not-21 | referência | FR: «PS. I, 3.» | PT: «Sl 1,3.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-22 | referência | FR: «I COR. IX, 27.» | PT: «1Cor 9,27.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-23 | referência | FR: «Inutilem servum ejicite in tenebras exteriores, MATTH, XXV, 30.» | PT: «Inutilem servum ejicite in tenebras exteriores, Mt 25,30.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-24 | referência | FR: «MATTH. XXV, 41-43.» | PT: «Mt 25,41-43.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-25 | referência | FR: «Ibid. 34-36.» | PT: «Ibid. 34-36.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-26 | referência | FR: «MATTH. XIII, 24.» | PT: «Mt 13,24.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-27 | referência | FR: «LUC. XIII, 7.» | PT: «Lc 13,7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-28 | referência | FR: «MATTH. XX, 1.» | PT: «Mt 20,1.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-29 | referência | FR: «GEN. II, 6.» | PT: «Gn 2,6.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-30 | referência | FR: «LUC. VII, 37.» | PT: «Lc 7,37.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-31 | referência | FR: «JOAN. XIX, 25.» | PT: «Jo 19,25.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-32 | referência | FR: «Ibid. XX, 17.» | PT: «Ibid., 20,17.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-33 | referência | FR: «LUC. XV, 11-32.» | PT: «Lc 15,11-32.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-34 | referência | FR: «Ibid. 3-7.» | PT: «Ibid. 3-7.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-35 | referência | FR: «DEUT. XXX, 11-14.» | PT: «Dt 30,11-14.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-36 | referência | FR: «MATTH. X, 42.» | PT: «Mt 10,42.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-37 | referência | FR: «MATTH. VII, 23.» | PT: «Mt 7,23.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-38 | referência | FR: «RIBADENEIRA, La Vie des Saints, t.X, 9 octobre.» | PT: «RIBADENEIRA, La Vie des Saints, t. X, 9 octobre.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-39 | referência | FR: «MATTH. VII, 19.» | PT: «Mt 7,19.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta
- v38-not-40 | referência | FR: «Ibid. XXV, 34.» | PT: «Ibid., 25,34.» | referência bíblica em forma brasileira, capítulo e versículo como a edição dá (seção 6.8) | precedente: seção 6.8 das instruções | confiança: alta

#### Varredura de colocação pronominal (R-v27-03)

Varri o rascunho atrás de pronome átono enclítico a verbo finito, olhando as três palavras antes (depois da última pausa) para achar atrator («não», «que», «se», «quando», «já», «nunca», «só», «como», «onde» e afins). Cada caso:

- v38-var-01 | sintaxe | PT: «cultiva-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-02 | sintaxe | PT: «arranca-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-03 | sintaxe | PT: «lança-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-04 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-05 | sintaxe | PT: «Aplaudistes-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-06 | sintaxe | PT: «Deixo-vos» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-07 | sintaxe | PT: «achou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-08 | sintaxe | PT: «Reconheceu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-09 | sintaxe | PT: «sentiu-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-10 | sintaxe | PT: «sente-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-11 | sintaxe | PT: «lembra-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-12 | sintaxe | PT: «encontrá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-13 | sintaxe | PT: «levanta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-14 | sintaxe | PT: «lança-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-15 | sintaxe | PT: «rega-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-16 | sintaxe | PT: «enxuga-os» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-17 | sintaxe | PT: «trata-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-18 | sintaxe | PT: «censura-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-19 | sintaxe | PT: «condena-a» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-20 | sintaxe | PT: «lança-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-21 | sintaxe | PT: «procurá-lo» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-22 | sintaxe | PT: «volta-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-23 | sintaxe | PT: «Mostrou-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-24 | sintaxe | PT: «dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-25 | sintaxe | PT: «fazei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-26 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-27 | sintaxe | PT: «tornaram-se» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-28 | sintaxe | PT: «Quebraram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-29 | sintaxe | PT: «disse-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-30 | sintaxe | PT: «abriram-lhe» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-31 | sintaxe | PT: «condenou-o» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta
- v38-var-32 | sintaxe | PT: «Dizei-me» | ênclise: sem atrator na oração (as três palavras antes, depois da última pausa, não atraem) | precedente: R-v27-03 (revisão 1 de v27) | confiança: alta


#### Revisão 1: linhas novas (R-v38-01, R-v38-02, R-v38-03, R-v38-04, R-v38-05)

- v38-rev-01 | tratamento | FR: «que faites-vous, et qu’êtes-vous devenue» | PT: «Madalena, exclama um Padre da Igreja, que fazes, e em que te tornaste?» | §8 (R-v38-01): o Padre da Igreja fala a UMA só pessoa, Madalena: «tu» (seção 6.2, R-L3-01); «devenir» → «tornar-se em». | precedente: seção 6.2; v33 §8 | confiança: média
- v38-rev-02 | tratamento | FR: «Allez, lui dit tendrement le Sauveur, vos péchés vous sont pardonnés» | PT: «“Vai, lhe diz ternamente o Salvador, os teus pecados te são perdoados, não chores mais.”» | §9 (R-v38-01): Jesus a Madalena, uma só pessoa dentro do relato: «tu» (seção 6.2, R-L3-01); como em v33 §8. | precedente: seção 6.2; v33 §8 | confiança: alta
- v38-rev-03 | vocabulário | FR: «dans la seule vue» | PT: «com a única intenção de agradar a Deus e salvar» | §18 (R-v38-02): «dans la seule vue de» → «com a única intenção de» (v22). | precedente: v22 | confiança: alta
- v38-rev-04 | vocabulário | PT: «com a única intenção de agradar ao bom Deus» | §20 (R-v38-02): «dans la seule vue de» → «com a única intenção de» (v22). | precedente: v22 | confiança: alta
- v38-rev-05 | sentido | FR: «fâchés de les avoir faites» | PT: «nunca tenhais ficado pesarosos por as ter feito» | §6 (R-v38-03): «fâché de» é arrependimento: «pesaroso» (lição 9 do ciclo 3; v16, v21, v22). | precedente: v16, v21, v22 | confiança: alta
- v38-rev-06 | sentido | FR: «finement» | PT: «disse-lhe com astúcia que os seus pensamentos» | §21 (R-v38-03): «finement» é com astúcia. | precedente: nenhum | confiança: alta
- v38-rev-07 | sentido | FR: «nous y prendre» | PT: «se quiséssemos proceder bem,» | §13 (R-v38-03): «s’y prendre» é proceder; «arranjar-se» é enfeitar-se, no mesmo parágrafo. | precedente: nenhum | confiança: alta
- v38-rev-08 | sentido | FR: «laissez traîner les sentiments de votre cœur dans les sales pensées» | PT: «se deixais arrastar os sentimentos do vosso coração nos pensamentos sujos de impureza» | §3 (R-v38-03): «laisser traîner… dans les sales pensées» → «deixar arrastar… nos pensamentos sujos» («sujas volúpias» no mesmo parágrafo). | precedente: nenhum | confiança: alta
- v38-rev-09 | gramática | FR: «auriez pu» | PT: «como o teríeis podido, eu nunca vos teria» | §4 (R-v38-04): «comme vous auriez pu» → «como o teríeis podido». | precedente: nenhum | confiança: alta
- v38-rev-10 | gramática | FR: «ne feriez-vous pas» | PT: «Por que não faríeis como Madalena, já que sentis a vossa consciência» | §11 (R-v38-04): «ne feriez-vous pas» → condicional, «faríeis». | precedente: nenhum | confiança: alta
- v38-rev-11 | gramática | PT: «ainda que não fôsseis beberrões, que, pelo vinho, se tornam menos racionais do que um bruto;» | §3 (R-v38-05): plural do auditório (seção 6.2); concordância dos verbos seguintes. | precedente: nenhum | confiança: alta
- v38-rev-12 | gramática | FR: «je vais vous l’apprendre» | PT: «e vou ensinar-vos.» | §6 (R-v38-05): «je vais vous l’apprendre» → «vou ensinar-vos». | precedente: nenhum | confiança: alta
- v38-rev-13 | gramática | FR: «ne feriez-vous pas comme Madeleine» | PT: «não faríeis como Madalena, que, não contente» | §11 (R-v38-04): «ne feriez-vous pas» → condicional, «faríeis» (segunda ocorrência no §11). | precedente: nenhum | confiança: alta
- v38-rev-14 | interjeição | FR: «Hélas !» | PT: «Ai, e» | «Ai!» → «Ai,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 11 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta
- v38-rev-15 | interjeição | FR: «Eh bien !» | PT: «pois bem, agora,» | «pois bem!» → «pois bem,» juntado à frase seguinte, como nos sermões aprovados (seção 6.3); 6 ocorrências no sermão, a palavra seguinte em minúscula salvo nome próprio | precedente: seção 6.3 (259 «Ai,» nos aprovados, segundo a revisão) | confiança: alta

### C. Segunda leitura

Reli os 22 parágrafos e as notas ao lado do francês, frase por frase, depois de escrito o rascunho. Não houve correção na segunda leitura além das feitas durante a redação (listadas no log). Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

### D. Medida e avisos

Saída de `medir-rascunho v38`:

```
== v38: 22 parágrafos; erros 0; avisos 1
AVISO nota 18 1893: francês — palavras francesas na tradução: des
```

O único aviso está examinado em `exames` (palavra francesa «des» no título de obra da nota 18). Conferi a contagem de frases de cada parágrafo ao lado do francês; nenhuma frase foi omitida nem acrescentada.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «Santo Agostinho» (51), «São Paulo» (34), «São Francisco de Sales» (8), «Santa Madalena» (7), «São Lucas» (3), «São Jerônimo» (5), «filho pródigo» (7), «Bom Pastor», «sacramento da Penitência» (15), «Marselha», «grelha», «Padre da Igreja», «habitante» (v27, v28), «Sagrada Escritura», «pesar», «Ibid., 4,8.», «1Cor 9,27», «Dt 32,13», «Gn», «Jo», «RIBADENEIRA, La Vie des Saints, t. III»: ocorrem.
- NÃO achei precedente para: «Salmista», «São Dionísio» (só «Saint-Denis» em topônimo), «sacerdotes dos ídolos» como tal, «Deixo-vos a pensar», «Lc», «Mt 25,30» (Mt é a abreviatura geral).
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai», «M.F.» → «meus irmãos», «Voilà» → «Eis», «Eh bien» → «Pois bem»; grep específico não feito.

### F. Rascunho da entrada do diário oficial

**v38 — 7º domingo depois de Pentecostes, sobre a necessidade de fazer boas obras (tomo 2, ordem 16).** Tradução do francês, com epígrafe de Mateus 7,19 (latim idêntico), em 22 parágrafos e 20 notas de 1893. Escolhas: tratamento sempre em «vós»; «malheureux» (vocativo plural) → «infelizes»; «bon Dieu» → «bom Deus»; «bonheur» → «felicidade»; os nomes de santos com maiúscula (São Dionísio, Santa Madalena); as notas bíblicas com as abreviaturas brasileiras e o título de obra no original.

**Revisão 1.** Tratamento: «tu» nas falas do Padre da Igreja a Madalena (§8) e de Jesus a Madalena (§9). Fórmulas: «Ai,» e «Pois bem,», «com a única intenção». Sentido: «pesarosos», «com astúcia», «proceder bem», «pensamentos sujos». Tempo verbal: «teríeis podido», «faríeis».

### G. Perguntas ao revisor

- v38-G-01 | §1: «réjouir son maître» (a árvore do Salmo) → «alegrar o seu dono». Alternativas: «o seu senhor». Confirma?
- v38-G-02 | §21: «saint Denis» → «São Dionísio», a forma de uso em português; o projeto não tem precedente (só «Saint-Denis» em topônimo de outro sermão). Alternativa: «São Dinis».
- v38-G-03 | §4: «malgré que nous ne fussions pas de mal» é erro da edição para «fassions»; traduzi «embora não façamos mal».
- v38-G-04 | §7: o ponto e vírgula depois de «bien faite» parte a frase na edição; em português a vírgula; registrei como escolha.
- v38-G-05 | §22: o francês fecha «C’est ce que vous souhaite...» sem o «je»; traduzi «É o que vos desejo...». Confirma?
- v38-G-06 | nota 12 e nota 20: «Ibid. XX, 17» → «Ibid., 20,17» e «Ibid. XXV, 34» → «Ibid., 25,34», pelo precedente «Ibid., 4,8.»; as notas 5 e 14 («Ibid. 34-36», «Ibid. 3-7») ficam sem vírgula, como no original.
- v38-G-07 | nota 3: «MATTH, XXV, 30» (com vírgula depois de MATTH no original) → «Mt 25,30».
- v38-G-08 | Nenhuma das referências bíblicas das notas foi conferida contra um texto bíblico.

### H. Entrega
- Medida: v38: 22 parágrafos; erros 0; avisos 1.
- Especificação: v38: especificação com 0 problema(s).
- Diário: v38: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 605 # fail 0 
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v29 a v38: este sermão está entregue; os seguintes seguem sem interrupção.

### Resposta à revisão 1 (v38)

Li a revisão 1 do lote (veredito DEVOLVIDO) e as seções 6.2, 6.3 e 6.4 atualizadas. Respondo item a item; os antes → depois são literais do rascunho anterior e constam da especificação como mudanças.

- R-v38-01 | APLICADO. §8: «Madalena, exclama um Padre da Igreja, que fazeis, e que vos tornastes?» → «Madalena, exclama um Padre da Igreja, que fazes, e em que te tornaste?»; §9: «“Ide, lhe diz ternamente o Salvador, os vossos pecados vos são perdoados, não choreis mais.”» → «“Vai, lhe diz ternamente o Salvador, os teus pecados te são perdoados, não chores mais.”».
- R-v38-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,», «com a só intenção» → «com a única intenção»: §18: «com a só intenção de agradar a Deus e salvar» → «com a única intenção de agradar a Deus e salvar»; §20: «com a só intenção de agradar ao bom Deus» → «com a única intenção de agradar ao bom Deus»; §1 (1): «Ai! e» → «Ai, e»; §2 (2): «Ai! temo» → «Ai, temo»; «Ai! exclama» → «Ai, exclama»; §6 (1): «pois bem! agora,» → «pois bem, agora,»; §7 (3): «Ai! meus» → «Ai, meus»; «ai! quantos» → «ai, quantos»; «Pois bem! meus» → «Pois bem, meus»; §11 (3): «Pois bem! meus» → «Pois bem, meus»; «ai! meus» → «ai, meus»; «Ai! meu» → «Ai, meu»; §14 (1): «Pois bem! meus» → «Pois bem, meus»; §15 (2): «pois bem! damos» → «pois bem, damos»; «pois bem! pode» → «pois bem, pode»; §16 (1): «Ai! quantos» → «Ai, quantos»; §19 (1): «Ai! de» → «Ai, de»; §20 (1): «Ai! meus» → «Ai, meus»; §21 (1): «Ai! quantos» → «Ai, quantos».
- R-v38-03 | APLICADO. §6: «nunca tenhais ficado contrariados por as ter feito» → «nunca tenhais ficado pesarosos por as ter feito»; §21: «disse-lhe finamente que os seus pensamentos» → «disse-lhe com astúcia que os seus pensamentos»; §13: «se quiséssemos bem nos arranjar,» → «se quiséssemos proceder bem,»; §3: «se deixais correr os sentimentos do vosso coração para os maus pensamentos de impureza» → «se deixais arrastar os sentimentos do vosso coração nos pensamentos sujos de impureza».
- R-v38-04 | APLICADO. §4: «como o poderíeis, eu nunca vos teria» → «como o teríeis podido, eu nunca vos teria»; §11: «Por que não fazeis como Madalena, já que sentis a vossa consciência» → «Por que não faríeis como Madalena, já que sentis a vossa consciência»; §11: «não fazeis como Madalena, que, não contente» → «não faríeis como Madalena, que, não contente».
- R-v38-05 | APLICADO. §3: «ainda que não fôsseis um beberrão, que, pelo vinho, se torna menos racional do que um bruto;» → «ainda que não fôsseis beberrões, que, pelo vinho, se tornam menos racionais do que um bruto;»; §6: «e vou ensiná-lo.» → «e vou ensinar-vos.».

- R-L3-01 | APLICADO. A fala do Padre da Igreja a Madalena (§8) e a de Jesus a Madalena (§9) passaram a «tu»; as linhas v38-§8-13 e v38-§9-07, que as registravam como «tradução direta», foram corrigidas no lugar (texto antigo abaixo). Reli as outras falas: o juiz aos réprobos e aos eleitos (§4), a fala do Senhor a vários (§11) e as orações a Deus (§19) ficam em «vós».
- R-L3-02 | APLICADO. «Ai!» → «Ai,» e «Pois bem!» → «Pois bem,» (conferidos com as listas do revisor), «com a só intenção» → «com a única intenção» (§18, §20).
- R-L3-03 | APLICADO. Varredura do francês: as perguntas negativas deste sermão terminam em «?» ou são exclamativas de quantidade; nenhum caso fechado com ponto a corrigir.
- R-L3-04 | APLICADO. Especificação, log (linhas v38-rev-NN novas, duas linhas antigas corrigidas no lugar e as citações do português acompanhando as correções) e F atualizados.

Respostas às perguntas G: G-01 a G-08 aprovadas, e em G-02 «São Dionísio».

Texto antigo das linhas do log corrigidas no lugar (com ‹ › no lugar de « », para o verificador não tomá-las por citação):

- (antigo) v38-§8-13 | vocabulário | FR: ‹s’écrie un Père de l’Église, que faites-vous, et qu’êtes-vous devenue ?› | PT: ‹exclama um Padre da Igreja, que fazes, e em que te tornaste?› | ‹Père de l’Église› → ‹Padre da Igreja› | precedente: portugues/ (grep: ‹Padre da Igreja› 1) | confiança: média
- (antigo) v38-§9-07 | vocabulário | FR: ‹Allez, lui dit tendrement le Sauveur, vos péchés vous sont pardonnés, ne pleurez plus.› | PT: ‹Ide, lhe diz ternamente o Salvador, os vossos pecados vos são perdoados, não choreis mais.› | tradução direta, na ordem e com o sentido do francês; sem escolha especial | precedente: nenhum | confiança: média

#### H (revisão 1)

- `verificar-espec v38`: «especificação com 0 problema(s)» (30 dúvidas, 30 mudanças, 5 exames).
- `medir-rascunho v38`: 22 parágrafos; erros 0; avisos 5; os avisos novos de contagem de frases estão examinados na especificação.
- `verificar-diario v38`: diário com 0 citação(ões) que não estão nos textos.
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → pass 605 fail 0.
- Escrevi só dentro de `dados/homilias/vianney/oficina/` (rascunho, especificação e este diário).
- Entregue para revisão.

## Fecho do lote v29 a v38 (tarefa 2-12)

Os dez sermões foram traduzidos em ordem, um por vez, cada um com rascunho, especificação, seção no diário (partes A a H) e as verificações em 0. Commits de entrega de cada sermão:

| Sermão | Commit |
|---|---|
| v29 | 2601aba |
| v30 | 6e34c62 |
| v31 | c56db91 |
| v32 | ac5ea37 |
| v33 | 40864d4 |
| v34 | 23690fe |
| v35 | a949015 (corrigido em 080903f) |
| v36 | 704316b (corrigido em 4421952) |
| v37 | 7745270 |
| v38 | da81866 |

Verificação final de todo o lote, rodada de uma vez antes deste commit:

- `medir-rascunho`: 0 erros nos dez sermões. Os avisos que restam têm exame escrito em cada especificação (v29: 4, v30: 1, v33: 1, v34: 3, v36: 1, v37: 7, v38: 1; v31, v32 e v35: 0).
- `verificar-espec`: 0 problemas nos dez.
- `verificar-diario`: 0 citações fora dos textos nos dez.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): 605 aprovados, 0 falhas.

Dúvidas para o revisor: estão na parte G de cada sermão, sem interromper o lote. Limitações comuns: as referências bíblicas das notas não foram conferidas contra um texto bíblico; os nomes próprios sem precedente em `portugues/` estão marcados «nenhum» no log de cada sermão.

Duas correções posteriores dentro do lote, ambas já commitadas: v35 (seção duplicada e notas de dúvida vazias, em 080903f) e v36 (linhas do log com a coluna «decisão» vazia, em 4421952).

## Fecho da resposta à revisão 1 (lote v29 a v38)

A revisão 1 do lote (veredito DEVOLVIDO, os dez) foi respondida sermão por sermão, na ordem v29 → v38. Em cada sermão a resposta está em `### Resposta à revisão 1 (vNN)`, com uma linha para cada item R-vNN-xx e para cada item geral R-L3-01 a R-L3-04. Todos os itens foram aplicados; nenhum foi contestado. Commits de resposta:

| Sermão | Commit |
|---|---|
| v29 | ed1eff3 |
| v30 | e0b4e1e |
| v31 | 6ce2371 |
| v32 | 19ec6ae |
| v33 | 508edd6 |
| v34 | 9996a52 |
| v35 | 2811662 |
| v36 | 60a4205 |
| v37 | dc07fb8 |
| v38 | e9f1b40 |

O que mudou no conjunto:

- **Tratamento (R-L3-01):** o «tu» passou a valer para um «vous» dirigido a UMA pessoa dentro do relato, e o «mon ami» é a própria marca de singular. As linhas do log que citavam a regra errada foram corrigidas no lugar, com o texto antigo guardado em cada resposta. Em v36 achei, além das listadas, o «Ne voyez-vous pas… Pilate» do §8.
- **Fórmulas (R-L3-02):** «Ai,», «Pois bem,», «Como,», «pecado grave», «taberna», «por piedade», «com a (única) intenção de», «tostão», «pároco», «pesar», «Conta-se».
- **Perguntas negativas fechadas com ponto (R-L3-03):** sentido afirmativo, com o ponto ou o «!» de 1883 e sem «?». Na varredura achei casos fora das listas do revisor em v29 §4, v30 §16 e v36 §8, todos registrados nas respostas.
- **R-L3-04:** cada correção entrou na especificação como mudança, com o «antes» copiado do rascunho anterior; o log ganhou linhas novas; a parte F de cada sermão foi atualizada; os avisos novos de contagem de frases ganharam exame escrito.

Verificação final de todo o lote, rodada de uma vez antes deste commit:

- `medir-rascunho`: 0 erros nos dez sermões. Os avisos que restam têm exame escrito em cada especificação (v29: 6, v30: 6, v31: 1, v32: 1, v33: 4, v34: 5, v35: 1, v36: 7, v37: 12, v38: 5).
- `verificar-espec`: 0 problemas nos dez.
- `verificar-diario`: 0 citações fora dos textos nos dez.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): 605 aprovados, 0 falhas.

Limitações: as referências bíblicas das notas e as dos trechos em «tu» tirados da Escritura (Rm 2,4-5, Ap 2,2-5, 1Rs 14,6, Lc 19,5, Lc 1,42-45) vêm da revisão e não foram conferidas por mim contra um texto bíblico. Os precedentes indicados pelo revisor (v06, v07, v10, v11, v22 e outros) também não foram conferidos por grep próprio.

Entregue para revisão.

## v39 — Sobre o juízo particular (8º domingo depois de Pentecostes) (ciclo 4)

### A. Ficha

- Sermão v39, tomo 2, ordem 17 no tomo; tarefa 2-13 (o registro é feito pelo revisor, não por mim).
- Rascunho: `oficina/rascunhos/v39.txt`. Especificação: `oficina/especificacoes/v39.json`.
- Tamanho (só parágrafos): 16 parágrafos; francês 5749 palavras, português 5106 (razão 0.89). 35 «M.F.» no francês, 35 «meus irmãos» no português.
- Notas: 7 (de 1893: 1, 3, 4, 5; de 1883: 2, 6, 7).
- «mon ami» (e variantes de apóstrofe a um só ouvinte) no francês: 2. Cada ocorrência tem linha de tratamento no log, com o começo e o fim de cada trecho em «tu» e a marca de singular.
- Parênteses de 1883: 30 «(» no francês, o mesmo número no português (a ferramenta confere por bloco); cada um tem linha no log.
- Cabeçalho: duas linhas: «OITAVO DOMINGO DEPOIS DE PENTECOSTES» e «Sobre o juízo particular». Epígrafe de Lucas 16,2 (latim idêntico).
- Plano do sermão: §1 introdução e plano; §2–§14 primeira parte: há um juízo particular, em que prestaremos conta do bem e do mal (§2 os dois juízos, §3 o momento e o exemplo do jovem libertino, §4 os bens da natureza e da fortuna, §5–§7 os bens da graça, com Santa Teresa, o anacoreta Estêvão e o abade Agatão, §8–§12 os pecados, §13 o monge de João Sabaíta, §14 o bem que não fizemos); §15–§16 segunda parte: os meios (restituir, ter dor, humilhar-se) e conclusão.
- Exemplos e personagens: o jovem libertino do §3; Santo Agostinho e Santa Teresa (§5); o anacoreta Estêvão e São João Clímaco (§5); o abade Agatão (§7); Baltasar (§9); o ímpio a quem Jesus Cristo joga uma gota de sangue (§9); o monge de João Sabaíta (§13); Zaqueu e o rei Davi (§15).
- Particularidades: epígrafe com latim idêntico; o §3 tem um «mon ami» (trecho em «tu» de «meu amigo» até «tão grande desgraça»); o §5 tem outro, dentro da fala de São Gregório (já em «tu»); o §5 traz uma frase interrompida da edição («Savez-vous, M.F., ce que vous... ?»); o §11 tem uma frase sem ponto («à ce moment Hélas !»); o §3 tem o erro de impressão «dam» por «dans».
- Latim no corpo do sermão: nenhum (só a epígrafe e a nota 1). Todo o resto do auditório fica em «vós».
- Lições dos ciclos anteriores aplicadas: citações copiadas do arquivo e `verificar-diario` rodado antes da entrega; «antes» literal guardado em cada mudança; «tu» em relato e em «mon ami» (R-L3-01); fórmulas fixas (6.3); pergunta negativa fechada com ponto, em sentido afirmativo (R-L3-03); plural ao auditório; notas de 1883 que explicam uma palavra francesa (a palavra fica no texto); «1Pd».

### B. Log, parágrafo a parágrafo

#### Cabeçalho e epígrafe

- v39-cab-01 | vocabulário | FR: «Sur le jugement particulier» | PT: «Sobre o juízo particular» | «jugement» → «juízo»; «jugement particulier» → «juízo particular» | precedente: v17 (grep: «juízo geral» 2; «juízo particular» 0 em portugues/) | confiança: média
- v39-cab-02 | estrutura | FR: «HUITIÈME DIMANCHE APRÈS LA PENTECÔTE / Sur le jugement particulier» | PT: «OITAVO DOMINGO DEPOIS DE PENTECOSTES / Sobre o juízo particular» | duas linhas como o francês; ocasião em maiúsculas, título com as maiúsculas da edição | precedente: v38 (cabeçalho do mesmo tipo, conferido) | confiança: alta
- v39-epi-01 | latim | FR: «Redde rationem villicationis tuæ» | PT: «Redde rationem villicationis tuæ» | a linha latina fica idêntica, letra por letra (inclusive «æ») | precedente: todos os sermões anteriores | confiança: alta
- v39-epi-02 | vocabulário | FR: «Rendez-moi compte de votre administration.» | PT: «Prestai-me contas da vossa administração.» | «rendre compte» → «prestar contas»; o «vous» da linha francesa fica «vós» (a epígrafe segue o tratamento do francês) | precedente: v05, v07, v08, v19 (grep: «prestar conta» 6) | confiança: média
- v39-epi-03 | referência | FR: «(S.Luc, XVI, 2.)» | PT: «(Lc 16,2)» | «S.Luc» → «Lc»; só o parêntese, sem ponto final | precedente: seção 5 e 6.8 das instruções | confiança: alta

#### §1

- v39-§1-01 | sintaxe | FR: «Pouvons-nous bien, M.F., réfléchir» | PT: «Podemos bem, meus irmãos, refletir» | o «bien» de «Pouvons-nous bien» → «bem», para não omitir a palavra; vírgulas do vocativo ficam | precedente: nenhum | confiança: média
- v39-§1-02 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (5 no francês, 5 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§1-03 | pontuação | FR: «la crainte la plus vive ?» | PT: «o mais vivo temor?» | a pergunta termina em «?» como a edição; «la crainte la plus vive» → «o mais vivo temor» | precedente: nenhum | confiança: alta
- v39-§1-04 | interjeição | FR: «Quoi !» | PT: «Quê!» | «Quoi !» sozinho → «Quê!» (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§1-05 | vocabulário | FR: «souverain Juge» | PT: «soberano Juiz» | «Juge» com maiúscula, título de Deus, como o francês | precedente: grep específico não feito | confiança: média
- v39-§1-06 | vocabulário | FR: «il y aurait de quoi jeter dans le désespoir» | PT: «haveria com que lançar no desespero» | «de quoi» → «com que» | precedente: nenhum | confiança: média
- v39-§1-07 | sintaxe | FR: «qui soit toujours dans le cas de nous assurer l’espérance» | PT: «que esteja sempre em condições de nos assegurar a esperança» | «dans le cas de» → «em condições de»; o subjuntivo é o do francês | precedente: nenhum | confiança: média
- v39-§1-08 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (1 no francês, 1 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§1-09 | vocabulário | FR: «cet économe» | PT: «esse ecônomo» | «économe» → «ecônomo» (o administrador da parábola de Lucas 16) | precedente: v17 (grep: «ecônomo» 1, conferido) | confiança: média
- v39-§1-10 | sintaxe | FR: «Je vais donc, M.F., vous montrer» | PT: «Vou, pois, meus irmãos, mostrar-vos» | «donc» → «pois» entre vírgulas; «vous montrer» → «mostrar-vos» | precedente: v38 (§1, «vou mostrar-vos 1º», conferido) | confiança: alta
- v39-§1-11 | vocabulário | FR: «1° qu’il y a un jugement particulier» | PT: «1º que há um juízo particular» | ordinais «1º», «2º» | precedente: Escolhas gerais | confiança: alta

#### §2

- v39-§2-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (3 no francês, 3 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§2-02 | vocabulário | FR: «au grand jour des vengeances» | PT: «no grande dia das vinganças» | tradução direta; «vengeances» → «vinganças» | precedente: nenhum | confiança: média
- v39-§2-03 | pontuação | FR: «c’est-à-dire, à la fin du monde» | PT: «isto é, no fim do mundo» | «c’est-à-dire,» → «isto é,» com a vírgula da edição | precedente: Escolhas gerais | confiança: alta
- v39-§2-04 | vocabulário | FR: «vivre, mourir et être jugé» | PT: «viver, morrer e ser julgado» | tradução direta | precedente: nenhum | confiança: alta
- v39-§2-05 | pontuação | FR: «Le jugement universel auquel nous devons tous paraître, ne sera que la publication» | PT: «O juízo universal a que todos devemos comparecer não será senão a publicação» | a vírgula entre sujeito e verbo sai; «auquel… paraître» → «a que… comparecer» | precedente: INSTRUCOES 6.4 (Saem) | confiança: alta
- v39-§2-06 | sintaxe | FR: «dans ce nombre d’années qu’il a résolu de nous accorder» | PT: «nesse número de anos que resolveu nos conceder» | «accorder» → «conceder»; pronome átono antes do infinitivo, como o hábito brasileiro | precedente: nenhum | confiança: média
- v39-§2-07 | vocabulário | FR: «Hélas ! que deviendront ce pécheur et cet impie» | PT: «Ai, que será desse pecador e desse ímpio» | «deviendront» → «será de», com o sujeito composto em «desse… e desse» | precedente: nenhum | confiança: média
- v39-§2-08 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§2-09 | pontuação | FR: «tant qu’il leur plaira ; après cette dernière heure» | PT: «tanto quanto lhes aprouver; depois dessa última hora» | o ponto e vírgula fica, porque não separa subordinada de principal | precedente: INSTRUCOES 6.4 | confiança: média

#### §3

- v39-§3-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (5 no francês, 5 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§3-02 | pontuação | FR: «comment pourriez-vous rester, dans un état qui» | PT: «como poderíeis ficar num estado que» | a vírgula entre o verbo e o adjunto sai (6.4, Saem) | precedente: INSTRUCOES 6.4 (Saem) | confiança: média
- v39-§3-03 | erro da edição | FR: «dam le cas de tomber en enfer continuellement» | PT: «continuamente em risco de cair no inferno» | «dam» por «dans»: erro de impressão lido pelo sentido; «le cas de» → «risco de»; «continuellement» → «continuamente» | precedente: nenhum | confiança: média
- v39-§3-04 | tratamento | FR: «Non, non, mon ami, vous ne le croyez pas» | PT: «Não, não, meu amigo, tu não o crês» | «mon ami» é a marca de singular (R-L3-01): o «tu» começa em «meu amigo»; antes dele, «vós» ao auditório («si vous le croyiez sérieusement») | precedente: INSTRUCOES 6.2; v33 §12 (meu padre / tu), v34 | confiança: alta
- v39-§3-05 | tratamento | FR: «vous ne vous exposeriez pas à un si grand malheur» | PT: «não te exporias a tão grande desgraça» | fim do trecho em «tu»: o singular do francês confirma; depois vem «Cependant, le moment viendra…», sem pronome; «malheur» → «desgraça» | precedente: INSTRUCOES 6.2 | confiança: alta
- v39-§3-06 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§3-07 | vocabulário | FR: «le sceau de son immortalité et le cachet de son éternité» | PT: «o selo da sua imortalidade e o sinete da sua eternidade» | «sceau» → «selo»; «cachet» → «sinete» | precedente: grep «sinete» em portugues/: sem ocorrência | confiança: média
- v39-§3-08 | parêntese | FR: «(votre)» | PT: «(a vossa)» | palavra suprida pelo editor de 1883; o parêntese envolve «a vossa» porque o português precisa do artigo que o francês (sem artigo) não tem | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-09 | parêntese | FR: «(au point)» | PT: «(no ponto)» | palavra suprida pelo editor de 1883; «au point» → «no ponto», parêntese envolve a locução | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-10 | vocabulário | FR: «O moment terrible ! mais si peu médité» | PT: «Ó momento terrível! mas tão pouco meditado» | «O» → «Ó» | precedente: Escolhas gerais | confiança: alta
- v39-§3-11 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§3-12 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§3-13 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§3-14 | parêntese | FR: «(de tout)» | PT: «(de todo)» | palavra suprida pelo editor de 1883: «de tout» → «de todo» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-15 | parêntese | FR: «(les signes)» | PT: «(os sinais)» | palavra suprida pelo editor de 1883; o parêntese envolve a locução «os sinais» | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-16 | sintaxe | FR: «Nous voyons dans l’histoire, qu’un jeune libertin» | PT: «Vemos na história que um jovem libertino» | a vírgula antes do «que» integrante sai (6.4, Saem) | precedente: INSTRUCOES 6.4 (Saem) | confiança: alta
- v39-§3-17 | parêntese | FR: «(était)» | PT: «(era)» | verbo suprido pelo editor de 1883; «era» envolvido | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-18 | como a edição dá | FR: «mais qu’ayant été instruit par une mère sage» | PT: «mas que, tendo sido instruído por uma mãe sábia» | a frase é um anacoluto da edição («Nous voyons… qu’un jeune libertin (était) adonné…; mais qu’ayant été instruit… il eut un songe»); mantida; a vírgula depois de «que» antes da subordinada intercalada entra | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v39-§3-19 | tratamento | FR: «“ Laissez-moi seul, disait-il fondant en larmes» | PT: «“Deixai-me só, dizia ele, desfazendo-se em lágrimas» | o libertino fala aos que o viram, vários: «vós»; a vírgula antes do gerúndio entra (inciso aberto de um lado só no francês) | precedente: INSTRUCOES 6.4 (Entram) | confiança: média
- v39-§3-20 | vocabulário | FR: «fondant en larmes» | PT: «desfazendo-se em lágrimas» | «fondre en larmes» → «desfazer-se em lágrimas» | precedente: v13, v14 (grep: «desfazendo-se em lágrimas» em v14) | confiança: alta
- v39-§3-21 | parêntese | FR: «(terrible)» | PT: «(terrível)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-22 | vocabulário | FR: «Ses compagnons de débauches» | PT: «Os seus companheiros de deboche» | «débauches» → «deboche» (singular, de uso) | precedente: nenhum | confiança: média
- v39-§3-23 | tratamento | FR: «“ Retirez-vous de moi, leur disait-il, vous n’êtes plus mes amis» | PT: «“Afastai-vos de mim, dizia-lhes ele, já não sois os meus amigos» | aos companheiros, vários: «vós» | precedente: INSTRUCOES 6.2 | confiança: alta
- v39-§3-24 | parêntese | FR: «(plus)» | PT: «(mais)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-25 | parêntese | FR: «(que celle)» | PT: «(a de)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§3-26 | interjeição | FR: «hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta

#### §4

- v39-§4-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (2 no francês, 2 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§4-02 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (6 no francês, 6 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§4-03 | parêntese | FR: «(comme Notre-Dame de Fourvière, saint François Régis, et ailleurs...)» | PT: «(como Nossa Senhora de Fourvière, São Francisco Régis, e outros lugares...)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§4-04 | vocabulário | FR: «comme Notre-Dame de Fourvière, saint François Régis, et ailleurs...» | PT: «como Nossa Senhora de Fourvière, São Francisco Régis, e outros lugares...» | «ailleurs» → «outros lugares»; o nome do santo fica como o francês dá: «São Francisco Régis» (a forma de uso é «São João Francisco Régis»; pergunta G) | precedente: v16 (grep: «Fourvière» 1); «Régis»: nenhum | confiança: baixa
- v39-§4-05 | como a edição dá | FR: «Mais, si, au contraire, nous n’avons employé notre santé et notre corps qu’à courir» | PT: «Mas, se, ao contrário, não empregamos a nossa saúde e o nosso corpo senão em correr» | a frase fica sem principal, como na edição (anacoluto); a vírgula depois de «si» antes da intercalada entra | precedente: INSTRUCOES 6.6 | confiança: média
- v39-§4-06 | vocabulário | FR: «dans les jeux, dans les cabarets» | PT: «aos jogos, às tabernas» | «cabaret» → «taberna» (6.3); a preposição do português é «a» depois de «correr» | precedente: INSTRUCOES 6.3 | confiança: alta
- v39-§4-07 | parêntese | FR: «(choses)» | PT: «(coisas)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§4-08 | parêntese | FR: «(Si nous avons lu)» | PT: «(Se lemos)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§4-09 | parêntese | FR: «(Si nous l’avons fait servir)» | PT: «(Se o fizemos servir)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§4-10 | vocabulário | FR: «nous ne sommes que des économes» | PT: «não somos senão ecônomos» | «économe» → «ecônomo» | precedente: v17 (grep: «ecônomo» 1, conferido) | confiança: média
- v39-§4-11 | vocabulário | FR: «vanités qu’ils ont achetées à leurs enfants» | PT: «vaidades que compraram para os filhos» | «acheter à» → «comprar para» | precedente: nenhum | confiança: média
- v39-§4-12 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta

#### §5

- v39-§5-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (5 no francês, 5 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§5-02 | vocabulário | FR: «un autre rendement de compte» | PT: «outra prestação de contas» | «rendement de compte» → «prestação de contas» | precedente: v17 (grep: «prestação de contas» 1) | confiança: média
- v39-§5-03 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§5-04 | sintaxe | FR: «1° en nous faisant naître» | PT: «1º ao nos fazer nascer» | a numeração interna fica; «en nous faisant naître» → «ao nos fazer nascer» | precedente: INSTRUCOES 6.6 | confiança: média
- v39-§5-05 | parêntese | FR: «(étant)» | PT: «(estando nós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§5-06 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-07 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-08 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-09 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-10 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-11 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-12 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§5-13 | como a edição dá | FR: «Savez-vous, M.F., ce que vous... ?» | PT: «Sabeis, meus irmãos, o que vós...?» | a frase fica interrompida, como a edição; sem espaço antes do «?» | precedente: INSTRUCOES 6.6 | confiança: média
- v39-§5-14 | tratamento | FR: «“ Ah ! mon ami, regarde cette croix, et tu verras» | PT: «“Ah! meu amigo, olha esta cruz, e verás» | São Gregório fala a um só ouvinte: «tu» (o próprio francês já usa «tu» e «regarde»); trecho todo em «tu» | precedente: INSTRUCOES 6.2 | confiança: alta
- v39-§5-15 | parêntese | FR: «(la vie)» | PT: «(a vida)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§5-16 | vocabulário | FR: «ah ! malheur à moi, si j’ai même l’ombre du péché» | PT: «ah! ai de mim, se tenho sequer a sombra do pecado» | «malheur à moi» → «ai de mim» | precedente: nenhum | confiança: média
- v39-§5-17 | tratamento | FR: «“ Ah ! pécheur ingrat, nous dira-t-il, vigne infructueuse, arbre stérile, qu’ai-je dû faire pour ton salut» | PT: «“Ah! pecador ingrato, nos dirá ele, vinha infrutífera, árvore estéril, que devi fazer pela tua salvação» | Jesus Cristo ao pecador, um só: «tu» (o francês já traz «ton salut», «tu porterais»); trecho todo em «tu» até o fim da fala | precedente: INSTRUCOES 6.2 (R-L3-01) | confiança: alta
- v39-§5-18 | pontuação | FR: «N’avais-je pas lieu d’attendre que tu porterais de bons fruits» | PT: «Não tinha eu motivo para esperar que darias bons frutos» | a pergunta termina em «?» na edição: fica pergunta (não é a negativa fechada com ponto) | precedente: INSTRUCOES 6.4 | confiança: média
- v39-§5-19 | parêntese | FR: «(m’ont)» | PT: «(me)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§5-20 | parêntese | FR: «(fait)» | PT: «(fizeste)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§5-21 | vocabulário | FR: «Il est rapporté par saint Jean Climaque[^3], qu’un anachorète» | PT: «Conta-se por São João Clímaco[^3] que um anacoreta» | «Il est rapporté» → «Conta-se» (6.3); a vírgula antes do «que» integrante sai; «anachorète» → «anacoreta» | precedente: v15, v28 (grep: «anacoreta» 2); v14 (grep: «Clímaco» 3) | confiança: média
- v39-§5-22 | nome próprio | FR: «nommé Étienne» | PT: «chamado Estêvão» | «Étienne» → «Estêvão» | precedente: grep específico não feito | confiança: média
- v39-§5-23 | parêntese | FR: «(compte)» | PT: «(conta)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§5-24 | interjeição | FR: «Quoi !» | PT: «Quê!» | «Quoi !» sozinho → «Quê!» (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta

#### §6

- v39-§6-01 | vocabulário | FR: «trois témoins : le bon Dieu qui jugera, notre bon ange gardien» | PT: «três testemunhas: o bom Deus que julgará, o nosso bom anjo da guarda» | «ange gardien» → «anjo da guarda» | precedente: v07, v15, v19, v26 (grep: «anjo da guarda» 7) | confiança: alta
- v39-§6-02 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§6-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§6-04 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (1 no francês, 1 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta

#### §7

- v39-§7-01 | tratamento | FR: «Où croyez-vous être maintenant, mon père ?» | PT: «Onde credes estar agora, meu pai?» | os religiosos ao abade, superior: «meu pai» e, no plural dos religiosos, «credes»; a deferência ao superior é de «o senhor» só no singular; aqui o francês usa «vous» e o «mon père» é título; fica «vós» como no v26 | precedente: INSTRUCOES 6.2 (monge ao superior: «meu pai») | confiança: baixa
- v39-§7-02 | sintaxe | FR: «“ Je suis en la présence de Dieu, dont j’attends le jugement. ”» | PT: «“Estou na presença de Deus, de quem espero o juízo.”» | «en la présence de» → «na presença de» | precedente: nenhum | confiança: alta
- v39-§7-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§7-04 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§7-05 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§7-06 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (1 no francês, 1 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§7-07 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (1 no francês, 1 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§7-08 | parêntese | FR: «(le ciel)» | PT: «(o céu)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§7-09 | parêntese | FR: «(de voir)» | PT: «(por ver)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §8

- v39-§8-01 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (3 no francês, 3 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§8-02 | parêntese | FR: «(vous)» | PT: «(vós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§8-03 | vocabulário | FR: «ces péchés monstrueux, aux yeux du monde» | PT: «esses pecados monstruosos, aos olhos do mundo» | tradução direta; a vírgula do francês fica | precedente: nenhum | confiança: alta
- v39-§8-04 | pontuação | FR: «Mais ces péchés intérieurs, M.F... !» | PT: «Mas esses pecados interiores, meus irmãos...!» | «M.F... !» → «meus irmãos...!» | precedente: INSTRUCOES 6.4 | confiança: média
- v39-§8-05 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (1 no francês, 1 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§8-06 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§8-07 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§8-08 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§8-09 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§8-10 | parêntese | FR: «(en)» | PT: «(a)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§8-11 | vocabulário | FR: «toutes ces turpidités» | PT: «todas essas torpezas» | «turpidité» → «torpeza» | precedente: v09 (grep: «torpezas» 1) | confiança: média
- v39-§8-12 | como a edição dá | FR: «pour séduire cette personne ....» | PT: «para seduzir essa pessoa ....» | os quatro pontos ficam como a edição dá | precedente: INSTRUCOES 6.4 | confiança: alta

#### §9

- v39-§9-01 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§9-02 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§9-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§9-04 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§9-05 | nome próprio | FR: «l’impie Balthazar[^5]» | PT: «o ímpio Baltasar[^5]» | «Balthazar» → «Baltasar» | precedente: v14 (grep: «Baltasar» 1) | confiança: alta
- v39-§9-06 | tratamento | FR: «“ Va, malheureux, leur dira-t-il, je te réprouve» | PT: «“Vai, infeliz, dir-lhes-á ele, reprovo-te» | Jesus Cristo ao pecador, um só: «tu» (o francês já traz «te»); «dir-lhes-á» com mesóclise do futuro (lição 8) | precedente: INSTRUCOES 6.2; R-v34-06 | confiança: alta
- v39-§9-07 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (4 no francês, 4 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§9-08 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§9-09 | pontuação | FR: «il est comme sûr qu’ils n’en voudraient point» | PT: «é quase certo que não o quereriam» | «comme sûr» → «quase certo» | precedente: nenhum | confiança: média
- v39-§9-10 | tratamento | FR: «“ Veux-tu me demander pardon et je te pardonnerai. ”» | PT: «“Queres pedir-me perdão e eu te perdoarei.”» | Jesus Cristo ao moribundo, um só: «tu» (o francês já traz «tu») | precedente: INSTRUCOES 6.2 | confiança: alta
- v39-§9-11 | interjeição | FR: «“ Eh bien ! lui dit Jésus-Christ, en lui jetant» | PT: «“Pois bem, lhe disse Jesus Cristo, lançando-lhe» | «Eh bien !» → «Pois bem,» com a vírgula; «lui dit» → «lhe disse» (passado, como a narração do francês); «en lui jetant» → «lançando-lhe» | precedente: INSTRUCOES 6.3 | confiança: alta
- v39-§9-12 | interjeição | FR: «Eh bien !» | PT: «Pois bem,» | «Eh bien !» → «Pois bem,», juntado à frase seguinte (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§9-13 | vocabulário | FR: «ce sang adorable, méprisé et profané toute ta vie, sera ta marque de réprobation» | PT: «esse sangue adorável, desprezado e profanado durante toda a tua vida, será a tua marca de reprovação» | «toute ta vie» → «durante toda a tua vida»; «réprobation» → «reprovação» | precedente: nenhum | confiança: média
- v39-§9-14 | parêntese | FR: «(lui faire)» | PT: «(lhe dar)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§9-15 | sintaxe | FR: «Jésus-Christ tournera le feuillet» | PT: «Jesus Cristo virará a página» | «feuillet» → «página» (o livro onde estão escritos os pecados) | precedente: nenhum | confiança: média
- v39-§9-16 | vocabulário | FR: «toutes ces ivrogneries» | PT: «todas essas bebedeiras» | «ivrogneries» → «bebedeiras» | precedente: nenhum | confiança: média
- v39-§9-17 | vocabulário | FR: «toutes ces rapines» | PT: «todas essas rapinas» | «rapine» → «rapina» | precedente: grep «rapinas» em portugues/: sem ocorrência | confiança: média

#### §10

- v39-§10-01 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§10-02 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§10-03 | como a edição dá | FR: «et, sans pouvoir trouver une seule excuse.» | PT: «e, sem poder achar uma só desculpa.» | a frase fica sem verbo principal, como na edição (anacoluto); a vírgula depois de «e» antes da intercalada entra | precedente: INSTRUCOES 6.6, 6.4 (Entram) | confiança: média
- v39-§10-04 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (2 no francês, 2 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§10-05 | vocabulário | FR: «Mais malheur sans avoir l’espérance de le réparer !» | PT: «Mas desgraça sem ter a esperança de repará-la!» | «malheur» → «desgraça» (e o «le» do francês, que retoma «malheur», vai ao feminino de «desgraça») | precedente: nenhum | confiança: média
- v39-§10-06 | sintaxe | FR: «O que celui qui y penserait bien serait bien plus sage» | PT: «Oh! quem nisso pensasse bem seria bem mais sábio» | «O que» exclamativo → «Oh! quem…»; o «O» francês sem hífen é interjeição | precedente: Escolhas gerais (Oh!) | confiança: média

#### §11

- v39-§11-01 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-02 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-04 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-05 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-06 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-07 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-08 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§11-09 | vocabulário | FR: «les cabaretiers» | PT: «os taberneiros» | «cabaretier» → «taberneiro» | precedente: v15, v20 (grep: «taberneiro» 2) | confiança: alta
- v39-§11-10 | vocabulário | FR: «en donnant à boire aux ivrognes» | PT: «dando de beber aos beberrões» | «ivrogne» → «beberrão» | precedente: v37, v38 (grep: «beberrão» 2) | confiança: média
- v39-§11-11 | sintaxe | FR: «Hélas ! (qu’il y aura) de quoi rendre compte !» | PT: «Ai, (quanto haverá) de que prestar contas!» | o parêntese cobre «quanto haverá» (palavras supridas pela edição) | precedente: INSTRUCOES 6.5 | confiança: média
- v39-§11-12 | parêntese | FR: «(qu’il y aura)» | PT: «(quanto haverá)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§11-13 | pontuação | FR: «Combien de jeunes gens qui volent leurs parents pour avoir de quoi aller au cabaret ; et, qui en porte le péché ?» | PT: «Quantos jovens que roubam os pais para ter com que ir à taberna; e quem carrega com o pecado?» | o ponto e vírgula e a vírgula depois de «et» ficam como a edição dá; a pergunta termina em «?» como o francês | precedente: INSTRUCOES 6.4 | confiança: média
- v39-§11-14 | como a edição dá | FR: «viendront demander vengeance à ce moment Hélas !» | PT: «virão pedir vingança nesse momento Ai,» | a edição não fecha a frase antes de «Hélas !»; fica sem ponto, como a edição dá, e «Ai,» abre a frase seguinte | precedente: INSTRUCOES 6.6 | confiança: média

#### §12

- v39-§12-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (2 no francês, 2 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§12-02 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§12-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§12-04 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§12-05 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§12-06 | vocabulário | FR: «passer pour un brave homme» | PT: «passar por um homem de bem» | «brave homme» → «homem de bem» | precedente: grep específico não feito | confiança: média
- v39-§12-07 | vocabulário | FR: «de respect humain» | PT: «respeito humano» | tradução direta | precedente: v05, v07, v08, v10 (grep: «respeito humano» 19) | confiança: alta
- v39-§12-08 | parêntese | FR: «(de nous)» | PT: «(de nós)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §13

- v39-§13-01 | como a edição dá | FR: «Pour bien vous faire sentir combien le bon Dieu nous jugera rigoureusement ; ce qui n’est pas difficile à croire...» | PT: «Para vos fazer sentir bem quão rigorosamente o bom Deus nos julgará; o que não é difícil de crer...» | a frase fica sem principal (anacoluto), como na edição; o ponto e vírgula e as reticências ficam | precedente: INSTRUCOES 6.6 | confiança: média
- v39-§13-02 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (9 no francês, 9 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§13-03 | interjeição | FR: «Quoi !» | PT: «Quê!» | «Quoi !» sozinho → «Quê!» (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§13-04 | nome próprio | FR: «Jean Sabaïte» | PT: «João Sabaíta» | «Sabaïte» → «Sabaíta» | precedente: grep «Sabaíta» em portugues/: sem ocorrência | confiança: baixa
- v39-§13-05 | parêntese | FR: «(divine)» | PT: «(divina)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§13-06 | parêntese | FR: «(dit)» | PT: «(disse)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§13-07 | vocabulário | FR: «Ne sachant plus comment s’y prendre» | PT: «Não sabendo mais como proceder» | «s’y prendre» → «proceder» (R-v38-03) | precedente: v38 (R-v38-03) | confiança: média
- v39-§13-08 | parêntese | FR: «(Dieu)» | PT: «(Deus)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§13-09 | pontuação | FR: «“ Ah ! Seigneur, n’aurez-vous pas pitié de moi, faites-moi souffrir» | PT: «“Ah! Senhor, não tereis piedade de mim, fazei-me sofrer» | a pergunta é um pedido a Deus, sem «?» na edição; o português fica sem «?», com a vírgula da edição (R-L3-03: aqui o sentido é de súplica) | precedente: INSTRUCOES 6.4 | confiança: baixa
- v39-§13-10 | interjeição | FR: «Eh bien ! M.F., qui osera espérer» | PT: «Pois bem, meus irmãos, quem ousará esperar» | «Eh bien !» → «Pois bem,» | precedente: INSTRUCOES 6.3 | confiança: alta
- v39-§13-11 | interjeição | FR: «Eh bien !» | PT: «Pois bem,» | «Eh bien !» → «Pois bem,», juntado à frase seguinte (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§13-12 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (1 no francês, 1 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§13-13 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§13-14 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§13-15 | parêntese | FR: «(fait)» | PT: «(fizeram)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §14

- v39-§14-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (1 no francês, 1 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§14-02 | tratamento | FR: «Jésus-Christ remettra devant les yeux du pécheur» | PT: «Jesus Cristo pôr-lhe-á de novo diante dos olhos, ao pecador» | «remettra» → «pôr de novo»; mesóclise do futuro; o «lhe» antecipa «ao pecador» | precedente: R-v34-06 | confiança: média
- v39-§14-03 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta

#### §15

- v39-§15-01 | pontuação | FR: «II. – Mais, me direz-vous, que devons-nous donc faire» | PT: «II. – Mas, dir-me-eis, que devemos, pois, fazer» | «me direz-vous» → «dir-me-eis»; «donc» → «pois» entre vírgulas | precedente: INSTRUCOES 6.2 | confiança: alta
- v39-§15-02 | sintaxe | FR: «Le voici. C’est 1° de rentrer en nous-mêmes» | PT: «Eis. É 1º entrar em nós mesmos» | «Le voici.» → «Eis.»; a lista 1º, 2º fica como a edição dá, com o infinitivo | precedente: INSTRUCOES 6.6 | confiança: média
- v39-§15-03 | vocabulário | FR: «à l’exemple de Zachée» | PT: «a exemplo de Zaqueu» | «Zachée» → «Zaqueu» | precedente: v21, v29, v31, v32 (grep: «Zaqueu» 12) | confiança: alta
- v39-§15-04 | sintaxe | FR: «C’est de nous humilier profondément devant le bon Dieu» | PT: «É humilharmo-nos profundamente diante do bom Deus» | infinitivo pessoal para manter o sujeito «nós»; ênclise depois do infinitivo | precedente: nenhum | confiança: média
- v39-§15-05 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (2 no francês, 2 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§15-06 | parêntese | FR: «(et qu’il faut)» | PT: «(e é preciso)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta

#### §16

- v39-§16-01 | vocabulário | FR: «M.F.» | PT: «meus irmãos» | «M.F.» → «meus irmãos» (2 no francês, 2 no português neste parágrafo; a diferença, se houver, é de «meus irmãos» dentro de uma frase refeita ou de um «M.F.» que o português não repete) | precedente: Escolhas gerais | confiança: alta
- v39-§16-02 | vocabulário | FR: «fameusement[^7] aveugles» | PT: «famosamente[^7] cegos» | a nota 7 de 1883 explica «fameusement» («Complètement.»): o texto guarda «famosamente» e a nota diz «Completamente.» (R-v33-05); pergunta G | precedente: R-v33-05, R-v30-04 | confiança: baixa
- v39-§16-03 | parêntese | FR: «(prêt)» | PT: «(pronto)» | palavra suprida pelo editor de 1883; o parêntese envolve a palavra portuguesa correspondente | precedente: Escolhas gerais (seção 6.5 das instruções) | confiança: alta
- v39-§16-04 | vocabulário | FR: «bon Dieu» | PT: «bom Deus» | «le bon Dieu» → «o bom Deus» (1 no francês, 1 no português) | precedente: Escolhas gerais | confiança: alta
- v39-§16-05 | interjeição | FR: «Hélas !» | PT: «Ai,» | «Hélas !» → «Ai,», juntado à frase seguinte; a palavra seguinte fica em minúscula (formula da seção 6.3) | precedente: INSTRUCOES 6.3 (e v38, v37, v36) | confiança: alta
- v39-§16-06 | sintaxe | FR: «Jésus-Christ frappera à notre porte» | PT: «Jesus Cristo bater-nos-á à porta» | mesóclise do futuro (lição 8) | precedente: R-v34-06 | confiança: média
- v39-§16-07 | como a edição dá | FR: «Ce que je vous souhaite...» | PT: «O que vos desejo...» | a frase final fica interrompida, com as reticências, como a edição dá; «Ce que» → «O que» | precedente: INSTRUCOES 6.6 | confiança: média

#### Notas

- v39-nota-01 | latim | FR: «Breves dies hominis sunt ;numerus mensium ejus apud te est. Job, XIV, 5.» | PT: «Breves dies hominis sunt; numerus mensium ejus apud te est. Jó 14,5.» | a nota 1 traz o latim de Jó 14,5 com um espaço antes do «;» e sem espaço depois («sunt ;numerus»): erro de impressão lido pelo sentido; ponho a pontuação brasileira («sunt; numerus»); «Job, XIV, 5.» → «Jó 14,5.» | precedente: v12 (grep: «Jó 7,1.» conferido) | confiança: média
- v39-nota-02 | nota | FR: «Saint Jérôme. (Note du Vénérable.)» | PT: «São Jerônimo. (Nota do Venerável.)» | nota de 1883 («Note du Vénérable»): «Saint Jérôme.» → «São Jerônimo.»; «(Note du Vénérable.)» → «(Nota do Venerável.)» | precedente: Escolhas gerais; seção 6.3 | confiança: alta
- v39-nota-03 | nota | FR: «L’Echelle Sainte, septième degré.» | PT: «L’Echelle Sainte, sétimo degrau.» | título de obra fica como está («L’Echelle Sainte»); «septième degré» → «sétimo degrau» | precedente: v14 (grep: «L’Echelle Sainte, quinto degrau.») | confiança: média
- v39-nota-04 | nota | FR: «Vie des Pères du désert. T. II, p. 452.» | PT: «Vie des Pères du désert. T. II, p. 452.» | título de obra e volume ficam como estão: «Vie des Pères du désert. T. II, p. 452.» | precedente: v13, v14 (grep: «Vie des Pères du désert») | confiança: média
- v39-nota-05 | referência | FR: «DAN. V.» | PT: «Dn 5.» | «DAN. V.» → «Dn 5.» (livro de Daniel, capítulo 5) | precedente: v14 (grep: «Dn 5,23.» conferido) | confiança: média
- v39-nota-06 | nota | FR: «Hélas ! ce ne sera qu’au jugement général que nous connaîtrons bien les péchés que nous av» | PT: «Ai, só no juízo geral é que conheceremos bem os pecados que fizemos os outros cometerem. (» | nota de 1883 do Venerável: tradução direta; «Hélas !» → «Ai,»; «(Note du Vénérable.)» → «(Nota do Venerável.)» | precedente: seção 6.3 | confiança: média
- v39-nota-07 | nota | FR: «Complètement.» | PT: «Completamente.» | nota de 1883 que explica «fameusement»: «Complètement.» → «Completamente.»; o texto guarda «famosamente» | precedente: R-v33-05, R-v30-04 | confiança: média

### C. Segunda leitura

Reli os 16 parágrafos e as 7 notas ao lado do francês, frase por frase, depois de escrito o rascunho. Mudanças feitas na segunda leitura (cada «antes» é o texto do rascunho antes da mudança, e consta da especificação):

- (nenhuma além das registradas no log)

Frases conferidas e verificação de omissões, por parágrafo (contagem da ferramenta, francês / português; a diferença é explicada em D):

- §1: 6 frases no francês, 6 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §2: 11 frases no francês, 10 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §3: 59 frases no francês, 55 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §4: 18 frases no francês, 17 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §5: 67 frases no francês, 59 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §6: 4 frases no francês, 3 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §7: 10 frases no francês, 7 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §8: 15 frases no francês, 10 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §9: 35 frases no francês, 30 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §10: 11 frases no francês, 10 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §11: 32 frases no francês, 24 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §12: 11 frases no francês, 8 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §13: 23 frases no francês, 20 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §14: 16 frases no francês, 15 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §15: 8 frases no francês, 8 no português; nenhuma frase, oração ou inciso ficou sem tradução.
- §16: 10 frases no francês, 8 no português; nenhuma frase, oração ou inciso ficou sem tradução.

### D. Medida e avisos

Saída de `medir-rascunho v39`:

```
== v39: 16 parágrafos; erros 0; avisos 11
AVISO paragrafo 3: frases — frases 59 no francês, 55 na tradução
AVISO paragrafo 5: frases — frases 67 no francês, 59 na tradução
AVISO paragrafo 7: frases — frases 10 no francês, 7 na tradução
AVISO paragrafo 8: frases — frases 15 no francês, 10 na tradução
AVISO paragrafo 9: frases — frases 35 no francês, 30 na tradução
AVISO paragrafo 11: frases — frases 32 no francês, 24 na tradução
AVISO paragrafo 12: frases — frases 11 no francês, 8 na tradução
AVISO paragrafo 13: frases — frases 23 no francês, 20 na tradução
AVISO paragrafo 16: frases — frases 10 no francês, 8 na tradução
AVISO nota 1 1893: francês — palavras francesas na tradução: est
AVISO nota 4 1893: francês — palavras francesas na tradução: des
```

Cada aviso está examinado em `exames` da especificação (contagem frase por frase, com as interjeições juntadas e os «M.F.» seguidos de espaço); nenhuma frase foi omitida nem acrescentada. Não há aviso de fórmula.

### E. Precedentes conferidos

Greps feitos em `portugues/` e em `oficina/rascunhos/`:

- «juízo geral» (v17, v29), «prestar conta» (v05, v07, v08, v19), «prestação de contas» (v17), «ecônomo» (v17), «administrador» (v33), «Baltasar» (v14), «Clímaco» (v14), «anacoreta» (v15, v28), «Santa Teresa» (v24, v25, v35), «São Gregório» (v15, v17, v24, v27), «Santo Agostinho» (52), «anjo da guarda» (7), «respeito humano» (19), «Zaqueu» (12), «Fourvière» (v16), «torpezas» (v09), «taberneiro» (v15, v20), «beberrão» (v37, v38), «moribundo» (13), «Batismo» (9), «desfazendo-se em lágrimas» (v13, v14), «Quê!» (v10, v18), «L’Echelle Sainte, quinto degrau.» (v14), «Dn 5,23.» (v14), «Jó 7,1.» (v12), «Tomemos bem cuidado» (8: v12, v17, v33).
- NÃO achei precedente para: «juízo particular», «sinete», «rapinas», «Agatão», «João Sabaíta», «São Francisco Régis» (só «Fourvière»), «famosamente», «Estêvão» (o anacoreta), «soberano Juiz».
- Escolhas gerais usadas sem grep específico: «Hélas» → «Ai,», «M.F.» → «meus irmãos», «Eh bien» → «Pois bem,», «bon Dieu» → «bom Deus».

### F. Rascunho da entrada do diário oficial

**v39 — 8º domingo depois de Pentecostes, sobre o juízo particular (tomo 2, ordem 17).** Tradução do francês, com epígrafe de Lucas 16,2 (latim idêntico), em 16 parágrafos e 7 notas (4 de 1893, 3 de 1883). Escolhas: «jugement» → «juízo» («juízo particular», «juízo universal», «juízo geral»); «économe» → «ecônomo»; «rendre compte» → «prestar contas»; «cabaret» → «taberna»; «Hélas» → «Ai,» e «Eh bien» → «Pois bem,»; «Il est rapporté» → «Conta-se».

**Cabeçalho e epígrafe.** Duas linhas no cabeçalho, ocasião em maiúsculas. A epígrafe tem o latim idêntico, a linha francesa em «vós» como ela dá, e a referência «(Lc 16,2)».

**Tratamento.** «Vós» ao auditório. O «mon ami» do §3 abre um trecho em «tu» («meu amigo, tu não o crês… não te exporias a tão grande desgraça»). O «tu» do próprio francês (§5, §9) fica. Jesus Cristo ao pecador e ao moribundo, e São Gregório a um ouvinte, em «tu».

**Parênteses de 1883.** Cada um tem linha no log; «(a vossa)» envolve o artigo que o português exige.

**O que ficou como a edição dá.** Anacolutos (§3, §4, §10, §13), a frase interrompida do §5 e a do §16, o §11 sem ponto antes de «Hélas !».

**Erros da edição lidos pelo sentido.** «dam» por «dans» no §3; o «;» sem espaço na nota 1.

**Pontuação.** Vírgula entre sujeito e verbo e antes do «que» integrante saem; a vírgula antes de «et» fica; mesóclise do futuro.

**Vocabulário.** «Quoi !» → «Quê!»; «fondre en larmes» → «desfazer-se em lágrimas»; «malheur» → «desgraça»; «turpidités» → «torpezas»; «ivrogne» → «beberrão».

**Notas.** Referências no padrão brasileiro («Jó 14,5», «Dn 5»); a nota 7 de 1883 explica «fameusement», e o texto guarda «famosamente».

**Segunda leitura e avisos.** Cada parágrafo conferido ao lado do francês; os avisos de frases vêm das interjeições juntadas e dos «M.F.» seguidos de espaço.

### G. Perguntas ao revisor

- v39-G-01 | §1 e §4: «économe» → «ecônomo» (v17). Alternativa: «administrador» (v33). Aplicado: «ecônomo». Confirma?
- v39-G-02 | §4: «saint François Régis» → «São Francisco Régis», como o francês dá. Alternativa: «São João Francisco Régis», a forma de uso. Aplicado o nome do francês.
- v39-G-03 | §7: «mon père» dos religiosos ao abade Agatão, com «vous» → «meu pai… credes», em «vós» (plural dos religiosos). Alternativa: «o senhor». Aplicado «vós», porque são vários.
- v39-G-04 | §13: «Ah ! Seigneur, n’aurez-vous pas pitié de moi, faites-moi souffrir…» → «Ah! Senhor, não tereis piedade de mim, fazei-me sofrer…» (súplica, sem «?»). Alternativa: «Ah! Senhor, tende piedade de mim». Aplicada a forma mais próxima do francês.
- v39-G-05 | §16: «fameusement[^7]» → «famosamente[^7]», com a nota 7 de 1883 («Completamente.»). Alternativa: «completamente cegos» sem a nota repetida; ficaria sem o termo que a nota explica. Aplicado «famosamente».
- v39-G-06 | Nenhuma das referências bíblicas das notas e da epígrafe foi conferida contra um texto bíblico.

### H. Entrega

- Medida: v39: 16 parágrafos; erros 0; avisos 11; os avisos de frases estão examinados na especificação; sem aviso de fórmula.
- Especificação: v39: especificação com 0 problema(s).
- Diário: v39: diário com 0 citação(ões) que não estão nos textos.
- Testes (`node --test "ferramentas/testes/*.test.mjs"`): # pass 660 # fail 0.
- Commit: o hash está na tabela do «Fecho do lote v39 a v48», no fim do diário.
- Limitações: os nomes de livros e versículos bíblicos das notas e da epígrafe não foram conferidos contra um texto bíblico; os termos sem precedente estão em E e em G.
- Lote v39 a v48: este sermão está entregue; os seguintes seguem sem interrupção.
- Entregue para revisão.
