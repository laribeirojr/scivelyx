# Console, scripts and batch runs

## The console

View ▸ Console and scripts (Ctrl+Shift+P) opens a console and a script editor at the bottom of the window. They
run in the notebook's kernel, so a script sees the cells' variables and the cells see the script's. A script that
Mio writes opens here: read it, change it and press Run.

![The console and the script editor under the notebook, on the notebook's kernel.]({{AROOT}}assets/math/console.webp)

## Scripts from the command line

`scivelyx-math run script.py arg1 arg2` runs a script in a kernel (its arguments in `sys.argv`);
`scivelyx-math shell` is a terminal console. From Python, `scivelyx_math.scripting.Session()` runs code in a kernel
and gives back the values.

## Notebooks with parameters and batch runs

Mark a cell as the parameters cell (a first line `# parameters`). Then

```
scivelyx-math batch study.svmath --grid damping=0.05,0.1,0.2 --collect period -o runs --jobs 2
```

runs the notebook once for every value, writes each executed notebook and a report (`report.csv`, `report.json`)
with the collected values. `scivelyx-math convert study.svmath --execute --param damping=0.1 -o out.html` runs it
once.

A script that runs notebooks (a batch, a check of every notebook of a folder) starts `scivelyx-math` as a
separate program: a kernel cannot start kernels of its own.

## Window scripts

Tools ▸ Run window script… runs a Python script that drives the window itself (it is `app` in the script).

## Performance and code generation

`fast.expand`, `fast.factor`, `fast.series`, `fast.N(expr, 50)` give SymPy's results through SymEngine and FLINT,
often much faster, and certified digits. `codegen.c([expr], [x])` and `codegen.fortran(...)` write C and Fortran from
formulas and compile them with your own compiler (gcc, gfortran); `%%time` and `%%timeit` cells time a cell.

![C and Fortran generated from formulas, compiled with your own compiler.]({{AROOT}}assets/math/performance-codegen.webp)
