# Gráficos

Toda figura que o SciVelyx Math desenha também é um projeto do SciVelyx Graphs: o botão **Send to SciVelyx Graphs**
embaixo dela a abre lá com os dados em planilhas, pronta para mudar o estilo e exportar.

## Funções

`plot([f, g], (x, a, b))` desenha funções de uma variável, refinadas onde a curva se dobra, com lacunas nos polos e
saltos. Também desenha funções Python e as soluções de `mma.NDSolve`.

## Os gráficos do Mathematica

`mma.Plot`, `mma.ListPlot`, `mma.ParametricPlot`, `mma.PolarPlot`, `mma.ContourPlot`, `mma.DensityPlot`,
`mma.StreamPlot`, `mma.VectorPlot`, `mma.Plot3D`, `mma.ParametricPlot3D`, `mma.Histogram`, `mma.BarChart` …
`mma.Manipulate` e `mma.Animate` fazem animações que tocam no caderno (um controle deslizante e um botão de play) e
na exportação HTML.

![O Plot do Mathematica com a legenda, desenhado no caderno.]({{AROOT}}assets/math/graphics-mathematica.webp)

## As figuras do Octave e do Scilab

`octave.figure()`, `octave.plot`, `octave.surf`, `octave.contour`, `octave.bar`, `octave.xline`, `octave.yline` …
constroem os objetos gráficos do Octave com as propriedades padrão do Octave; `octave.get` e `octave.set` leem e
mudam essas propriedades. `scilab.plot2d`, `scilab.plot3d`, `scilab.champ`, `scilab.colormap` … constroem as
entidades do Scilab: `a = scilab.gca(); a.data_bounds`. As figuras que uma célula alterou são desenhadas quando ela
termina.

![Figuras do Octave: subplots com uma linha, barras, uma superfície e um mapa de contorno.]({{AROOT}}assets/math/graphics-octave.webp)

## Exportando

Do SciVelyx Graphs, todos os formatos que ele conhece; do SciVelyx Math, `print` e `saveas` do Octave e `xs2png`,
`xs2pdf`, `xs2svg`, `xs2emf` do Scilab gravam arquivos.
