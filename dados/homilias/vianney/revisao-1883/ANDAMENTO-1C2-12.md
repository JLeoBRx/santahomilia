# 1C2-12 — andamento (pausado em 15/12/2026)

Fase autorizada: levantamento, conferência e decisão da origem das notas de v64–v85 (V10), **sem aplicação**. Ponto de partida: commit 6954317. Nenhum sermão, nota ou catálogo foi alterado.

## Feito

- Ferramenta `ferramentas/homilias/vianney/origem_notas.py` (`levantar PDF`, `conferir`, `simular PASTA`).
- Rascunho do levantamento em `origem-notas-tomo4.rascunho.json` (saída de `levantar`; não é o registro final):
  - 314 notas examinadas: 1883 = 34, 1893 = 280, projeto = 0, inconclusivas = 0.
  - 1883: as 34 do inventário feito na imagem na 1C2-09 (`notas-tomo4.json`); 29 também estão na transcrição de 1893 (página e número do rodapé); 5 foram acrescentadas pela 1C2-09 e não estão na transcrição como nota (v65, v72 A nº 3, v73, v75 L nº 2, v77 — esta no corpo, como variante).
  - 1893: cada uma com o texto recebido na importação (commit 30f6881) e achada como rodapé numerado da transcrição de 1893 (fonte interna) dentro das páginas do sermão; a ausência em 1883 não foi usada sozinha. Inclui as 96 notas dos inéditos v80–v85 (V1).
  - A transcrição chama Vianney de «Saint» onde 1883 imprime «Vénérable» (provado em 13 notas de 1883); 20 notas de 1893 com esse «Saint» ficam com origem 1893 e ressalva de redação.
  - 24 variantes de 1893 (`registro-notas-tomo4.json`) localizadas na transcrição.

## Falta

1. Gravar o registro final `origem-notas-tomo4.json` (critérios, resumo por origem e por sermão, prova do padrão «Vénérable» → «Saint», variantes, fora do escopo, simulação) e retirar este rascunho.
2. Simular as marcas numa cópia; `conferir`.
3. Registro editorial (andamento da 1C2-12; aprovação da 1C2-11 com 6954317), `LEVANTAMENTO-TOMO4.md`, teste da 1C2-12 com prova negativa; confirmar `frances/` e catálogo iguais ao 6954317.
4. Commit e push; relatório; parar para a avaliação do responsável.

Fora do escopo, anotado: v64 §16 «(Note du Saint.)» continua pendência V17, sem decisão (a variante de 1893 da nota 6, v64-1883-4, não traz a atribuição); as notas de 1893 dos tomos 1 a 3 com «Saint» não foram revistas.
