# Questions and answers

**Do I need Mathematica, Octave or Scilab?**
No. SciVelyx Math is Python (SymPy, mpmath, NumPy, SciPy) and computes by itself; the functions of the three
programs are there under their own names. Octave and Scilab are used only for `%%octave` and `%%scilab` cells and
for running `.m` and `.sce` files, if you have them installed.

**Does it run the Wolfram Language?**
Not all of it. Mathematica's functions are provided under their names on top of SymPy, and a cell can be written in
Mathematica's syntax after `%%mathematica`, read by the program's own parser. Mio can say whether a function is there
and how complete it is.

**Can I open my Jupyter notebooks?**
Yes: `.ipynb` files open as notebooks and notebooks can be saved as `.ipynb`. Notebooks export to HTML, PDF and LaTeX.

**Why does a cell give a different form from Mathematica?**
The symbolic engine is SymPy, which may write an equivalent result in another form. `simplify`, `mma.FullSimplify`
or `N(…)` usually bring it to the form you expect; numbers can be asked for at any precision.

**A cell runs for ever.**
**Kernel ▸ Interrupt** (or the toolbar button) stops it; the variables of the earlier cells stay. **Restart** starts a
clean kernel.

**Can Mio send my notebooks somewhere?**
No. Mio's language model runs on your computer; connectors are off until you switch them on.
