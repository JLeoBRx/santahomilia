# Vianney — conferência do texto de trabalho com a edição de 1883

> Gerado por `ferramentas/homilias/vianney/montar_etapa1.py`. Não editar à mão.

O texto de trabalho é a transcrição digitada da edição de 1893 (uso interno). A edição de referência é a de 1883 (digitalização da Bibliothèque Saint Libère, com OCR) para os 77 sermões dela; os 8 inéditos de 1893 ficam conferidos só com transcrição (decisão V1).

## Método

1. Cada sermão foi localizado nas páginas da edição de 1883 pela abertura do texto.
2. As palavras foram alinhadas (sem acento e sem caixa), descontando o cabeçalho das páginas e as notas de rodapé de 1883.
3. O ruído do OCR foi descontado: letras trocadas (de/do, et/cl, l’on/Ton), palavras coladas ou partidas, palavras que não existem no vocabulário dos 85 sermões.
4. O que sobrou é diferença a conferir na imagem da página de 1883.

## Resultado

| Tipo | Quantidade | O que é |
|---|---|---|
| variante | 867 | até 5 palavras diferentes nos dois lados |
| variante-pequena | 409 | 1 palavra só na transcrição (pode ser palavra que o OCR perdeu) |
| trecho-divergente | 138 | 6 ou mais palavras diferentes (muitas vezes nota de rodapé ou cabeçalho que o OCR misturou) |
| falta-na-transcricao | 117 | 6 ou mais palavras só em 1883 |
| falta-em-1883 | 41 | 6 ou mais palavras só na transcrição |

Muitas variantes são diferenças reais de redação entre 1883 e o texto de trabalho (por exemplo, “Hélas” × “Oh”, “était” × “est”, “afin qu’elle ait” × “pour avoir”). Sem uma digitalização de 1893 não dá para saber se vêm da edição de 1893 ou da transcrição; por isso, a regra é a da edição de referência: vale a leitura de 1883, conferida na imagem da página.

## Por sermão

| Sermão | Título | Páginas (PDF 1883) | Palavras | Cobertura | Diferenças |
|---|---|---|---|---|---|
| v01 | Sur le Jugement dernier | 19–41 | 6924 | 99.1% | 73 |
| v02 | Sur les vérités éternelles | 42–64 | 7499 | 98.5% | 85 |
| v03 | Sur le respect humain | 65–83 | 6196 | 98.3% | 78 |
| v04 | Sur la Satisfaction | 84–105 | 7139 | 98.7% | 69 |
| v05 | Sur le Mystère | 106–126 | 6699 | 98.1% | 64 |
| v06 | Sur le Mystère | 127–144 | 5464 | 98.9% | 37 |
| v07 | Sur la Sanctification du Chrétien | 145–167 | 7476 | 99.5% | 34 |
| v08 | Sur les Rois Mages | 168–186 | 6101 | 98.1% | 49 |
| v09 | Sur le Mariage | 187–207 | 6864 | 98.2% | 78 |
| v10 | Sur la prière d’un pécheur qui ne veut pas quitter le péché | 208–229 | 7242 | 98.7% | 55 |
| v11 | Sur l’enfer des Chrétiens | 230–251 | 7128 | 98.9% | 57 |
| v12 | Sur les ennemis de notre salut | 252–271 | 6440 | 99.0% | 38 |
| v13 | Sur la parole de Dieu | 272–295 | 7829 | 98.4% | 87 |
| v15 | Sur les tentations | 296–317 | 7185 | 99.0% | 33 |
| v16 | Sur les Indulgences. | 318–336 | 5871 | 98.9% | 36 |
| v18 | Sur la mort du pécheur | 337–343 | 2017 | 97.6% | 9 |
| v19 | Délai de la Conversion | 344–367 | 7971 | 99.6% | 11 |
| v20 | Sur la Contrition | 368–392 | 8011 | 99.6% | 22 |
| v21 | JEUDI SAINT | 393–411 | 5832 | 99.0% | 39 |
| v22 | Le péché renouvelle la passion de Jésus-Christ | 412–426 | 4053 | 99.3% | 16 |
| v23 | Sur la Confession pascale. | 9–24 | 5164 | 99.3% | 18 |
| v24 | Sur la Persévérance | 25–46 | 6932 | 99.3% | 43 |
| v25 | Sur les Afflictions | 47–64 | 5583 | 98.8% | 28 |
| v26 | Sur la Prière | 65–88 | 7538 | 99.2% | 35 |
| v27 | Sur les Rogations et | 89–107 | 5863 | 99.4% | 24 |
| v28 | Pour le jour de l’Ascension | 108–128 | 6669 | 99.5% | 12 |
| v29 | Pour le jour de la Fête-Dieu | 129–146 | 5686 | 100.5% | 9 |
| v30 | Sur la sainte Messe | 147–170 | 7808 | 98.0% | 13 |
| v31 | Sur la miséricorde de Dieu | 171–189 | 6022 | 99.4% | 28 |
| v32 | Sur la miséricorde de Dieu envers le Pécheur. | 190–202 | 3851 | 99.4% | 14 |
| v33 | Sur l’Espérance | 203–225 | 7295 | 99.6% | 20 |
| v34 | Sur le deuxième Commandement de Dieu | 226–248 | 7488 | 100.0% | 25 |
| v35 | Sur la Communion | 249–272 | 7655 | 99.5% | 15 |
| v36 | Sur la fausse et vraie Vertu | 273–295 | 7480 | 99.7% | 11 |
| v37 | Sur le Mensonge | 296–316 | 6704 | 99.6% | 13 |
| v38 | Nécessité de faire de bonnes œuvres | 317–340 | 7670 | 99.5% | 9 |
| v39 | Sur le jugement particulier | 341–359 | 5890 | 99.7% | 12 |
| v40 | Sur les larmes de Jésus-Christ | 360–383 | 7868 | 99.8% | 9 |
| v41 | Sur l’orgueil | 384–404 | 6754 | 99.6% | 8 |
| v42 | Sur le jugement téméraire | 405–426 | 7265 | 99.4% | 9 |
| v43 | Sur la Médisance | 427–446 | 6395 | 99.5% | 5 |
| v44 | Sur les péchés cachés en confession | 447–472 | 8476 | 99.7% | 6 |
| v45 | Sur le premier Commandement de Dieu | 9–32 | 7274 | 99.8% | 5 |
| v46 | Sur le premier Commandement de Dieu | 33–57 | 8069 | 100.0% | 4 |
| v47 | Sur l’amour du prochain. | 58–79 | 7200 | 99.8% | 4 |
| v48 | Sur l’Absolution | 80–101 | 7201 | 99.5% | 10 |
| v49 | Sur le service de Dieu. | 102–124 | 7177 | 99.9% | 6 |
| v50 | Sur le Monde | 125–147 | 7405 | 100.1% | 7 |
| v51 | Sur la pensée de la mort | 148–168 | 6921 | 99.4% | 7 |
| v52 | Sur l’Humilité | 169–186 | 5611 | 99.4% | 5 |
| v53 | Sur l’amour de Dieu | 187–207 | 6618 | 99.9% | 9 |
| v54 | Sur la Charité | 208–228 | 6688 | 99.7% | 8 |
| v55 | Sur la pureté | 229–249 | 6707 | 99.6% | 13 |
| v56 | Sur la Tiédeur | 250–270 | 6824 | 99.5% | 6 |
| v57 | Sur l’Envie | 271–292 | 7021 | 99.8% | 6 |
| v58 | Sur l’Impureté | 293–313 | 6549 | 99.5% | 5 |
| v59 | Devoirs des parents envers les enfants | 314–336 | 7462 | 99.9% | 5 |
| v60 | Sur l’Ivrognerie | 337–357 | 6908 | 100.0% | 7 |
| v61 | Sur la colère | 358–378 | 6729 | 99.8% | 6 |
| v62 | Sur la restitution | 379–399 | 6477 | 99.6% | 8 |
| v63 | Sur la mort du juste | 400–416 | 5410 | 100.3% | 5 |
| v64 | SUR LA CROIX | 9–28 | 6204 | 101.2% | 10 |
| v65 | (PS. LXVII, 36.) | 29–48 | 6734 | 100.3% | 9 |
| v66 | SUR LE MARTYRE DES MACHABÉES | 49–68 | 5978 | 100.2% | 4 |
| v67 | Sur les grandeurs de Marie. | 69–86 | 5423 | 100.2% | 3 |
| v68 | (S. MATTH., I, !6.) | 87–104 | 5759 | 100.2% | 7 |
| v69 | (S. JEAN, XIX, 27.) | 105–122 | 5672 | 100.3% | 7 |
| v70 | (S. MATTH., XVIII, 10. ) | 123–142 | 6231 | 100.0% | 11 |
| v71 | Sur la Sainteté | 143–156 | 4056 | 100.8% | 3 |
| v72 | Sur le culte des Saints et des saintes Images | 157–170 | 3886 | 99.8% | 9 |
| v73 | (S. JEAN, IX, 4.) | 171–190 | 5879 | 100.1% | 10 |
| v74 | (JOB., IX, 2L.) | 191–202 | 3792 | 100.2% | 5 |
| v75 | (ÉZÉCH., xxii, 30.) | 203–222 | 6022 | 100.2% | 8 |
| v76 | Du respect que l’on doit avoir dans les églises | 223–242 | 6312 | 100.1% | 4 |
| v77 | SUR LA RELIGION | 243–256 | 4444 | 99.7% | 6 |
| v78 | SUR LA CONFIRMATION | 257–272 | 4941 | 100.6% | 4 |
| v79 | SUR L’EXTRÊME-ONCTION | 273–294 | 5891 | 100.1% | 10 |

## Inéditos de 1893 (sem conferência com 1883)

- **v14** · MERCREDI DES CENDRES · Sur la Pénitence
- **v17** · 2ème DIMANCHE DE CARÊME · Sur l’aumône
- **v80** · SERMON · SUR L’EXAMEN DE CONSCIENCE
- **v81** · SERMON · SUR LES QUALITÉS DE LA CONFESSION
- **v82** · SERMON · SUR LE PÉCHÉ MORTEL
- **v83** · SERMON · SUR LA COMMUNION INDIGNE
- **v84** · SERMON · SUR LES DEVOIRS DES PARENTS
- **v85** · SERMON · SUR LES INDULGENCES

## Notas de rodapé com problema na transcrição

- v19: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v21: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v30: 0 nota(s) sem chamada, 1 chamada(s) sem nota
- v36: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v47: 0 nota(s) sem chamada, 1 chamada(s) sem nota
- v51: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v52: 2 nota(s) sem chamada, 0 chamada(s) sem nota
- v55: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v58: 0 nota(s) sem chamada, 1 chamada(s) sem nota
- v64: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v69: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v75: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v76: 1 nota(s) sem chamada, 0 chamada(s) sem nota
- v79: 1 nota(s) sem chamada, 0 chamada(s) sem nota
