# O caderno

Um caderno é uma coluna de células. Uma célula de código roda no kernel, um processo separado que guarda as
variáveis de uma célula para a outra; uma célula de texto é Markdown com fórmulas entre `$ … $` ou `$$ … $$`.

## Rodando células

- Shift+Enter (Kernel ▸ Run cell) roda a célula e passa para a próxima.
- Ctrl+Enter (Run cell and stay) roda e fica nela.
- Alt+Enter (Run cell and insert below) roda e cria uma célula abaixo.
- Ctrl+Shift+Enter (Run all) roda todas as células desde o início.
- Ctrl+I (Interrupt) para a célula que está rodando; Ctrl+. (Restart kernel) inicia um kernel novo e esquece todas
  as variáveis.

A última expressão de uma célula é o resultado, desenhado como fórmula: frações, raízes, matrizes e funções por
partes aparecem como num livro. O texto impresso aparece acima dele. Um erro aparece embaixo da célula, com a linha
onde aconteceu marcada.

![Um erro marcado na sua linha e uma célula interrompida; o kernel guarda as variáveis.]({{AROOT}}assets/math/error-interrupt.webp)

## Células

Edit ▸ Insert code cell below (Ctrl+Shift+B), Insert text cell below (Ctrl+Shift+T), Delete cell (Ctrl+Shift+D,
desfeito com Ctrl+Shift+Z), Move cell up/down (Ctrl+Shift+Up/Down), Make it a code cell (Ctrl+Shift+Y) ou uma
célula de texto (Ctrl+Shift+M). Clique duas vezes numa célula de texto para editá-la.

## Gráficos

`plot([sin(x), tan(x)], (x, -2*pi, 2*pi))` desenha funções com lacunas nos polos e saltos. Embaixo de cada gráfico, o
botão **Send to SciVelyx Graphs** salva o gráfico como projeto do SciVelyx Graphs e o abre lá, com os dados numa
planilha; sem o SciVelyx Graphs o arquivo fica em `~/.scivelyx-math/sent`. `save(g, "arquivo.scivelyx.json")`
grava um projeto a partir de uma célula.

![Um gráfico no caderno, com o botão que o envia ao SciVelyx Graphs.]({{AROOT}}assets/math/graph.webp)

## Arquivos

Os cadernos são salvos como arquivos `.svmath`. File ▸ Open também abre cadernos do Jupyter (`.ipynb`), cadernos do
Mathematica (`.nb`, como células `%%mathematica`) e arquivos `.m`, `.sce`, `.sci`, `.wl`. File ▸ Export grava HTML,
PDF ou LaTeX; pela linha de comando: `scivelyx-math convert notas.svmath -o notas.pdf --execute`.

## O kernel

O kernel começa com SymPy, NumPy, SciPy e mpmath, os símbolos `x, y, z, t` (e `n, k, m` inteiros) e os espaços de
nomes `mma`, `octave`, `scilab`, `fast`, `codegen` e `xcos`. Reiniciar é imediato: há sempre um kernel reserva
pronto. Uma célula que faz uma pergunta (`input()`, o `ginput` do Octave, o `xclick` do Scilab …) abre um diálogo
na janela.
