# SciVelyx Math

SciVelyx Math is symbolic and numerical mathematics in notebooks: a free alternative to Mathematica, GNU Octave
and Scilab, written in Python. A notebook mixes code cells, whose results are drawn as formulas, matrices and
graphs, with text cells in Markdown. Every graph goes to SciVelyx Graphs as an editable project.

## Starting

Install it as described in [Installation]({{ROOT}}math/docs/install/) and open SciVelyx Math from the menu
of your system, or with `scivelyx-math gui` (or `scivelyx-math gui notes.svmath`). Help ▸ Example notebooks opens worked examples, from "First steps" to
"Block diagrams (Xcos)": algebra and calculus, equations, linear algebra, special functions, graphics, numerics,
interoperability, physics, scripts and batch runs, performance and code generation.

Without the window, `scivelyx-math eval "integrate(exp(-x**2), (x, -oo, oo))"` computes one expression, and
`scivelyx-math selftest` checks the installation.

## The language

The language of the cells is Python with SymPy: `integrate`, `diff`, `solve`, `limit`, `series`, `Matrix`, `pi`,
`oo` are ready, and so are the symbols `x, y, z, t` and the integer symbols `n, k, m`. Powers are written `x**2`,
products need `*` (`2*x`). NumPy is `np`, SciPy is `scipy`, mpmath is `mpmath`.

The functions of the reference programs are there under their own names, each program in its own namespace:
`mma` (Mathematica: `mma.Integrate`, `mma.FullSimplify`, `mma.NDSolve` …), `octave` (`octave.ode45`,
`octave.interp1` …) and `scilab` (`scilab.ode`, `scilab.syslin` …). See "The functions of Mathematica, Octave and
Scilab".

A cell may also be written in Mathematica's syntax after a first line `%%mathematica`, and Octave or Scilab code
runs in your own Octave or Scilab after `%%octave` or `%%scilab`.

## Where things are

- File: new, open (`.svmath`, Jupyter `.ipynb`, Mathematica `.nb`, `.m`, `.sce`, `.wl`), save, import, export to
  HTML, PDF and LaTeX.
- Edit: insert, delete, move and convert cells.
- Kernel: run the cell, run all, interrupt, restart.
- View ▸ Console and scripts: a console and a script editor on the notebook's kernel.
- Tools: the Xcos diagram editor, window scripts.
- Mio: the assistant (Mio ▸ Ask Mio…).
- Help: the example notebooks, the licence, About.

![The notebook: code cells with typeset results and text cells.]({{AROOT}}assets/math/notebook.webp)
