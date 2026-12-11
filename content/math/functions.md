# The functions of Mathematica, Octave and Scilab

SciVelyx Math has the functions of three reference programs under their own names and with their own behaviour,
each program in its own namespace, so the names never clash:

- `mma` — Mathematica's names, symbolic, on SymPy: `mma.Integrate(x**2, (x, 0, 1))`, `mma.Series`,
  `mma.Eigensystem`, `mma.NDSolve`, `mma.Plot`, `mma.BesselJ`, `mma.LaplaceTransform`, `mma.Mean` …
  Mathematica's lists are Python lists, `{x, a, b}` is `(x, a, b)`, a rule `x -> a` is `(x, a)` and `f == g` is
  `Eq(f, g)`. Results are SymPy expressions.
- `octave` — GNU Octave's names, numerical, on NumPy and SciPy: `octave.ode45`, `octave.interp1`, `octave.eig`,
  `octave.fminsearch`, `octave.plot` … Octave's rules hold: indices start at 1, `round` rounds halves away from zero,
  functions work along the first dimension that is not 1.
- `scilab` — Scilab's names: `scilab.ode`, `scilab.syslin`, `scilab.optim`, `scilab.poly(0, "s")`,
  `scilab.plot2d` … with Scilab's rules: `sum` adds everything, `gsort` sorts decreasingly, polynomials and rational
  functions are objects.

Every function was checked against the real program (Octave 8.4, Scilab 2024.0) or, for Mathematica, against
Maxima and known values; the functions that newer releases added (Octave 9 to 11, Scilab 2024.1 to 2027.0) are
there too.

## Mathematica's syntax

A cell whose first line is `%%mathematica` is read as Mathematica input: `Integrate[Sin[x]^2, {x, 0, Pi}]`,
`f[x_] := x^2`, `Table[n^2, {n, 5}]`, `Map`, `/@`, `/.`, `Module`, patterns. It runs with the `mma` functions and
shares the notebook's variables with the Python cells.

![Cells written in Mathematica's syntax.]({{AROOT}}assets/math/interop-mathematica.webp)

## Your own Octave and Scilab

Octave and Scilab are never bundled. When you have them installed, a cell that starts with `%%octave` or `%%scilab`
runs in your program; the variables the cell names go in and its variables come back. `octave.run("file.m")` and
`scilab.exec("file.sce")` run files.

![Cells run by your own Octave and Scilab, with the variables going in and coming back.]({{AROOT}}assets/math/interop-programs.webp)

## Which functions are there

The program carries the list of every function of the three programs: whether it is in SciVelyx Math, how complete it is and how it was checked; a function left out says why (audio, images, the programs' own environment …). Ask Mio "does Octave's ode45 exist?" or "is scilab.ui_observer there?": she reads that list.
