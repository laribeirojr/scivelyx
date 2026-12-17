# The notebook

A notebook is a column of cells. A code cell runs in the kernel, a separate process that keeps its variables from
one cell to the next; a text cell is Markdown with formulas between `$ … $` or `$$ … $$`.

## Running cells

- Shift+Enter (Kernel ▸ Run cell) runs the cell and moves to the next one.
- Ctrl+Enter (Run cell and stay) runs it and stays.
- Alt+Enter (Run cell and insert below) runs it and adds a new cell below.
- Ctrl+Shift+Enter (Run all) runs every cell from the top.
- Ctrl+I (Interrupt) stops the running cell; Ctrl+. (Restart kernel) starts a new kernel and forgets every variable.

The last expression of a cell is its result, drawn as a formula: fractions, roots, matrices and piecewise functions
are laid out as in a book. Printed text appears above it. An error is shown under the cell with the line where it
happened marked.

![An error marked on its line and an interrupted cell; the kernel keeps its variables.]({{AROOT}}assets/math/error-interrupt.webp)

## Cells

Edit ▸ Insert code cell below (Ctrl+Shift+B), Insert text cell below (Ctrl+Shift+T), Delete cell (Ctrl+Shift+D,
undone with Ctrl+Shift+Z), Move cell up and down (Ctrl+Shift+Up/Down), Make it a code cell (Ctrl+Shift+Y) or a
text cell (Ctrl+Shift+M). Double-click a text cell to edit it.

## Graphs

`plot([sin(x), tan(x)], (x, -2*pi, 2*pi))` draws functions with gaps at their poles and jumps. Under every graph a
**Send to SciVelyx Graphs** button saves it as a SciVelyx Graphs project and opens it there, with its data in a
sheet; without SciVelyx Graphs the file stays in `~/.scivelyx-math/sent`. `save(g, "file.scivelyx.json")` writes
a project from a cell.

![A graph in the notebook, with the button that sends it to SciVelyx Graphs.]({{AROOT}}assets/math/graph.webp)

## Files

Notebooks are saved as `.svmath` files. File ▸ Open also opens Jupyter notebooks (`.ipynb`), Mathematica notebooks
(`.nb`, as `%%mathematica` cells), and `.m`, `.sce`, `.sci`, `.wl` files. File ▸ Export writes HTML, PDF or LaTeX;
from the command line: `scivelyx-math convert notes.svmath -o notes.pdf --execute`.

## The kernel

The kernel starts with SymPy, NumPy, SciPy and mpmath, the symbols `x, y, z, t` (and `n, k, m` as integers), and
the namespaces `mma`, `octave`, `scilab`, `fast`, `codegen` and `xcos`. A restart is immediate: a spare kernel is
always ready. A cell that asks a question (`input()`, Octave's `ginput`, Scilab's `xclick` …) opens a dialog in the
window.
