# Mio, the assistant

Mio is the assistant of the SciVelyx Suite. Mio ▸ Ask Mio… (Ctrl+Alt+M) opens her panel beside the notebook. She
answers in English, Portuguese or Spanish; nothing is added to the notebook and nothing leaves the computer without
your yes.

## Computing a cell

Ask in plain words: "integrate x^2 sin(x) from 0 to pi", "derivada segunda de x^3 ln x", "resolva x^2 - 5x + 6 = 0",
"limit of sin(x)/x as x -> 0", "taylor series of exp(x) around 0 order 6", "solve y'' + y = 0 with y(0)=1,
y'(0)=0", "eigenvalues of [[2, 1], [1, 2]]", "sum of 1/k^2 for k from 1 to oo", "pi with 50 digits", "Laplace
transform of t^2 e^(-t)", "plot sin(x)/x from -10 to 10". Write the mathematics as on a calculator: `x^2`, `2x`,
`sin x`, `ln x`, `e^x`, `sqrt(…)`, `pi`, `oo`.

Mio writes the cell you would write, computes it in a kernel of her own (never in the notebook's), and checks the
result by a second route: an antiderivative is differentiated back, a definite integral compared with a numerical
quadrature, the solutions substituted into the equation, a limit compared with a numerical extrapolation, a series
with the Taylor coefficients, an ODE's solution with `checkodesol`. She shows the result, the cell and the check.
Press **Add the cell** to put it below the selected cell and run it.

![Mio turns a computation in words into a cell, checked by a second route.]({{AROOT}}assets/math/mio-cell.webp)

## The notebook

- "what is in this notebook?": the cells, how many ran and failed, the graphs, the selected cell;
- "why did my cell fail?": every failed cell with its line and message, and what usually causes the error here
  (a name not defined, `^` for a power, Mathematica's syntax without `%%mathematica`, a numerical function on a
  symbol …);
- "which variables are defined?": the variables of the notebook's kernel.

![Mio explains the errors of the notebook's cells.]({{AROOT}}assets/math/mio-errors.webp)

## Other programs

- "does Octave have ode45?", "is scilab.ui_observer covered?", "what is FoxH in SciVelyx Math?": the function's name
  here, how complete it is and how it was checked, from the coverage lists, with its documentation.
- "translate this Mathematica code: Integrate[x^2, {x, 0, 1}]": a `%%mathematica` cell, computed here. Octave and
  Scilab code becomes a `%%octave` or `%%scilab` cell for your own program, with the functions SciVelyx Math has
  under the same names.
- With an Xcos diagram open: its blocks, links and final time, and a cell that simulates it.

## Scripts, skills and connectors

"write a script that tabulates a function", "um script para rodar o caderno com vários parâmetros": Mio writes a
script from tested recipes; it opens in the console's editor and runs only when you run it. Skills are recipes of
several steps, called by a phrase or by `/name` (`/notebook-check`, `/taylor-and-plot cos(x)`,
`/function-report ode45`); your own skills go into `~/.scivelyx-math/mio/skills`. Connectors (Mio ▸ Connectors)
send results to outside services only after you confirm each call; they are off by default.

## The language model

Mio works without a language model: her rules choose the tool and the manual's passages answer questions about the
program. With a model (Mio ▸ Language model…), she also talks: she answers from the passages and the tools' results,
cites the passages, and every number of her answer is checked against what the tools gave. The model runs on your
computer only: a GGUF file run by llama.cpp, or a server on this computer.

## For other assistants

`scivelyx-math mcp serve notes.svmath` makes SciVelyx Math an MCP server: another assistant (Claude Desktop, an IDE)
can read the notebook, ask for checked cells and search this manual. `scivelyx-math mio ask notes.svmath -q "…"` asks
Mio from the terminal.
