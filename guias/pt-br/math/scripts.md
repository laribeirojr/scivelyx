# Console, scripts e execução em lote

## O console

View ▸ Console and scripts (Ctrl+Shift+P) abre um console e um editor de scripts na parte de baixo da janela. Eles
rodam no kernel do caderno, então um script vê as variáveis das células e as células veem as do script. Um script
que a Mio escreve abre aqui: leia, mude o que quiser e aperte Run.

![O console e o editor de scripts abaixo do caderno, no kernel do caderno.]({{AROOT}}assets/math/console.webp)

## Scripts pela linha de comando

`scivelyx-math run script.py arg1 arg2` roda um script num kernel (os argumentos ficam em `sys.argv`);
`scivelyx-math shell` é um console no terminal. Pelo Python, `scivelyx_math.scripting.Session()` roda código num
kernel e devolve os valores.

## Cadernos com parâmetros e execução em lote

Marque uma célula como a célula de parâmetros (uma primeira linha `# parameters`). Então

```
scivelyx-math batch estudo.svmath --grid damping=0.05,0.1,0.2 --collect period -o runs --jobs 2
```

roda o caderno uma vez para cada valor e grava cada caderno executado e um relatório (`report.csv`, `report.json`)
com os valores coletados. `scivelyx-math convert estudo.svmath --execute --param damping=0.1 -o saida.html` roda
uma vez.

Um script que roda cadernos (um lote, a conferência de todos os cadernos de uma pasta) inicia o
`scivelyx-math` como um programa separado: um kernel não pode iniciar kernels próprios.

## Scripts da janela

Tools ▸ Run window script… roda um script Python que controla a própria janela (ela é `app` no script).

## Desempenho e geração de código

`fast.expand`, `fast.factor`, `fast.series`, `fast.N(expr, 50)` dão os resultados do SymPy pelo SymEngine e pelo
FLINT, muitas vezes bem mais rápido, e dígitos certificados. `codegen.c([expr], [x])` e `codegen.fortran(...)`
escrevem C e Fortran a partir de fórmulas e compilam com o seu próprio compilador (gcc, gfortran); células `%%time`
e `%%timeit` medem o tempo de uma célula.

![C e Fortran gerados a partir de fórmulas, compilados com o seu próprio compilador.]({{AROOT}}assets/math/performance-codegen.webp)
