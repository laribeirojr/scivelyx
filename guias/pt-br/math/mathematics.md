# Matemática nas células

## Álgebra e cálculo

`simplify`, `factor`, `expand`, `apart`, `together`, `solve(Eq(x**2, 2), x)`, `limit(sin(x)/x, x, 0)`,
`diff(f, x, 2)`, `integrate(f, x)`, `integrate(f, (x, 0, oo))`, `series(exp(x), x, 0, 6)`,
`summation(1/k**2, (k, 1, oo))`. As formas do Mathematica são `mma.Simplify`, `mma.FullSimplify`, `mma.Apart`,
`mma.Limit`, `mma.Series`, `mma.Assuming(x > 0)` …

Resultados exatos continuam exatos: `N(expr, 50)` dá 50 dígitos; `fast.N(expr, 50)` dá 50 dígitos certificados.

![Álgebra e cálculo com o SymPy e com os nomes do Mathematica.]({{AROOT}}assets/math/algebra-calculus.webp)

## Equações

Equações algébricas: `solve`, `nsolve`, `mma.Solve`, `mma.Reduce`, `mma.FindRoot`. Equações diferenciais:
`dsolve(edo, y(x), ics={y(0): 1})` com `y = Function("y")`, `mma.DSolve` e, numericamente, `mma.NDSolve` (sistemas
com eventos e equações diferenciais parciais no tempo e numa variável espacial pelo método das linhas) — as
soluções são funções que você pode chamar e plotar. Também estão lá `ode45`, `ode15s`, `fzero`, `fsolve` do Octave
e `ode`, `dassl`, `bvode`, `int2d` do Scilab.

![A equação do calor resolvida pelo método das linhas e desenhada em quatro instantes.]({{AROOT}}assets/math/heat-equation.webp)

## Álgebra linear

`Matrix([[2, 1], [1, 2]])` com `.det()`, `.inv()`, `.eigenvals()`, `.eigenvects()`; `mma.Eigensystem`,
`mma.NullSpace`, `mma.MatrixExp`; `eig`, `qr`, `svd`, `sparse`, `pcg`, `gmres` do Octave; `spec`, `lufact`,
`umfpack` do Scilab. As fatorações usam as mesmas rotinas do LAPACK que o Octave e o Scilab, para que sinais e
ordenações coincidam.

![Álgebra linear exata: autossistemas, polinômios característicos, exponenciais de matrizes e núcleos.]({{AROOT}}assets/math/linear-algebra.webp)

## Funções especiais e teoria dos números

Bessel, Airy, elípticas, hipergeométricas, zeta, teta, Mathieu, Heun … em qualquer precisão (`mma.BesselJ`,
`mma.EllipticK`, `N(mma.BesselJZero(0, 1), 40)`); primos, fatorações, partições, bases de Gröbner, corpos finitos.

![Funções especiais em qualquer precisão e funções de Bessel desenhadas.]({{AROOT}}assets/math/special-functions.webp)

## Numérico e estatística

Interpolação, quadratura, otimização (`mma.Minimize`, `mma.NMinimize`, `octave.fminsearch`, `scilab.optim`),
processamento de sinais e filtros, sistemas de controle (`scilab.syslin`, `scilab.bode`, `scilab.h_inf`),
estatística e distribuições (`mma.Mean`, `mma.PDF`, `mma.NormalDistribution`), agrupamento (`scilab.kmeans`,
`scilab.dbscan`).

![Um sistema linear e o seu diagrama de Bode com as funções de controle do Scilab.]({{AROOT}}assets/math/numerics-control.webp)

## Física

Transformadas integrais com as convenções do Mathematica (`mma.LaplaceTransform`, `mma.FourierTransform` com
`FourierParameters`, Hankel, Mellin, Hilbert), a transformada Z, análise vetorial em regiões (`mma.ArcLength`,
`mma.Area`, `mma.SurfaceIntegrate` sobre `mma.Disk()`, `mma.Sphere()` …), `mma.NBodySimulation`, unidades e as
constantes do CODATA 2022 (`mma.Quantity(3, "Meters/Seconds")`, `mma.UnitConvert`).

![Transformadas integrais e uma série de Fourier nas convenções do Mathematica.]({{AROOT}}assets/math/physics-transforms.webp)
