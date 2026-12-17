# Block diagrams (Xcos)

SciVelyx Math simulates Scilab's Xcos block diagrams: 210 of the palette blocks (sources, sinks, continuous and
discrete systems, events, routing, mathematics, lookup tables, electrical circuits, superblocks), with the results
Scilab gives for the same diagrams.

## In a cell

```python
d = xcos.Diagram(tf=10)
s = d.add("GENSIN_f", 1, 1, 0)
i = d.add("INTEGRAL_m")
d.link(s, i)
r = d.simulate()
```

Scopes become figures; the TOWS_c blocks give variables. `xcos.load("model.zcos")` opens a file Scilab wrote, and
`xcos.save(d, "model.zcos")` writes one Scilab opens and simulates.

![A block diagram built in a cell and simulated; the scope's signals are drawn below it.]({{AROOT}}assets/math/xcos-notebook.webp)

## The diagram editor

Tools ▸ Xcos diagram editor opens an editor with Xcos's palettes: drag blocks, link their ports, double-click a
block to set its parameters, and press Simulate. It opens and saves `.zcos` and `.xcos` files, and
`xcos.edit(d)` opens a diagram from a cell. `scilab.xcosDiagramExport(d, "diagram.svg")` writes its picture.

![The diagram editor with the palettes on the left.]({{AROOT}}assets/math/xcos-editor.webp)

## Scilab's functions

`scilab.scicos_simulate`, `scilab.importXcosDiagram`, `scilab.lincos` (a linear model of a diagram),
`scilab.steadycos` (an equilibrium) and every block's interfacing function (`scilab.GAINBLK("define")`) are there.

## Limits

The blocks that need a Modelica compiler or user C and Fortran code (CBLOCK, MBLOCK, the thermal-hydraulics
blocks, PDE, AUTOMAT, DEBUG) are not built, and Scilab's internal compiler and editor functions are not provided.
