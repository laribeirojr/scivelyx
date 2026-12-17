# Mathematics in the cells

## Algebra and calculus

`simplify`, `factor`, `expand`, `apart`, `together`, `solve(Eq(x**2, 2), x)`, `limit(sin(x)/x, x, 0)`,
`diff(f, x, 2)`, `integrate(f, x)`, `integrate(f, (x, 0, oo))`, `series(exp(x), x, 0, 6)`,
`summation(1/k**2, (k, 1, oo))`. Mathematica's forms are `mma.Simplify`, `mma.FullSimplify`, `mma.Apart`,
`mma.Limit`, `mma.Series`, `mma.Assuming(x > 0)` …

Exact results stay exact: `N(expr, 50)` gives 50 digits; `fast.N(expr, 50)` gives 50 certified digits.

![Algebra and calculus with SymPy and with Mathematica's names.]({{AROOT}}assets/math/algebra-calculus.webp)

## Equations

Algebraic equations: `solve`, `nsolve`, `mma.Solve`, `mma.Reduce`, `mma.FindRoot`. Differential equations:
`dsolve(ode, y(x), ics={y(0): 1})` with `y = Function("y")`, `mma.DSolve`, and numerically `mma.NDSolve` (systems
with events, and partial differential equations in time and one space variable by the method of lines) — its
solutions are functions you can call and plot. Octave's `ode45`, `ode15s`, `fzero`, `fsolve` and Scilab's `ode`,
`dassl`, `bvode`, `int2d` are there too.

![The heat equation solved by the method of lines and drawn at four times.]({{AROOT}}assets/math/heat-equation.webp)

## Linear algebra

`Matrix([[2, 1], [1, 2]])` with `.det()`, `.inv()`, `.eigenvals()`, `.eigenvects()`; `mma.Eigensystem`,
`mma.NullSpace`, `mma.MatrixExp`; Octave's `eig`, `qr`, `svd`, `sparse`, `pcg`, `gmres`; Scilab's `spec`,
`lufact`, `umfpack`. The factorizations use the same LAPACK routines as Octave and Scilab, so signs and orderings
agree.

![Exact linear algebra: eigensystems, characteristic polynomials, matrix exponentials and null spaces.]({{AROOT}}assets/math/linear-algebra.webp)

## Special functions and number theory

Bessel, Airy, elliptic, hypergeometric, zeta, theta, Mathieu, Heun … at any precision (`mma.BesselJ`,
`mma.EllipticK`, `N(mma.BesselJZero(0, 1), 40)`); primes, factorizations, partitions, Gröbner bases, finite fields.

![Special functions at any precision and Bessel functions drawn.]({{AROOT}}assets/math/special-functions.webp)

## Numerics and statistics

Interpolation, quadrature, optimisation (`mma.Minimize`, `mma.NMinimize`, `octave.fminsearch`, `scilab.optim`),
signal processing and filters, control systems (`scilab.syslin`, `scilab.bode`, `scilab.h_inf`), statistics and
distributions (`mma.Mean`, `mma.PDF`, `mma.NormalDistribution`), clustering (`scilab.kmeans`,
`scilab.dbscan`).

![A linear system and its Bode diagram with Scilab's control functions.]({{AROOT}}assets/math/numerics-control.webp)

## Physics

Integral transforms with Mathematica's conventions (`mma.LaplaceTransform`, `mma.FourierTransform` with
`FourierParameters`, Hankel, Mellin, Hilbert), the Z transform, vector analysis over regions (`mma.ArcLength`,
`mma.Area`, `mma.SurfaceIntegrate` over `mma.Disk()`, `mma.Sphere()` …), `mma.NBodySimulation`, units and the
CODATA 2022 constants (`mma.Quantity(3, "Meters/Seconds")`, `mma.UnitConvert`).

![Integral transforms and a Fourier series in Mathematica's conventions.]({{AROOT}}assets/math/physics-transforms.webp)
