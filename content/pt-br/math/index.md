# SciVelyx Math

O SciVelyx Math faz matemática simbólica e numérica em cadernos: uma alternativa gratuita ao Mathematica, ao GNU
Octave e ao Scilab, escrita em Python. Um caderno mistura células de código, cujos resultados aparecem como
fórmulas, matrizes e gráficos, com células de texto em Markdown. Todo gráfico vai para o SciVelyx Graphs como um
projeto editável.

## Começando

Instale como descrito em [Instalação]({{ROOT}}math/docs/install/) e abra o SciVelyx Math pelo menu do
seu sistema, ou com `scivelyx-math gui` (ou `scivelyx-math gui notas.svmath`). Help ▸ Example notebooks abre exemplos prontos, de "First steps" a
"Block diagrams (Xcos)": álgebra e cálculo, equações, álgebra linear, funções especiais, gráficos, numérico,
interoperabilidade, física, scripts e execução em lote, desempenho e geração de código.

Sem a janela, `scivelyx-math eval "integrate(exp(-x**2), (x, -oo, oo))"` calcula uma expressão, e
`scivelyx-math selftest` confere a instalação.

## A linguagem

A linguagem das células é Python com SymPy: `integrate`, `diff`, `solve`, `limit`, `series`, `Matrix`, `pi`, `oo`
já estão prontos, assim como os símbolos `x, y, z, t` e os símbolos inteiros `n, k, m`. Potência se escreve `x**2`
e produto precisa de `*` (`2*x`). O NumPy é `np`, o SciPy é `scipy`, o mpmath é `mpmath`.

As funções dos programas de referência estão lá com os próprios nomes, cada programa no seu espaço de nomes: `mma`
(Mathematica: `mma.Integrate`, `mma.FullSimplify`, `mma.NDSolve` …), `octave` (`octave.ode45`, `octave.interp1` …)
e `scilab` (`scilab.ode`, `scilab.syslin` …). Veja "As funções do Mathematica, do Octave e do Scilab".

Uma célula também pode ser escrita na sintaxe do Mathematica depois de uma primeira linha `%%mathematica`, e código
do Octave ou do Scilab roda no seu próprio Octave ou Scilab depois de `%%octave` ou `%%scilab`.

## Onde estão as coisas

- File: novo, abrir (`.svmath`, Jupyter `.ipynb`, Mathematica `.nb`, `.m`, `.sce`, `.wl`), salvar, importar,
  exportar para HTML, PDF e LaTeX.
- Edit: inserir, apagar, mover e converter células.
- Kernel: rodar a célula, rodar tudo, interromper, reiniciar.
- View ▸ Console and scripts: um console e um editor de scripts no kernel do caderno.
- Tools: o editor de diagramas Xcos, scripts da janela.
- Mio: a assistente (Mio ▸ Ask Mio…).
- Help: os cadernos de exemplo, a licença, About.

![O caderno: células de código com resultados tipografados e células de texto.]({{AROOT}}assets/math/notebook.webp)
