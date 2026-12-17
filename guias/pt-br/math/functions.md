# As funções do Mathematica, do Octave e do Scilab

O SciVelyx Math tem as funções de três programas de referência com os próprios nomes e o próprio comportamento,
cada programa no seu espaço de nomes, para que os nomes nunca colidam:

- `mma` — os nomes do Mathematica, simbólicos, sobre o SymPy: `mma.Integrate(x**2, (x, 0, 1))`, `mma.Series`,
  `mma.Eigensystem`, `mma.NDSolve`, `mma.Plot`, `mma.BesselJ`, `mma.LaplaceTransform`, `mma.Mean` … As listas do
  Mathematica são listas do Python, `{x, a, b}` é `(x, a, b)`, uma regra `x -> a` é `(x, a)` e `f == g` é
  `Eq(f, g)`. Os resultados são expressões do SymPy.
- `octave` — os nomes do GNU Octave, numéricos, sobre NumPy e SciPy: `octave.ode45`, `octave.interp1`, `octave.eig`,
  `octave.fminsearch`, `octave.plot` … Valem as regras do Octave: os índices começam em 1, `round` arredonda as
  metades para longe do zero, as funções trabalham na primeira dimensão que não é 1.
- `scilab` — os nomes do Scilab: `scilab.ode`, `scilab.syslin`, `scilab.optim`, `scilab.poly(0, "s")`,
  `scilab.plot2d` … com as regras do Scilab: `sum` soma tudo, `gsort` ordena em ordem decrescente, polinômios e
  funções racionais são objetos.

Cada função foi conferida com o programa real (Octave 8.4, Scilab 2024.0) ou, no caso do Mathematica, com o Maxima e
com valores conhecidos; as funções que as versões novas trouxeram (Octave 9 a 11, Scilab 2024.1 a 2027.0) também
estão lá.

## A sintaxe do Mathematica

Uma célula cuja primeira linha é `%%mathematica` é lida como entrada do Mathematica:
`Integrate[Sin[x]^2, {x, 0, Pi}]`, `f[x_] := x^2`, `Table[n^2, {n, 5}]`, `Map`, `/@`, `/.`, `Module`, padrões. Ela
roda com as funções de `mma` e compartilha as variáveis do caderno com as células Python.

![Células escritas na sintaxe do Mathematica.]({{AROOT}}assets/math/interop-mathematica.webp)

## O seu próprio Octave e Scilab

O Octave e o Scilab nunca vêm junto. Quando você os tem instalados, uma célula que começa com `%%octave` ou
`%%scilab` roda no seu programa; as variáveis que a célula nomeia entram e as variáveis dela voltam.
`octave.run("arquivo.m")` e `scilab.exec("arquivo.sce")` rodam arquivos.

![Células rodadas pelo seu Octave e pelo seu Scilab, com as variáveis indo e voltando.]({{AROOT}}assets/math/interop-programs.webp)

## Quais funções existem

O programa traz a lista de todas as funções dos três programas: se está no SciVelyx Math, quão completa é e como foi conferida; uma função que ficou de fora diz por quê (áudio, imagens, o ambiente dos próprios programas …). Pergunte à Mio "o Octave tem ode45?" ou "scilab.ui_observer existe?": ela lê essa lista.
