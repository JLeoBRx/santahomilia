# Diário da tradução (Etapa 2)

Este diário registra as escolhas de tradução e o porquê de cada uma, sermão a
sermão. Fica no projeto e não aparece no site (pedido do responsável,
21/12/2026). Ele completa dois outros documentos:

- `TRADUCAO.md`: os critérios e o glossário, que valem para todos os sermões;
- `revisao-traducao/vNN.json`: a conferência de cada sermão, com as mudanças da
  segunda leitura, as dúvidas e o exame de cada aviso da verificação automática.

As escolhas descritas aqui são do próprio projeto (tradução feita com
inteligência artificial e relida ao lado do francês). Não substituem uma
revisão humana independente.

## Escolhas gerais

Valem para todos os sermões. As que aparecem pela primeira vez num sermão são
descritas na entrada desse sermão e resumidas aqui.

- **«M. F.» → «meus irmãos».** A edição imprime a abreviação de «mes frères».
  Por extenso, é a forma corrente da pregação em português; a abreviação nada
  diria ao leitor.
- **«Vous» aos fiéis → «vós».** Vianney fala à paróquia. O «vós» guarda o tom
  de púlpito e o da linguagem litúrgica; «vocês» soaria coloquial.
- **«Vous» a uma só pessoa → «tu».** O francês usa «vous» por cortesia mesmo
  com uma só pessoa. Em português, «vós» para uma pessoa só se usa com Deus;
  por isso: Cristo que interpela o pecador, o pregador que apostrofa «homme
  sensuel», o pároco que fala com uma moça, todos com «tu».
- **«O senhor»** quando o francês marca deferência com «Monsieur» (v06:
  Doroteia que responde ao pároco).
- **A Deus e a Cristo, na oração, «vós»**, como na liturgia.
- **Interjeições.** «Hélas !» → «Ai», «Eh bien !» → «Pois bem», «Ô mon Dieu !»
  → «Ó meu Deus!». O francês fecha a interjeição com «!» e recomeça a frase; o
  português a junta à frase seguinte com vírgula («Ai, como…»). Por isso a
  verificação conta menos frases no português; cada caso é examinado na
  conferência.
- **«Le bon Dieu» → «o bom Deus».** É a expressão de Vianney; reduzi-la a
  «Deus» apagaria a voz do pregador.
- **Escritura traduzida do francês de Vianney.** Ele cita de memória e
  parafraseia. Uma Bíblia moderna apagaria a paráfrase e, às vezes, o sentido
  em que ele lê o versículo.
- **Referências.** Só muda a forma, para o padrão brasileiro («MATTH., XI,
  29.» → «Mt 11,29.»). Capítulo e versículo ficam como a edição dá, mesmo
  quando seguem a Vulgata ou não batem com o versículo citado: a tradução não
  emenda a edição. Quando não batem, a entrada do sermão diz.
- **Latim** (epígrafes, citações de Padres, notas em latim) fica como está na
  edição, letra por letra, sem tradução.
- **Pontuação.** Segue a do francês de 1883 sempre que o português a admite
  (ponto e vírgula, dois-pontos, ponto onde o francês tem ponto e não
  exclamação). Muda só o que a tipografia brasileira pede: sem espaço antes de
  «! ? ; :», aspas “assim”, ordinais «1º».
- **Notas.** Traduz-se o texto; ficam como estão os títulos de livros («Manuel
  biblique», «Pasteur apostolique»), os nomes de autores e as indicações de
  tomo e página. «(Note du Vén.)» → «(Nota do Ven.)», com o parêntese de 1883.

## v05 — Para o dia de Natal, «Sobre o Mistério»

Tarefa 2-01 (piloto), 21/12/2026. Conferência: `revisao-traducao/v05.json`.

- **Epígrafe.** O latim fica com o espaço francês antes de «:»
  («gaudium magnum : natus»), porque é cópia da edição; a tradução vem do
  francês da edição («Venho trazer-vos uma feliz notícia»).
- **§6.** «que nous voyons chaque jour» ficou «e vemos todos os dias». A
  primeira versão dizia «pois vemos», que acrescentava uma relação de causa que
  o francês não tem.
- **§11.** O francês repete «et et» («ce que les Juifs doivent penser de nous
  et et tous les ennemis…»). Traduzido como se o sujeito fosse «os judeus e
  todos os inimigos». A repetição não foi conferida na imagem de 1883.
- **§12.** «dans les pièces» é de sentido incerto (peças de teatro?). Ficou
  «nas peças», que guarda a mesma ambiguidade, em vez de escolher um sentido
  sem prova.
- **§16.** «pour les sauver»: o «les» pode retomar «mes enfants» ou outra
  palavra da frase anterior. Ficou «salvá-los», no masculino, pelo sentido
  (salvar as almas dos filhos).
- **Nota 6.** «Mt 5,5» para «Bem-aventurados os que choram» é a numeração da
  Vulgata (nas Bíblias de hoje, Mt 5,4). Conservada.
- **Nota 9.** O travessão solto no fim da nota («MATTH., X, 15. –») não foi
  traduzido: é sinal sem conteúdo.
- **Avisos.** Três avisos de frases a menos (§§6, 11 e 14), todos de
  interjeições juntadas à frase seguinte. Nenhuma frase omitida.

## v06 — Para o dia de Natal (segundo sermão), «Sobre o Mistério»

Tarefa 2-01 (piloto), 21/12/2026. Conferência: `revisao-traducao/v06.json`.

- **Cabeçalho.** «(Deuxième Sermon)» → «(Segundo Sermão)», com a chamada da
  nota 1 no mesmo lugar.
- **Epígrafe.** A edição continua o latim numa segunda linha e emenda nela o
  começo da tradução francesa. Ficaram as 4 linhas: o latim inteiro nas duas
  primeiras, letra por letra (com o espaço antes de «;»); a tradução
  portuguesa inteira na terceira; a referência na quarta. Partir uma frase
  portuguesa no mesmo ponto arbitrário em que a edição parte a francesa não
  teria sentido. A verificação automática passou a reconhecer esse caso, sem
  afrouxar: uma linha que começa como o latim e o altera é erro.
- **Tratamento no exemplo de Doroteia (§10).** O pároco trata a moça por
  «vous»: «tu» («peço-te que me digas»). Ela responde «Monsieur» e «vous»:
  «o senhor» («confesso ao senhor»), para guardar a deferência. Na oração dela
  a Deus («jamais je ne vous abandonnerai»): «vós». Na fala que ela atribui a
  Cristo, o francês já usa «tu» («veux-tu donc me quitter»).
- **§9.** «Ah ! homme sensuel… entrez… vous verrez»: apóstrofe a uma só
  pessoa, «entra… verás». Logo depois, «Croyez-vous, M.F.» volta aos fiéis, com
  «vós».
- **§10, «de leur côté».** O «leur» é ambíguo. Pelo contexto («ils ne peuvent
  en souffrir d’autres»), são os outros, os que os falsos sábios não suportam.
  Ficou «para o lado dos outros», para não inverter o sentido.
- **§10, «cette heureuse soirée».** O serão da Ceia: ficou «aquela feliz
  noite».
- **Segunda leitura.** Oito mudanças, quase todas para devolver a pontuação do
  francês ao lugar: dois-pontos e vírgula em «disons mieux» (§6); ponto, e não
  exclamação, em «terribles menaces.» (§9); vírgula em «ou bien» (§10); os dois
  ponto e vírgula antes de «mais» e a falta de vírgula antes de «parce que»
  (§14); «Mas, ai, como…» em vez de «ai!» (§1), como os outros «Hélas !». E um
  «e» que faltava: «sobre um punhado de palha e num pobre estábulo» (§9).
- **Nota 2.** «Ver a nota da página 89.» traduzida como está. O inventário das
  notas de 1893 (`revisao-1883/inventario-notas-1893.json`) registra que a
  página é de uma edição impressa, não a de 1883 nem a do projeto, e que a nota
  visada não foi identificada.
- **Notas 7 e 25.** «Père le Jeune» → «Padre Le Jeune»; «Pasteur apostolique»
  fica em francês (título); «(Note du Vén.)» → «(Nota do Ven.)».
- **Nota 19.** Em latim, conservada sem tradução.
- **Referências que não batem com o versículo citado** (conservadas, como a
  edição dá):
  - nota 11, «Lc 23,45», para «Pai, em vossas mãos entrego o meu espírito»,
    que é Lc 23,46;
  - nota 21, «Mt 5,6», para «Bem-aventurados os mansos», que é Mt 5,4 na
    Vulgata e Mt 5,5 nas Bíblias de hoje.
  As notas 9 («Mt 5,5», os que choram) e 13 («Jo 6,69», «Para onde iria eu, Senhor…»)
  seguem a numeração da Vulgata; nas Bíblias de hoje são Mt 5,4 e Jo 6,68.
- **Avisos.** Dois avisos de frases a menos (§§1 e 9): os «Hélas !» juntados
  à frase seguinte e a contagem dupla de «M.F. !» no francês. Nenhuma frase
  omitida.
