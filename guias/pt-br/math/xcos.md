# Diagramas de blocos (Xcos)

O SciVelyx Math simula os diagramas de blocos do Xcos do Scilab: 210 dos blocos das paletas (fontes, saídas,
sistemas contínuos e discretos, eventos, roteamento, matemática, tabelas, circuitos elétricos, superblocos), com os
resultados que o Scilab dá para os mesmos diagramas.

## Numa célula

```python
d = xcos.Diagram(tf=10)
s = d.add("GENSIN_f", 1, 1, 0)
i = d.add("INTEGRAL_m")
d.link(s, i)
r = d.simulate()
```

Os osciloscópios viram figuras; os blocos TOWS_c dão variáveis. `xcos.load("modelo.zcos")` abre um arquivo que o
Scilab gravou, e `xcos.save(d, "modelo.zcos")` grava um que o Scilab abre e simula.

![Um diagrama de blocos montado em uma célula e simulado; os sinais do osciloscópio aparecem abaixo.]({{AROOT}}assets/math/xcos-notebook.webp)

## O editor de diagramas

Tools ▸ Xcos diagram editor abre um editor com as paletas do Xcos: arraste blocos, ligue as portas, clique duas
vezes num bloco para definir os parâmetros e aperte Simulate. Ele abre e salva arquivos `.zcos` e `.xcos`, e
`xcos.edit(d)` abre um diagrama a partir de uma célula. `scilab.xcosDiagramExport(d, "diagrama.svg")` grava a
imagem do diagrama.

![O editor de diagramas com as paletas à esquerda.]({{AROOT}}assets/math/xcos-editor.webp)

## As funções do Scilab

`scilab.scicos_simulate`, `scilab.importXcosDiagram`, `scilab.lincos` (um modelo linear do diagrama),
`scilab.steadycos` (um equilíbrio) e a função de interface de cada bloco (`scilab.GAINBLK("define")`) estão lá.

## Limites

Os blocos que precisam de um compilador Modelica ou de código C e Fortran do usuário (CBLOCK, MBLOCK, os blocos
termo-hidráulicos, PDE, AUTOMAT, DEBUG) não foram construídos, e as funções internas do compilador e do editor do
Scilab não estão disponíveis.
