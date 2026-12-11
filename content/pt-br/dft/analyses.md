# Análises

## Outputs e convergência

Um output abre com os passos (energia, maior força, pressão, iterações do SCF), se o cálculo terminou normalmente, se
o SCF convergiu e se uma relaxação atingiu o critério, a estrutura final, as cargas e os momentos magnéticos.
`scivelyx-dft convergence ARQUIVO` grava o mesmo como projeto do SciVelyx Graphs. A Mio responde "convergiu?" com os
mesmos números e diz o que olhar quando não convergiu.

![Uma relaxação com célula variável do pw.x: energia, forças, pressão e volume de cada passo iônico.]({{AROOT}}assets/dft/pw-vc-relax.webp)

## Bandas e o gap

Os arquivos de bandas dos sete códigos abrem como estruturas de bandas com o caminho; Calculation ▸ Show the band
structure (Ctrl+B) as desenha. O gap é achado em torno do nível de Fermi (direto ou indireto, com os pontos k das
bordas das bandas; uma banda que cruza o nível de Fermi faz um metal). `scivelyx-dft bands ARQUIVO` mostra o gap e
grava o projeto, um arquivo gnubands ou um arquivo bands.x.

![A estrutura de bandas de uma rodada do SIESTA com o gap e as bordas de banda no resumo.]({{AROOT}}assets/dft/siesta-bands.webp)

## Densidade de estados

Os arquivos de DOS e PDOS (.DOS e .PDOS do SIESTA, projwfc.x, DOSCAR e PROCAR, .pdos do CP2K, FHI-aims, CASTEP,
ABACUS, COHP/COOP do LOBSTER) abrem com as projeções, que podem ser escolhidas por átomo, espécie, camada e orbital.
`scivelyx-dft dos ARQUIVO --select Fe:d` mantém uma projeção e dá os elétrons e o centro da banda.

`scivelyx-dft sumo dosplot vasprun.xml` grava os arquivos que o sumo-dosplot grava (`total_dos.dat`, um por
elemento, com `-g`, `-e "Fe.d,O.p"`, `-a`, `--orbitals`), e `scivelyx-dft sumo optplot vasprun.xml absorption
eps_imag -b vasprun.xml --project optics.scivelyx.json` os espectros do sumo-optplot, com o gap marcado no gráfico.

![A densidade de estados projetada com spin do ferro bcc, do SIESTA.]({{AROOT}}assets/dft/siesta-fe-pdos.webp)

## Cargas, grades e o resto

As cargas de Mulliken, Hirshfeld e Voronoi e os momentos magnéticos são lidos dos outputs; as grades volumétricas
abrem com integrais, médias planares, linhas e cortes; fônons, óptica, superfícies de Fermi, desdobramento de bandas,
transporte, energética e as tarefas do VASPKIT têm comandos próprios (`scivelyx-dft --help` lista todos).

![Uma diferença de densidade do SIESTA como isossuperfície sobre a estrutura e como mapa de contorno em um plano.]({{AROOT}}assets/dft/grid-siesta-drho.webp)

## Enviar os resultados

Calculation ▸ Send the results to SciVelyx Graphs (Ctrl+G) faz um projeto com as planilhas e os gráficos da aba
atual e o abre no SciVelyx Graphs; Send the trajectory to SciVelyx MD (Ctrl+M) faz o mesmo com os passos de um
output.
