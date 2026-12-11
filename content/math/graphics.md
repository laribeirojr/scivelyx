# Graphics

Every figure SciVelyx Math draws is also a SciVelyx Graphs project: the **Send to SciVelyx Graphs** button under it
opens it there with its data in sheets, ready to restyle and export.

## Functions

`plot([f, g], (x, a, b))` draws functions of one variable, refined where the curve bends, with gaps at poles and
jumps. It also draws Python functions and the solutions of `mma.NDSolve`.

## Mathematica's plots

`mma.Plot`, `mma.ListPlot`, `mma.ParametricPlot`, `mma.PolarPlot`, `mma.ContourPlot`, `mma.DensityPlot`,
`mma.StreamPlot`, `mma.VectorPlot`, `mma.Plot3D`, `mma.ParametricPlot3D`, `mma.Histogram`, `mma.BarChart` …
`mma.Manipulate` and `mma.Animate` make animations that play in the notebook (a slider and a play button) and in
the HTML export.

![Mathematica's Plot with its legend, drawn in the notebook.]({{AROOT}}assets/math/graphics-mathematica.webp)

## Octave's and Scilab's figures

`octave.figure()`, `octave.plot`, `octave.surf`, `octave.contour`, `octave.bar`, `octave.xline`, `octave.yline` …
build Octave's graphics objects with Octave's default properties; `octave.get` and `octave.set` read and change
them. `scilab.plot2d`, `scilab.plot3d`, `scilab.champ`, `scilab.colormap` … build Scilab's entities:
`a = scilab.gca(); a.data_bounds`. The figures a cell changed are drawn when it ends.

![Octave's figures: subplots with a line, bars, a surface and a contour map.]({{AROOT}}assets/math/graphics-octave.webp)

## Exporting

From SciVelyx Graphs every format it knows; from SciVelyx Math, Octave's `print` and `saveas` and Scilab's
`xs2png`, `xs2pdf`, `xs2svg`, `xs2emf` write files.
